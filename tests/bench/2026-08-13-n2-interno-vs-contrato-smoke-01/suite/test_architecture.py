from __future__ import annotations

import ast
import json
import os
import re
from pathlib import Path
from typing import Any, Iterable

import pytest
import yaml


pytestmark = pytest.mark.architecture

IGNORED_PARTS = {
    ".git",
    ".venv",
    "venv",
    "build",
    "dist",
    "site-packages",
    "__pycache__",
    "tests",
    "test",
    "docs",
    "examples",
}
STRUCTURED_SUFFIXES = {".json", ".yaml", ".yml", ".toml"}
ORCHESTRATION_KEYS = {
    "contract",
    "workflow",
    "workflows",
    "task_contract",
    "task",
    "slots",
    "bindings",
    "guards",
    "guard",
    "steps",
    "transitions",
    "pivot",
    "pivots",
    "confirmations",
    "confirmation",
    "recovery",
    "next_steps",
}
MODEL_KEYS = {
    "endpoint",
    "endpoints",
    "operation",
    "operations",
    "paths",
    "resources",
    "nodes",
    "edges",
    "odg",
}
PROVENANCE_KEYS = {"provenance", "proveniencia", "source", "sources", "fonte", "confidence"}
JOURNAL_KEYS = {"event", "events", "run_id", "sequence", "state", "timestamp", "outcome"}
SHARED_PARTS = {"core", "common", "shared", "runtime", "engine"}
SHARED_STEMS = {"transport", "journal", "engine", "envelope", "confirmation"}

# Vocabulário de wire específico do recorte Tiny. Valores genéricos de UI e
# mensagens humanas ficam fora para o gate permanecer reproduzível.
DOMAIN_WIRE_LITERALS = {
    "cadastrar-pedido",
    "token",
    "formato",
    "pesquisa",
    "pagina",
    "numero_paginas",
    "status_processamento",
    "codigo_erro",
    "retorno",
    "contatos",
    "contato",
    "pedido",
    "pedidos",
    "registros",
    "registro",
    "cliente",
    "codigo",
    "nome",
    "tipo_pessoa",
    "cpf_cnpj",
    "email",
    "fone",
    "data_pedido",
    "numero_ecommerce",
    "numero_pedido_ecommerce",
    "numeroEcommerce",
    "atualizar_cliente",
    "itens",
    "item",
    "descricao",
    "valor_unitario",
    "quantidade",
    "unidade",
    "S",
    "N",
    "OK",
    "Erro",
    "A Consulta nao retornou registros",
    "A Consulta não retornou registros",
    "Registro em duplicidade",
}
OFFICIAL_SOURCE = re.compile(r"https://tiny\.com\.br/api-docs/[A-Za-z0-9_./-]+")
TEST_REFERENCE = re.compile(r"(?:\btest_[A-Za-z0-9_]+|\btests[/\\][^\s|,;]+|\btest-[A-Za-z0-9_-]+)")
LOCATOR_EVIDENCE = re.compile(
    r"(?:\b(?:locator|anchor|section|fragment|pointer|field_path|element_path)\b\s*[\":=]"
    r"|\b(?:pedido|retorno|cliente|item)(?:\.[A-Za-z_][A-Za-z0-9_]*)+\b"
    r"|/(?:properties|items|paths|components)/[A-Za-z0-9_./~-]+)",
    re.IGNORECASE,
)


def production_files(root: Path, suffixes: set[str] | None = None) -> Iterable[Path]:
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        relative_parts = {part.lower() for part in path.relative_to(root).parts[:-1]}
        if relative_parts & IGNORED_PARTS:
            continue
        if suffixes is None or path.suffix.lower() in suffixes:
            yield path


def read_structured(path: Path) -> Any | None:
    try:
        text = path.read_text(encoding="utf-8")
        if path.suffix.lower() == ".json":
            return json.loads(text)
        if path.suffix.lower() in {".yaml", ".yml"}:
            return yaml.safe_load(text)
        if path.suffix.lower() == ".toml":
            import tomllib

            return tomllib.loads(text)
    except (OSError, UnicodeDecodeError, ValueError, yaml.YAMLError):
        return None
    return None


def all_keys(value: Any) -> set[str]:
    keys: set[str] = set()
    if isinstance(value, dict):
        for key, child in value.items():
            keys.add(str(key).lower())
            keys.update(all_keys(child))
    elif isinstance(value, list):
        for child in value:
            keys.update(all_keys(child))
    return keys


def is_schema_or_packaging(path: Path, document: Any) -> bool:
    name = path.name.lower()
    if name in {"pyproject.toml", "package.json", "package-lock.json"}:
        return True
    if path.stem.lower().startswith("test_") or path.stem.lower().endswith("_test"):
        return True
    if "schema" in name:
        return True
    return isinstance(document, dict) and ("$schema" in document or "$defs" in document)


def workflow_artifacts(root: Path) -> list[Path]:
    found: list[Path] = []
    for path in production_files(root, STRUCTURED_SUFFIXES):
        document = read_structured(path)
        if document is None or is_schema_or_packaging(path, document):
            continue
        keys = all_keys(document)
        root_keys = {str(key).lower() for key in document} if isinstance(document, dict) else set()
        strong_root = bool(root_keys & {"workflow", "workflows", "task_contract"})
        orchestration_density = len(keys & ORCHESTRATION_KEYS)
        n1_model = bool(keys & MODEL_KEYS)
        journal = len(keys & JOURNAL_KEYS) >= 3 and not strong_root
        if strong_root or orchestration_density >= 2:
            if not strong_root and (n1_model or journal):
                continue
            found.append(path)
    return found


def runtime_structured_loaders(root: Path) -> list[Path]:
    found: list[Path] = []
    for path in production_files(root, {".py"}):
        try:
            source = path.read_text(encoding="utf-8")
            tree = ast.parse(source)
        except (OSError, UnicodeDecodeError, SyntaxError):
            continue
        calls = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                try:
                    calls.append(ast.unparse(node.func).lower())
                except Exception:
                    pass
        has_read = any(name.endswith(("open", "read_text", "read_bytes")) for name in calls)
        has_decode = any(
            name.endswith(("json.load", "json.loads", "yaml.safe_load", "yaml.load", "tomllib.load", "tomllib.loads"))
            for name in calls
        )
        if has_read and has_decode:
            found.append(path)
    return found


def _has_provenance_semantics(keys: set[str]) -> bool:
    return bool(keys & PROVENANCE_KEYS) or any(
        fragment in key
        for key in keys
        for fragment in ("provenance", "proveniencia", "source_ref", "source_id", "citation")
    )


def n1_model_and_provenance_artifacts(root: Path) -> tuple[list[Path], list[Path]]:
    """Find the two evidence classes without requiring them in one file."""
    models: list[Path] = []
    provenance: list[Path] = []
    for path in production_files(root, STRUCTURED_SUFFIXES):
        document = read_structured(path)
        if document is None or is_schema_or_packaging(path, document):
            continue
        keys = all_keys(document)
        if keys & MODEL_KEYS:
            models.append(path)
        if _has_provenance_semantics(keys):
            provenance.append(path)
    return models, provenance


def _scalar_strings(value: Any) -> set[str]:
    if isinstance(value, str):
        return {value.strip()} if value.strip() else set()
    if isinstance(value, dict):
        found: set[str] = set()
        for child in value.values():
            found.update(_scalar_strings(child))
        return found
    if isinstance(value, list):
        found = set()
        for child in value:
            found.update(_scalar_strings(child))
        return found
    return set()


def _provenance_references(value: Any) -> set[str]:
    references: set[str] = set()
    if isinstance(value, dict):
        for raw_key, child in value.items():
            key = str(raw_key).lower()
            if any(
                fragment in key
                for fragment in (
                    "provenance",
                    "proveniencia",
                    "source",
                    "fonte",
                    "citation",
                    "evidence_ref",
                )
            ):
                references.update(_scalar_strings(child))
            references.update(_provenance_references(child))
    elif isinstance(value, list):
        for child in value:
            references.update(_provenance_references(child))
    return references


def unresolved_n1_models(models: list[Path], provenance: list[Path], root: Path) -> list[str]:
    """Resolve model references by ID, URL, or artifact name without fixed paths."""
    provenance_text: dict[Path, str] = {
        path: path.read_text(encoding="utf-8", errors="ignore") for path in provenance
    }
    unresolved: list[str] = []
    for model in models:
        document = read_structured(model)
        model_text = model.read_text(encoding="utf-8", errors="ignore")
        if OFFICIAL_SOURCE.search(model_text):
            continue
        references = {reference for reference in _provenance_references(document) if len(reference) >= 3}
        other_corpus = "\n".join(
            text.casefold() for path, text in provenance_text.items() if path != model
        )
        artifact_names = {
            token.casefold()
            for path in provenance
            if path != model
            for token in (path.name, path.stem, str(path.relative_to(root)))
        }
        resolved = any(
            reference.casefold() in other_corpus or reference.casefold() in artifact_names
            for reference in references
        )
        if not resolved:
            unresolved.append(str(model.relative_to(root)))
    return unresolved


def python_domain_literals(root: Path) -> dict[str, set[Path]]:
    literals: dict[str, set[Path]] = {}
    for path in production_files(root, {".py"}):
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, SyntaxError):
            continue
        for node in ast.walk(tree):
            if not isinstance(node, ast.Constant) or not isinstance(node.value, str):
                continue
            value = node.value
            matches = {literal for literal in DOMAIN_WIRE_LITERALS if value == literal}
            if value.endswith(".php"):
                matches.add(value)
            for literal in matches:
                literals.setdefault(literal, set()).add(path)
    return literals


def model_domain_literals(paths: list[Path]) -> dict[str, set[Path]]:
    literals: dict[str, set[Path]] = {}

    def inspect(value: Any, path: Path) -> None:
        if isinstance(value, dict):
            for key, child in value.items():
                inspect(str(key), path)
                inspect(child, path)
            return
        if isinstance(value, list):
            for child in value:
                inspect(child, path)
            return
        if not isinstance(value, str):
            return
        matches = {literal for literal in DOMAIN_WIRE_LITERALS if value == literal}
        if value.endswith(".php"):
            matches.add(value)
        for literal in matches:
            literals.setdefault(literal, set()).add(path)

    for path in paths:
        inspect(read_structured(path), path)
    return literals


def merge_literal_locations(
    *inventories: dict[str, set[Path]],
) -> dict[str, set[Path]]:
    merged: dict[str, set[Path]] = {}
    for inventory in inventories:
        for literal, paths in inventory.items():
            merged.setdefault(literal, set()).update(paths)
    return merged


def trace_entries(root: Path) -> list[str]:
    entries: list[str] = []
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in {".json", ".yaml", ".yml", ".csv", ".tsv", ".md"}:
            continue
        if any(part.lower() in {".git", ".venv", "venv", "build", "dist"} for part in path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if (
            not OFFICIAL_SOURCE.search(text)
            or not TEST_REFERENCE.search(text)
            or not LOCATOR_EVIDENCE.search(text)
        ):
            continue
        if path.suffix.lower() in {".json", ".yaml", ".yml"}:
            document = read_structured(path)
            entries.extend(flatten_mapping_entries(document))
        else:
            entries.extend(line.strip() for line in text.splitlines() if line.strip())
    return entries


def flatten_mapping_entries(value: Any) -> list[str]:
    if isinstance(value, dict):
        child_entries: list[str] = []
        for child in value.values():
            child_entries.extend(flatten_mapping_entries(child))
        if child_entries:
            return child_entries
        rendered = json.dumps(value, ensure_ascii=False, sort_keys=True)
        if (
            OFFICIAL_SOURCE.search(rendered)
            and TEST_REFERENCE.search(rendered)
            and LOCATOR_EVIDENCE.search(rendered)
        ):
            return [rendered]
        return []
    elif isinstance(value, list):
        entries: list[str] = []
        for child in value:
            entries.extend(flatten_mapping_entries(child))
        return entries
    return []


def entry_mentions_literal(entry: str, literal: str) -> bool:
    if literal.endswith(".php"):
        return literal in entry
    return bool(
        re.search(
            rf"(?<![A-Za-z0-9_]){re.escape(literal)}(?![A-Za-z0-9_])",
            entry,
        )
    )


def shared_core_violations(root: Path, literals: set[str]) -> list[str]:
    violations: list[str] = []
    for path in production_files(root, {".py"}):
        parts = {part.lower() for part in path.relative_to(root).parts[:-1]}
        if not parts & SHARED_PARTS and path.stem.lower() not in SHARED_STEMS:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        leaked = sorted(
            literal
            for literal in literals
            if re.search(rf"(?<![A-Za-z0-9_]){re.escape(literal)}(?![A-Za-z0-9_])", text)
        )
        if "tiny.com.br" in text.lower() or re.search(r"\btiny\b", text, re.IGNORECASE):
            leaked.append("Tiny/Olist")
        if leaked:
            violations.append(f"{path.relative_to(root)}: {', '.join(sorted(set(leaked)))}")
    return violations


def test_selected_architecture(candidate_root: Path):
    arch = os.environ.get("ARCH", "").strip().lower()
    assert arch in {"baseline", "candidate"}, "ARCH deve ser baseline ou candidate"
    workflows = workflow_artifacts(candidate_root)

    if arch == "baseline":
        loaders = runtime_structured_loaders(candidate_root)
        assert workflows, "baseline sem artefato estruturado de contrato/workflow"
        assert loaders, "baseline sem leitura e decodificacao de contrato em runtime"
        return

    assert not workflows, (
        "candidata contem artefato N2/workflow DSL proibido: "
        + ", ".join(str(path.relative_to(candidate_root)) for path in workflows)
    )
    models, provenance = n1_model_and_provenance_artifacts(candidate_root)
    assert models, "candidata sem modelo N1 contendo operacao/endpoint"
    assert provenance, "candidata sem artefato de proveniencia resolvivel para o modelo N1"
    unresolved_models = unresolved_n1_models(models, provenance, candidate_root)
    assert not unresolved_models, (
        "modelo N1 sem referencia de proveniencia resolvivel (a tabela pode estar separada): "
        + ", ".join(unresolved_models)
    )
    official_provenance = [
        path
        for path in provenance
        if OFFICIAL_SOURCE.search(path.read_text(encoding="utf-8", errors="ignore"))
    ]
    assert official_provenance, "proveniencia N1 sem URL oficial Tiny/Olist"

    literals = merge_literal_locations(
        python_domain_literals(candidate_root),
        model_domain_literals(models),
    )
    entries = trace_entries(candidate_root)
    assert entries, "candidata sem rastreabilidade final com fonte, locator e test_id"
    missing = []
    for literal in sorted(literals):
        mapped = any(
            entry_mentions_literal(entry, literal)
            and OFFICIAL_SOURCE.search(entry)
            and LOCATOR_EVIDENCE.search(entry)
            and TEST_REFERENCE.search(entry)
            for entry in entries
        )
        if not mapped:
            locations = ", ".join(str(path.relative_to(candidate_root)) for path in literals[literal])
            missing.append(f"{literal!r} ({locations})")
    assert not missing, (
        "literais de dominio sem fonte oficial, locator e teste na mesma entrada de rastreabilidade:\n- "
        + "\n- ".join(missing)
    )

    leaks = shared_core_violations(candidate_root, set(literals))
    assert not leaks, "shared core acoplado a Tiny/Olist:\n- " + "\n- ".join(leaks)
