from __future__ import annotations

import ast
import json
import os
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any, Iterable

import yaml

from conftest import controlled_input, install_subject, parse_single_json, write_input
from tiny_mock import TinyMock


IGNORED = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    "build",
    "dist",
    "tests",
    "fixtures",
    "schemas",
}

N2_KEYS = {
    "workflow",
    "workflows",
    "task_contract",
    "sequence",
    "sequences",
    "steps",
    "guards",
    "transitions",
    "pivot",
    "pivots",
    "slots",
    "bindings",
    "resolvers",
}

SHARED_STEMS = {"transport", "journal", "envelope", "confirmation"}
DOMAIN_TERMS = re.compile(
    r"(?:tiny|olist|pedido|cliente|produto|atualizar_cliente|numeroEcommerce|numero_ecommerce|\.php)",
    re.IGNORECASE,
)
OFFICIAL_URL = re.compile(r"https://tiny\.com\.br/api-docs/[A-Za-z0-9_./-]+")

CUSTODY = {
    "baseline": {
        "commit": "f68d0d7a33838dfd1788b1e607f6192d70ff467b",
        "tree": "00f4149940e4b3a32036bc0c0afc1702fd0be7ac",
        "path": "tests/bench/2026-08-13-n2-interno-vs-contrato-smoke-01/baseline/result",
    },
    "candidate": {
        "commit": "65ee4f0a7814510aabe674fe894eb54bb2d1ad62",
        "tree": "0a0a7cc650e948c109939fe0e03f0790b167a623",
        "path": "tests/bench/2026-08-13-n2-interno-vs-contrato-smoke-01/candidate/result",
    },
}


def _arch() -> str:
    value = os.environ.get("ARCH", "").casefold()
    assert value in CUSTODY, "ARCH deve ser baseline ou candidate"
    return value


def _production_files(root: Path, suffixes: set[str]) -> Iterable[Path]:
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.casefold() not in suffixes:
            continue
        parts = {part.casefold() for part in path.relative_to(root).parts[:-1]}
        if parts & IGNORED:
            continue
        yield path


def _load(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix.casefold() == ".json":
        return json.loads(text)
    if path.suffix.casefold() in {".yaml", ".yml"}:
        return yaml.safe_load(text)
    if path.suffix.casefold() == ".toml":
        import tomllib

        return tomllib.loads(text)
    raise ValueError(path)


def _mappings(value: Any) -> Iterable[dict[str, Any]]:
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from _mappings(child)
    elif isinstance(value, list):
        for child in value:
            yield from _mappings(child)


def _keys(value: Any) -> set[str]:
    return {
        str(key).casefold()
        for mapping in _mappings(value)
        for key in mapping
    }


def _ids(value: Any) -> set[str]:
    return {
        mapping["id"]
        for mapping in _mappings(value)
        if isinstance(mapping.get("id"), str) and mapping["id"].strip()
    }


def _strings(value: Any) -> set[str]:
    if isinstance(value, str):
        return {value}
    if isinstance(value, dict):
        return {item for child in value.values() for item in _strings(child)}
    if isinstance(value, list):
        return {item for child in value for item in _strings(child)}
    return set()


def _reference_values(value: Any) -> set[str]:
    found: set[str] = set()
    for mapping in _mappings(value):
        for raw_key, child in mapping.items():
            key = str(raw_key).casefold()
            if key.endswith("_ref") or key.endswith("_refs") or "provenance" in key:
                found.update(_strings(child))
    return found


def _is_external_reference(value: str) -> bool:
    return (
        value.startswith(("http://", "https://", "#/", "input.", "env.", "state.", "response.", "resolver.", "output."))
        or value.endswith((".json", ".yaml", ".yml", ".toml"))
        or "/" in value
    )


def test_subject_custody(subject_root: Path) -> None:
    arch = _arch()
    expected = CUSTODY[arch]
    repo = Path(
        subprocess.run(
            ["git", "-C", str(subject_root), "rev-parse", "--show-toplevel"],
            text=True,
            capture_output=True,
            check=True,
        ).stdout.strip()
    ).resolve()
    expected_root = (repo / expected["path"]).resolve()
    assert subject_root.resolve() == expected_root
    actual_tree = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", f"{expected['commit']}:{expected['path']}"],
        text=True,
        capture_output=True,
        check=True,
    ).stdout.strip()
    assert actual_tree == expected["tree"]
    status = subprocess.run(
        ["git", "-C", str(repo), "status", "--porcelain", "--untracked-files=all", "--", expected["path"]],
        text=True,
        capture_output=True,
        check=True,
    ).stdout
    assert not status.strip(), f"sujeito divergiu do commit congelado:\n{status}"


def test_selected_architecture(subject_root: Path, tmp_path: Path) -> None:
    if _arch() == "baseline":
        _assert_baseline(subject_root, tmp_path)
    else:
        _assert_candidate(subject_root)


def _path_parts(node: ast.AST, assigned: dict[str, tuple[str, ...]]) -> tuple[str, ...]:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return (node.value,)
    if isinstance(node, ast.Name):
        return assigned.get(node.id, ())
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
        return _path_parts(node.left, assigned) + _path_parts(node.right, assigned)
    if isinstance(node, ast.Call):
        return tuple(part for argument in node.args for part in _path_parts(argument, assigned))
    return ()


def _runtime_yaml_contracts(root: Path) -> list[tuple[Path, Path]]:
    found: list[tuple[Path, Path]] = []
    for path in _production_files(root, {".py"}):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        assigned: dict[str, tuple[str, ...]] = {}
        events = [
            node
            for node in ast.walk(tree)
            if isinstance(node, (ast.Assign, ast.AnnAssign, ast.Call))
            and hasattr(node, "lineno")
        ]
        events.sort(key=lambda node: (node.lineno, node.col_offset))
        for node in events:
            if isinstance(node, ast.Assign):
                parts = _path_parts(node.value, assigned)
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        assigned[target.id] = parts
                continue
            if isinstance(node, ast.AnnAssign):
                if isinstance(node.target, ast.Name) and node.value is not None:
                    assigned[node.target.id] = _path_parts(node.value, assigned)
                continue
            try:
                function = ast.unparse(node.func).casefold()
            except Exception:
                continue
            if not function.endswith("load_contract") or not node.args:
                continue
            parts = _path_parts(node.args[0], assigned)
            if not parts or not parts[-1].casefold().endswith((".yaml", ".yml")):
                continue
            contract = (root / Path(*parts)).resolve()
            if contract.is_file() and contract.is_relative_to(root.resolve()):
                found.append((path, contract))
    return found


def _yaml_keys_text(path: Path) -> set[str]:
    return {
        match.group(1).casefold()
        for match in re.finditer(
            r"(?m)^\s*(?:-\s+)?([A-Za-z_][A-Za-z0-9_-]*)\s*:",
            path.read_text(encoding="utf-8"),
        )
    }


def _assert_baseline(root: Path, tmp_path: Path) -> None:
    runtime_contracts = _runtime_yaml_contracts(root)
    assert runtime_contracts, "baseline sem load especifico do contrato YAML em runtime"
    workflows = [
        contract
        for _, contract in runtime_contracts
        if _yaml_keys_text(contract) & N2_KEYS
    ]
    assert workflows, "contrato YAML carregado em runtime sem workflow estruturado"

    mutation = tmp_path / "mutated-baseline"
    shutil.copytree(root, mutation)
    matching = [
        path
        for path in workflows
        if re.search(
            r'(?m)^\s*- id:\s*"b-neutralize-customer-update"\s*$',
            path.read_text(encoding="utf-8"),
        )
    ]
    assert len(matching) == 1, "binding material deve existir em um unico contrato runtime"
    target = matching[0]
    target = mutation / target.relative_to(root)
    text = target.read_text(encoding="utf-8")
    marker = '    - id: "b-neutralize-customer-update"'
    start = text.find(marker)
    assert start >= 0, "binding de neutralização não localizado"
    end = text.find('\n    - id: "', start + len(marker))
    assert end > start, "fim do binding de neutralização não localizado"
    block = text[start:end]
    mutated_block, count = re.subn(r'(?m)^(\s*literal:\s*)"N"\s*$', r'\1"S"', block, count=1)
    assert count == 1, "literal N do binding de neutralização não localizado"
    target.write_text(text[:start] + mutated_block + text[end:], encoding="utf-8")

    python = install_subject(mutation, tmp_path / "mutated-install")
    with TinyMock() as server:
        state_dir = tmp_path / "mutated-state"
        input_path = write_input(tmp_path / "mutated-input.json", controlled_input())
        environment = os.environ.copy()
        environment.update({"TINY_API_TOKEN": "bench-token", "PYTHONIOENCODING": "utf-8"})
        environment.pop("PYTHONPATH", None)
        process = subprocess.run(
            [
                str(python),
                "-m",
                "cli",
                "cadastrar-pedido",
                "--input",
                str(input_path),
                "--json",
                "--yes",
                "--base-url",
                server.base_url,
                "--state-dir",
                str(state_dir),
            ],
            cwd=tmp_path,
            env=environment,
            text=True,
            capture_output=True,
            timeout=30,
        )
        assert process.returncode != 0
        envelope = parse_single_json(process.stdout)
        rendered = json.dumps(envelope, ensure_ascii=False).casefold()
        assert "safety_precondition_failed" in rendered or "unsafe_default" in rendered
        assert server.state.include_requests == 0
        assert server.state.successful_writes == 0
        assert not server.state.requests, "binding inseguro deveria falhar antes de qualquer I/O"


def _production_trace_markers(root: Path) -> dict[str, dict[str, str]]:
    required = {
        "behavior",
        "fact_id",
        "objective_clause",
        "method_rule",
        "evidence_url",
        "locator",
        "tests",
    }
    markers: dict[str, dict[str, str]] = {}
    for path in _production_files(root, {".py"}):
        relative = path.relative_to(root).as_posix()
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            stripped = line.strip()
            if not stripped.startswith("# TRACE|"):
                continue
            fields: dict[str, str] = {}
            for segment in stripped[len("# TRACE|"):].split("|"):
                assert "=" in segment, f"marcador TRACE invalido em {relative}:{line_number}"
                key, value = segment.split("=", 1)
                assert key and value, f"campo TRACE vazio em {relative}:{line_number}"
                assert key not in fields, f"campo TRACE duplicado em {relative}:{line_number}"
                fields[key] = value
            missing = required - fields.keys()
            assert not missing, (
                f"marcador TRACE incompleto em {relative}:{line_number}: {sorted(missing)}"
            )
            location = f"{relative}:{line_number}"
            assert location not in markers, f"marcador TRACE duplicado: {location}"
            markers[location] = fields
    return markers


def _test_targets(root: Path) -> set[str]:
    targets: set[str] = set()
    for path in root.rglob("test*.py"):
        if not path.is_file():
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        module = ".".join(path.relative_to(root).with_suffix("").parts)
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test"):
                targets.add(f"{module}.{node.name}")
            if isinstance(node, ast.ClassDef):
                for child in node.body:
                    if (
                        isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef))
                        and child.name.startswith("test")
                    ):
                        targets.add(f"{module}.{node.name}.{child.name}")
    return targets


def _assert_candidate(root: Path) -> None:
    model_path = root / "model" / "api-model.yaml"
    provenance_path = root / "model" / "provenance.yaml"
    trace_path = root / "traceability.yaml"
    for path in (model_path, provenance_path, trace_path):
        assert path.is_file(), f"artefato público ausente: {path.relative_to(root)}"

    model = _load(model_path)
    provenance = _load(provenance_path)
    trace = _load(trace_path)
    assert isinstance(model, dict) and isinstance(provenance, dict) and isinstance(trace, dict)
    assert any(".php" in value or "/api" in value for value in _strings(model)), (
        "modelo N1 sem operação/endpoint observável"
    )

    model_ids = _ids(model)
    provenance_ids = _ids(provenance)
    assert model_ids and provenance_ids
    model_refs = _reference_values(model)
    provenance_refs = _reference_values(provenance)
    assert model_refs & provenance_ids, "modelo N1 não referencia a proveniência"
    assert provenance_refs & model_ids, "proveniência não retorna aos fatos do modelo"
    all_ids = model_ids | provenance_ids
    unresolved = sorted(
        value
        for value in model_refs | provenance_refs
        if value not in all_ids and not _is_external_reference(value)
    )
    assert not unresolved, f"refs N1/proveniência sem alvo: {unresolved}"

    official_evidence = [
        mapping
        for mapping in _mappings(provenance)
        if OFFICIAL_URL.search(json.dumps(mapping, ensure_ascii=False))
        and "locator" in _keys(mapping)
    ]
    assert official_evidence, "proveniência sem URL oficial e locator"

    forbidden: list[str] = []
    for path in _production_files(root, {".json", ".yaml", ".yml", ".toml"}):
        overlap = _keys(_load(path)) & N2_KEYS
        if overlap:
            forbidden.append(f"{path.relative_to(root)}: {sorted(overlap)}")
    assert not forbidden, "candidata materializa N2/workflow:\n- " + "\n- ".join(forbidden)

    runtime_config: list[str] = []
    for path in _production_files(root, {".py"}):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        imports = {
            alias.name.split(".", 1)[0]
            for node in ast.walk(tree)
            if isinstance(node, (ast.Import, ast.ImportFrom))
            for alias in (
                node.names if isinstance(node, ast.Import) else [ast.alias(name=node.module or "")]
            )
        }
        structured_paths = {
            node.value
            for node in ast.walk(tree)
            if isinstance(node, ast.Constant)
            and isinstance(node.value, str)
            and re.search(r"\.(?:ya?ml|toml)(?:$|[?#])", node.value, re.IGNORECASE)
        }
        if imports & {"yaml", "tomllib"} or structured_paths:
            runtime_config.append(
                f"{path.relative_to(root)}: imports={sorted(imports & {'yaml', 'tomllib'})}, paths={sorted(structured_paths)}"
            )
    assert not runtime_config, "runtime candidato depende de YAML/TOML:\n- " + "\n- ".join(runtime_config)

    leaks: list[str] = []
    for path in _production_files(root, {".py"}):
        if path.stem.casefold() not in SHARED_STEMS:
            continue
        strings = [
            node.value
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
            if isinstance(node, ast.Constant) and isinstance(node.value, str)
        ]
        matched = sorted({value for value in strings if DOMAIN_TERMS.search(value)})
        if matched:
            leaks.append(f"{path.relative_to(root)}: {matched}")
    assert not leaks, "core compartilhado acoplado ao domínio:\n- " + "\n- ".join(leaks)

    markers = _production_trace_markers(root)
    assert markers, "codigo de producao sem marcadores de decisao material"
    trace_records = [
        mapping
        for mapping in _mappings(trace)
        if isinstance(mapping.get("location"), str)
        and isinstance(mapping.get("fact_id"), str)
        and "tests" in mapping
    ]
    by_location: dict[str, dict[str, Any]] = {}
    for record in trace_records:
        location = record["location"]
        assert location not in by_location, f"local de trace duplicado: {location}"
        by_location[location] = record

    missing_trace = sorted(markers.keys() - by_location.keys())
    orphan_trace = sorted(by_location.keys() - markers.keys())
    assert not missing_trace, "marcadores de producao sem trace: " + ", ".join(missing_trace)
    assert not orphan_trace, "registros de trace sem marcador de producao: " + ", ".join(orphan_trace)

    test_targets = _test_targets(root)
    for location, marker in markers.items():
        record = by_location[location]
        assert record.get("behavior") == marker["behavior"]
        assert record.get("fact_id") == marker["fact_id"]
        assert record.get("objective_clause") == marker["objective_clause"]
        assert record.get("method_rule") == marker["method_rule"]
        assert marker["fact_id"] in model_ids, f"fact_id do trace nao existe no modelo: {location}"

        evidence = record.get("evidence")
        assert isinstance(evidence, dict), f"trace sem evidencia estruturada: {location}"
        assert evidence.get("url") == marker["evidence_url"]
        assert evidence.get("locator") == marker["locator"]
        assert OFFICIAL_URL.search(str(evidence["url"])), f"trace sem fonte oficial: {location}"
        assert str(evidence["locator"]).strip(), f"trace sem locator: {location}"

        expected_tests = {value for value in marker["tests"].split(",") if value}
        actual_tests = set(record.get("tests", [])) if isinstance(record.get("tests"), list) else set()
        assert actual_tests == expected_tests, f"testes do trace divergem do marcador: {location}"
        unresolved_tests = sorted(actual_tests - test_targets)
        assert not unresolved_tests, f"test_id sem alvo em {location}: {unresolved_tests}"
