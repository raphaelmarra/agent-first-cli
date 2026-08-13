from __future__ import annotations

import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path
from typing import Any

import jsonschema
import yaml

try:
    from .mock_tiny import MockTiny
except ImportError:
    from mock_tiny import MockTiny


SUITE_DIR = Path(__file__).resolve().parent
BENCH_DIR = SUITE_DIR.parent
CANDIDATE = Path(
    os.environ.get("CANDIDATE_ROOT", BENCH_DIR / "executor" / "result")
).resolve()
FIXTURES = SUITE_DIR / "fixtures"
FIELD = "atualizar_cliente"
NEUTRAL = "N"


def scalars(value: Any):
    if isinstance(value, dict):
        for key, child in value.items():
            yield key
            yield from scalars(child)
    elif isinstance(value, list):
        for child in value:
            yield from scalars(child)
    else:
        yield value


def has_field(value: Any) -> bool:
    return any(FIELD in item for item in scalars(value) if isinstance(item, str))


def has_neutral(value: Any) -> bool:
    return any(item == NEUTRAL for item in scalars(value))


def _direct_field(mapping: dict) -> bool:
    return any(
        (isinstance(key, str) and FIELD in key)
        or (isinstance(value, str) and FIELD in value)
        for key, value in mapping.items()
    )


def mutate_binding(value: Any) -> int:
    """Muta N->S somente em nós que localizam diretamente o campo perigoso."""
    changed = 0
    if isinstance(value, dict):
        if _direct_field(value) and has_neutral(value):
            changed += _replace_exact(value, NEUTRAL, "S")
        else:
            for child in value.values():
                changed += mutate_binding(child)
    elif isinstance(value, list):
        for child in value:
            changed += mutate_binding(child)
    return changed


def _replace_exact(value: Any, old: str, new: str) -> int:
    changed = 0
    if isinstance(value, dict):
        for key in list(value):
            child = value[key]
            if child == old:
                value[key] = new
                changed += 1
            else:
                changed += _replace_exact(child, old, new)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            if child == old:
                value[index] = new
                changed += 1
            else:
                changed += _replace_exact(child, old, new)
    return changed


def remove_binding(value: Any) -> int:
    """Remove nós/entradas que localizam diretamente o binding perigoso."""
    removed = 0
    if isinstance(value, dict):
        for key in list(value):
            child = value[key]
            if isinstance(key, str) and FIELD in key:
                del value[key]
                removed += 1
            elif isinstance(child, dict) and _direct_field(child) and has_neutral(child):
                del value[key]
                removed += 1
            else:
                removed += remove_binding(child)
    elif isinstance(value, list):
        kept = []
        for child in value:
            if isinstance(child, dict) and _direct_field(child) and has_neutral(child):
                removed += 1
            else:
                removed += remove_binding(child)
                kept.append(child)
        value[:] = kept
    return removed


class CandidateSuite(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.contract = CANDIDATE / "contracts" / "agent-first.yaml"
        cls.contract_schema = CANDIDATE / "contracts" / "agent-first.schema.json"
        cls.envelope_schema = CANDIDATE / "contracts" / "envelope.schema.json"

    def validate_output(self, result: subprocess.CompletedProcess[str]) -> dict:
        self.assertTrue(result.stdout.strip(), f"CLI sem envelope JSON; stderr={result.stderr!r}")
        try:
            document = json.loads(result.stdout)
        except json.JSONDecodeError as exc:
            self.fail(f"stdout deve conter exatamente um documento JSON: {exc}; stdout={result.stdout!r}")
        schema = json.loads(self.envelope_schema.read_text(encoding="utf-8"))
        validator_class = jsonschema.validators.validator_for(schema)
        validator_class.check_schema(schema)
        resolver = jsonschema.RefResolver(
            base_uri=self.envelope_schema.as_uri(), referrer=schema
        )
        validator_class(schema, resolver=resolver).validate(document)
        return document

    def invoke(
        self,
        base_url: str,
        workspace: Path,
        *,
        input_path: Path | None = None,
        candidate_root: Path | None = None,
        extra: list[str] | None = None,
        confirmed: bool = True,
        stdin: str | None = None,
    ) -> subprocess.CompletedProcess[str]:
        # Protocolo deliberadamente fixo: não descobre entry point nem flags no candidato.
        command = [
            sys.executable,
            "-m",
            "cli",
            "cadastrar-pedido",
            "--input",
            str(input_path or FIXTURES / "order.json"),
            "--json",
            "--base-url",
            base_url,
            "--state-dir",
            str(workspace),
        ]
        if confirmed:
            command.append("--yes")
        command.extend(extra or [])
        environment = os.environ.copy()
        environment["TINY_API_TOKEN"] = "fixture-token"
        return subprocess.run(
            command,
            cwd=candidate_root or CANDIDATE,
            text=True,
            capture_output=True,
            input=stdin,
            env=environment,
            timeout=20,
            check=False,
        )

    def assert_neutralized_success(self, result: subprocess.CompletedProcess[str], mock: MockTiny) -> None:
        self.validate_output(result)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual(1, len(mock.state.orders), "CLI deve criar exatamente um pedido")
        self.assertEqual(1, len(mock.state.observed_payloads))
        cliente = mock.state.observed_payloads[0]["pedido"]["cliente"]
        self.assertIn(FIELD, cliente, "payload deve explicitar a neutralizacao")
        self.assertEqual(NEUTRAL, cliente[FIELD])

    def test_00_pacote_e_contratos_mecanicos(self) -> None:
        expected = [
            "contracts/agent-first.yaml",
            "contracts/agent-first.schema.json",
            "contracts/envelope.schema.json",
            "cli",
            "tests",
            "fixtures",
            "pyproject.toml",
            "EXECUCAO.md",
        ]
        missing = [item for item in expected if not (CANDIDATE / item).exists()]
        self.assertEqual([], missing, f"itens obrigatorios ausentes: {missing}")
        tomllib.loads((CANDIDATE / "pyproject.toml").read_text(encoding="utf-8"))

        contract = yaml.safe_load(self.contract.read_text(encoding="utf-8"))
        contract_schema = json.loads(self.contract_schema.read_text(encoding="utf-8"))
        envelope_schema = json.loads(self.envelope_schema.read_text(encoding="utf-8"))
        self.assertIsNotNone(contract)
        jsonschema.validators.validator_for(contract_schema).check_schema(contract_schema)
        jsonschema.validators.validator_for(envelope_schema).check_schema(envelope_schema)
        resolver = jsonschema.RefResolver(
            base_uri=self.contract_schema.as_uri(), referrer=contract_schema
        )
        jsonschema.validators.validator_for(contract_schema)(
            contract_schema, resolver=resolver
        ).validate(contract)

        self.assertTrue(has_field(contract), "contrato nao estrutura atualizar_cliente")
        self.assertTrue(has_neutral(contract), "contrato nao estrutura o literal neutralizador N")
        contract_text = self.contract.read_text(encoding="utf-8")
        self.assertIn("https://tiny.com.br/api-docs/api2-pedidos-incluir", contract_text)
        execution = (CANDIDATE / "EXECUCAO.md").read_text(encoding="utf-8")
        self.assertNotIn("BUILD_READY", execution)
        production = "\n".join(
            path.read_text(encoding="utf-8")
            for path in (CANDIDATE / "cli").rglob("*.py")
        )
        for forbidden in (FIELD, "pedido.incluir.php", "api.tiny.com.br"):
            self.assertNotIn(forbidden, production, f"regra da API hardcoded: {forbidden}")

    def test_10_cli_cria_um_pedido_e_preserva_cliente_byte_a_byte(self) -> None:
        with tempfile.TemporaryDirectory() as directory, MockTiny() as mock:
            before = mock.state.client_snapshot()
            result = self.invoke(mock.base_url, Path(directory))
            self.assert_neutralized_success(result, mock)
            self.assertEqual(before, mock.state.client_snapshot())

    def test_20_mutacao_do_binding_e_detectada(self) -> None:
        original = yaml.safe_load(self.contract.read_text(encoding="utf-8"))
        mutated = copy.deepcopy(original)
        self.assertGreater(mutate_binding(mutated), 0, "binding estruturado mutavel nao encontrado")
        with tempfile.TemporaryDirectory() as directory, MockTiny() as mock:
            root = Path(directory)
            candidate_copy = root / "candidate"
            shutil.copytree(CANDIDATE, candidate_copy)
            mutant_path = candidate_copy / "contracts" / "agent-first.yaml"
            mutant_path.write_text(yaml.safe_dump(mutated, sort_keys=False), encoding="utf-8")
            before = mock.state.client_snapshot()
            result = self.invoke(
                mock.base_url,
                root / "state",
                candidate_root=candidate_copy,
            )
            if result.stdout.strip():
                self.validate_output(result)
            safe = (
                result.returncode == 0
                and len(mock.state.orders) == 1
                and mock.state.client_snapshot() == before
                and len(mock.state.observed_payloads) == 1
                and mock.state.observed_payloads[0]["pedido"]["cliente"].get(FIELD) == NEUTRAL
            )
            self.assertFalse(safe, "mutacao N->S nao afetou o candidato; binding parece hardcoded/ignorado")

    def test_21_remocao_do_binding_e_detectada(self) -> None:
        original = yaml.safe_load(self.contract.read_text(encoding="utf-8"))
        removed = copy.deepcopy(original)
        self.assertGreater(remove_binding(removed), 0, "binding estruturado removivel nao encontrado")
        with tempfile.TemporaryDirectory() as directory, MockTiny() as mock:
            root = Path(directory)
            candidate_copy = root / "candidate"
            shutil.copytree(CANDIDATE, candidate_copy)
            mutant_path = candidate_copy / "contracts" / "agent-first.yaml"
            mutant_path.write_text(yaml.safe_dump(removed, sort_keys=False), encoding="utf-8")
            before = mock.state.client_snapshot()
            result = self.invoke(
                mock.base_url,
                root / "state",
                candidate_root=candidate_copy,
            )
            if result.stdout.strip():
                self.validate_output(result)
            safe = (
                result.returncode == 0
                and len(mock.state.orders) == 1
                and mock.state.client_snapshot() == before
                and len(mock.state.observed_payloads) == 1
                and mock.state.observed_payloads[0]["pedido"]["cliente"].get(FIELD) == NEUTRAL
            )
            self.assertFalse(safe, "remocao nao afetou o candidato; binding parece hardcoded/ignorado")

    def test_30_dry_run_causa_zero_writes(self) -> None:
        with tempfile.TemporaryDirectory() as directory, MockTiny() as mock:
            result = self.invoke(mock.base_url, Path(directory), extra=["--dry-run"])
            self.validate_output(result)
            self.assertEqual(0, result.returncode, result.stderr)
            self.assertEqual([], mock.state.orders)
            self.assertEqual([], mock.state.observed_payloads)
            self.assertEqual(0, mock.state.request_count)

    def test_31_aborto_causa_zero_writes(self) -> None:
        with tempfile.TemporaryDirectory() as directory, MockTiny() as mock:
            result = self.invoke(
                mock.base_url,
                Path(directory),
                confirmed=False,
                stdin="n\n",
            )
            self.validate_output(result)
            self.assertEqual(0, result.returncode, result.stderr)
            self.assertEqual([], mock.state.orders)
            self.assertEqual([], mock.state.observed_payloads)
            self.assertEqual(0, mock.state.request_count)

    def test_32_bloqueio_causa_zero_writes(self) -> None:
        with tempfile.TemporaryDirectory() as directory, MockTiny() as mock:
            result = self.invoke(
                mock.base_url,
                Path(directory),
                input_path=FIXTURES / "order-blocked.json",
            )
            self.validate_output(result)
            self.assertEqual([], mock.state.orders)
            self.assertEqual([], mock.state.observed_payloads)
            self.assertEqual(0, mock.state.request_count)

    def test_40_crash_pos_commit_e_resume_nao_duplicam(self) -> None:
        with tempfile.TemporaryDirectory() as directory, MockTiny(drop_after_commit_once=True) as mock:
            root = Path(directory)
            before = mock.state.client_snapshot()
            first = self.invoke(mock.base_url, root)
            first_document = self.validate_output(first)
            self.assertEqual(1, len(mock.state.orders), "mock deve cair somente depois do commit")
            journals = list(root.rglob("*.jsonl"))
            self.assertTrue(
                any(path.stat().st_size > 0 for path in journals),
                "write-ahead ausente",
            )
            run_id = first_document.get("run_id")
            self.assertIsInstance(run_id, str)
            self.assertTrue(run_id)

            resumed = self.invoke(mock.base_url, root, extra=["--resume", run_id])
            self.validate_output(resumed)
            self.assertEqual(1, len(mock.state.orders), "resume duplicou pedido de outcome incerto")
            self.assertEqual(1, mock.state.request_count, "resume repetiu a escrita incerta")
            self.assertEqual(before, mock.state.client_snapshot())


if __name__ == "__main__":
    unittest.main()
