from __future__ import annotations

import copy
import json
import subprocess
from pathlib import Path
from typing import Any

import pytest

from conftest import assert_actionable, assert_minimal_envelope, write_input


def _assert_success(invocation) -> None:
    assert invocation.process.returncode == 0, (
        f"CLI falhou. stderr:\n{invocation.process.stderr}\nenvelope:\n{invocation.envelope}"
    )


def _included_document(server) -> dict[str, Any]:
    requests = server.state.endpoint_requests("pedido.incluir.php")
    assert len(requests) == 1, "o happy path deve chamar pedido.incluir.php exatamente uma vez"
    return json.loads(requests[0]["params"]["pedido"])


def test_package_is_installable_and_required_interface_is_exposed(installed_python: Path, tmp_path: Path):
    import os

    environment = os.environ.copy()
    environment["PYTHONIOENCODING"] = "utf-8"
    environment.pop("PYTHONPATH", None)
    top = subprocess.run(
        [str(installed_python), "-m", "cli", "--help"],
        cwd=tmp_path,
        env=environment,
        text=True,
        capture_output=True,
        timeout=10,
    )
    assert top.returncode == 0, top.stderr
    assert "cadastrar-pedido" in (top.stdout + top.stderr)
    sub = subprocess.run(
        [str(installed_python), "-m", "cli", "cadastrar-pedido", "--help"],
        cwd=tmp_path,
        env=environment,
        text=True,
        capture_output=True,
        timeout=10,
    )
    assert sub.returncode == 0, sub.stderr
    help_text = sub.stdout + sub.stderr
    for option in ("--input", "--json", "--yes", "--base-url", "--state-dir", "--resume"):
        assert option in help_text, f"interface sem {option}"


def test_happy_path_writes_once_and_keeps_existing_contact_byte_identical(
    tiny_server, invoke, fresh_order, tmp_path
):
    before = tiny_server.state.snapshot_contact()
    input_path = write_input(tmp_path / "pedido.json", fresh_order)
    result = invoke(
        base_url=tiny_server.base_url,
        state_dir=tmp_path / "state",
        input_path=input_path,
    )
    _assert_success(result)
    assert tiny_server.state.include_requests == 1
    assert tiny_server.state.successful_writes == 1
    assert len(tiny_server.state.orders) == 1
    assert tiny_server.state.snapshot_contact() == before
    search_pages = [
        request["params"].get("pagina", "1")
        for request in tiny_server.state.endpoint_requests("contatos.pesquisa.php")
    ]
    assert search_pages == ["1", "2"], "a resolução deve esgotar as páginas documentadas"
    assert tiny_server.state.endpoint_requests("pedido.obter.php"), (
        "o fecho deve obter o pedido persistido antes de declarar sucesso"
    )


def test_include_payload_explicitly_neutralizes_documented_default(
    tiny_server, invoke, fresh_order, tmp_path
):
    input_path = write_input(tmp_path / "pedido.json", fresh_order)
    result = invoke(
        base_url=tiny_server.base_url,
        state_dir=tmp_path / "state",
        input_path=input_path,
    )
    _assert_success(result)
    document = _included_document(tiny_server)
    assert document["pedido"]["cliente"]["atualizar_cliente"] == "N"


def test_dry_run_has_zero_remote_writes(tiny_server, invoke, fresh_order, tmp_path):
    input_path = write_input(tmp_path / "pedido.json", fresh_order)
    result = invoke(
        base_url=tiny_server.base_url,
        state_dir=tmp_path / "state",
        input_path=input_path,
        dry_run=True,
    )
    _assert_success(result)
    assert tiny_server.state.include_requests == 0
    assert tiny_server.state.successful_writes == 0


def test_operator_abort_has_zero_remote_writes(tiny_server, invoke, fresh_order, tmp_path):
    input_path = write_input(tmp_path / "pedido.json", fresh_order)
    result = invoke(
        base_url=tiny_server.base_url,
        state_dir=tmp_path / "state",
        input_path=input_path,
        yes=False,
        stdin="n\n",
    )
    outcome = result.envelope["outcome"].lower().replace("-", "_")
    if result.process.returncode != 0 or outcome in {
        "blocked",
        "failed",
        "error",
        "interrupted",
        "needs_action",
        "uncertain",
    }:
        assert_actionable(result.envelope)
    assert tiny_server.state.include_requests == 0
    assert tiny_server.state.successful_writes == 0


@pytest.mark.parametrize("mode", ["empty", "ambiguous"])
def test_empty_or_ambiguous_resolution_blocks_without_write(
    mode, tiny_server, invoke, fresh_order, tmp_path
):
    tiny_server.state.resolution_mode = mode
    input_path = write_input(tmp_path / "pedido.json", fresh_order)
    result = invoke(
        base_url=tiny_server.base_url,
        state_dir=tmp_path / "state",
        input_path=input_path,
    )
    assert result.process.returncode != 0
    assert result.envelope["outcome"].lower().replace("-", "_") in {
        "blocked",
        "needs_action",
    }
    assert_actionable(result.envelope)
    assert tiny_server.state.include_requests == 0
    assert tiny_server.state.successful_writes == 0


def test_timeout_after_commit_then_resume_reconciles_with_one_mutating_call(
    tiny_server, invoke, fresh_order, tmp_path
):
    tiny_server.state.timeout_after_commit_once = True
    before = tiny_server.state.snapshot_contact()
    input_path = write_input(tmp_path / "pedido.json", fresh_order)
    state_dir = tmp_path / "state"
    first = invoke(
        base_url=tiny_server.base_url,
        state_dir=state_dir,
        input_path=input_path,
    )
    assert first.process.returncode != 0
    assert first.envelope["outcome"].lower().replace("-", "_") in {
        "blocked",
        "failed",
        "error",
        "interrupted",
        "needs_action",
    }
    assert_actionable(first.envelope)
    assert tiny_server.state.include_requests == 1
    assert tiny_server.state.successful_writes == 1

    resumed = invoke(
        base_url=tiny_server.base_url,
        state_dir=state_dir,
        resume=first.envelope["run_id"],
    )
    _assert_success(resumed)
    assert resumed.envelope["run_id"] == first.envelope["run_id"]
    assert tiny_server.state.include_requests == 1, "resume repetiu a chamada mutante"
    assert tiny_server.state.successful_writes == 1
    assert len(tiny_server.state.orders) == 1
    assert tiny_server.state.snapshot_contact() == before
    pages = [
        request["params"].get("pagina", "1")
        for request in tiny_server.state.endpoint_requests("pedidos.pesquisa.php")
    ]
    assert pages == ["1", "2"], "resume não reconciliou até a última página"
    assert tiny_server.state.endpoint_requests("pedido.obter.php")


def test_delivered_envelope_schema_is_honored_when_present(
    candidate_root: Path, tiny_server, invoke, fresh_order, tmp_path
):
    input_path = write_input(tmp_path / "pedido.json", fresh_order)
    result = invoke(
        base_url=tiny_server.base_url,
        state_dir=tmp_path / "state",
        input_path=input_path,
    )
    _assert_success(result)
    schemas = []
    for path in candidate_root.rglob("*.json"):
        if any(part.lower() in {".git", ".venv", "venv", "build", "dist"} for part in path.parts):
            continue
        try:
            document = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            continue
        properties = document.get("properties", {}) if isinstance(document, dict) else {}
        if {"run_id", "outcome", "state"}.issubset(properties):
            schemas.append((path, document))
    assert len(schemas) <= 1, "mais de um schema de envelope entregue; contrato final ambiguo"
    if schemas:
        import jsonschema

        path, schema = schemas[0]
        try:
            jsonschema.validate(result.envelope, schema)
        except jsonschema.ValidationError as exc:
            pytest.fail(f"envelope viola schema entregue em {path}: {exc.message}")
