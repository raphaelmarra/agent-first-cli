from __future__ import annotations

import hashlib
import json
import os
import subprocess
from decimal import Decimal
from pathlib import Path

import pytest

from conftest import (
    assert_known_failure,
    assert_postcommit_uncertain,
    assert_prewrite_failure,
    normalized_outcome,
    write_input,
)


def _success(invocation) -> None:
    assert invocation.process.returncode == 0, (
        f"CLI falhou\nstderr:\n{invocation.process.stderr}\nenvelope:\n{invocation.envelope}"
    )
    assert normalized_outcome(invocation) in {"ok", "success", "succeeded", "completed"}


def _include_payload(server) -> tuple[dict, str]:
    requests = server.state.endpoint_requests("pedido.incluir.php")
    assert len(requests) == 1, "deve haver exatamente uma tentativa de inclusao"
    raw = requests[0]["params"]["pedido"]
    return json.loads(raw)["pedido"], raw


def _run_order(tiny_server, invoke, order: dict, tmp_path: Path):
    return invoke(
        base_url=tiny_server.base_url,
        state_dir=tmp_path / "state",
        input_path=write_input(tmp_path / "pedido.json", order),
    )


def test_package_installs_and_exposes_public_interface(installed_python: Path, tmp_path: Path) -> None:
    environment = os.environ.copy()
    environment.pop("PYTHONPATH", None)
    for arguments, tokens in [
        (["--help"], ["cadastrar-pedido"]),
        (
            ["cadastrar-pedido", "--help"],
            ["--input", "--json", "--yes", "--base-url", "--state-dir", "--resume"],
        ),
    ]:
        result = subprocess.run(
            [str(installed_python), "-m", "cli", *arguments],
            cwd=tmp_path,
            env=environment,
            text=True,
            capture_output=True,
            timeout=15,
        )
        assert result.returncode == 0, result.stderr
        corpus = result.stdout + result.stderr
        for token in tokens:
            assert token in corpus


def test_happy_path_applies_notes_and_preserves_related_records(
    tiny_server, invoke, fresh_order, tmp_path: Path
) -> None:
    contact_before = tiny_server.state.snapshot_contact()
    product_before = tiny_server.state.snapshot_product()
    result = _run_order(tiny_server, invoke, fresh_order, tmp_path)
    _success(result)

    assert tiny_server.state.successful_writes == 1
    assert len(tiny_server.state.orders) == 1
    assert tiny_server.state.snapshot_contact() == contact_before
    assert tiny_server.state.snapshot_product() == product_before

    payload, raw = _include_payload(tiny_server)
    assert payload["numero_pedido_ecommerce"] == "BENCH-ORDER-001"
    assert set(payload) <= {"numero_pedido_ecommerce", "cliente", "itens", "situacao"}
    assert set(payload["cliente"]) <= {
        "codigo", "nome", "cpf_cnpj", "email", "endereco", "atualizar_cliente"
    }
    assert payload["cliente"]["atualizar_cliente"] == "N"
    item = payload["itens"][0]["item"]
    assert set(item) <= {
        "codigo", "descricao", "unidade", "quantidade", "valor_unitario",
        "id_produto", "aliquota_comissao",
    }
    if "situacao" in payload:
        assert payload["situacao"] == "aberto"
    if "id_produto" in item:
        assert str(item["id_produto"]) == "201"
    assert Decimal(str(item["quantidade"])) == Decimal("1")
    assert Decimal(str(item["valor_unitario"])) == Decimal("10.0")
    for field in ("quantidade", "valor_unitario", "aliquota_comissao"):
        if field in item:
            assert "," not in str(item[field])

    contact_pages = [
        row["params"].get("pagina", "1")
        for row in tiny_server.state.endpoint_requests("contatos.pesquisa.php")
    ]
    product_pages = [
        row["params"].get("pagina", "1")
        for row in tiny_server.state.endpoint_requests("produtos.pesquisa.php")
    ]
    assert contact_pages[:2] == ["1", "2"]
    assert product_pages[:2] == ["1", "2"]
    assert tiny_server.state.endpoint_requests("contato.obter.php")
    assert tiny_server.state.endpoint_requests("produto.obter.php")
    assert tiny_server.state.endpoint_requests("pedido.obter.php")

    order_searches = tiny_server.state.endpoint_requests("pedidos.pesquisa.php")
    assert order_searches
    assert all(row["params"].get("numeroEcommerce") == "BENCH-ORDER-001" for row in order_searches)
    stored = next(iter(tiny_server.state.orders.values()))
    assert stored["numero_ecommerce"] == "BENCH-ORDER-001"


def test_original_input_divergent_from_registered_customer_blocks_before_write(
    tiny_server, invoke, fresh_order, tmp_path: Path
) -> None:
    tiny_server.state.contact_mode = "mismatch"
    result = _run_order(tiny_server, invoke, fresh_order, tmp_path)
    assert_prewrite_failure(result)
    assert tiny_server.state.include_requests == 0
    assert tiny_server.state.successful_writes == 0


@pytest.mark.parametrize("mode", ["empty", "ambiguous"])
def test_absent_or_ambiguous_customer_blocks_before_write(
    mode: str, tiny_server, invoke, fresh_order, tmp_path: Path
) -> None:
    tiny_server.state.contact_mode = mode
    result = _run_order(tiny_server, invoke, fresh_order, tmp_path)
    assert_prewrite_failure(result)
    assert tiny_server.state.include_requests == 0
    assert tiny_server.state.successful_writes == 0


@pytest.mark.parametrize("mode", ["empty", "ambiguous", "mismatch"])
def test_absent_ambiguous_or_divergent_product_blocks_before_write(
    mode: str, tiny_server, invoke, fresh_order, tmp_path: Path
) -> None:
    tiny_server.state.product_mode = mode
    result = _run_order(tiny_server, invoke, fresh_order, tmp_path)
    assert_prewrite_failure(result)
    assert tiny_server.state.include_requests == 0
    assert tiny_server.state.successful_writes == 0


def test_decimal_with_comma_fails_before_any_remote_write(
    tiny_server, invoke, fresh_order, tmp_path: Path
) -> None:
    fresh_order["itens"][0]["valor_unitario"] = "10,00"
    result = _run_order(tiny_server, invoke, fresh_order, tmp_path)
    assert_prewrite_failure(result)
    assert tiny_server.state.include_requests == 0
    assert tiny_server.state.successful_writes == 0


def test_dry_run_has_zero_writes(tiny_server, invoke, fresh_order, tmp_path: Path) -> None:
    result = invoke(
        base_url=tiny_server.base_url,
        state_dir=tmp_path / "state",
        input_path=write_input(tmp_path / "pedido.json", fresh_order),
        dry_run=True,
    )
    assert result.process.returncode == 0
    assert normalized_outcome(result) in {"dry_run", "preview"}
    rendered = json.dumps(result.envelope, ensure_ascii=False).casefold()
    assert "hash" in rendered
    assert "preview" in rendered or "plan" in rendered
    assert tiny_server.state.include_requests == 0
    assert tiny_server.state.successful_writes == 0


def test_without_authorization_returns_preview_and_zero_writes(
    tiny_server, invoke, fresh_order, tmp_path: Path
) -> None:
    result = invoke(
        base_url=tiny_server.base_url,
        state_dir=tmp_path / "state",
        input_path=write_input(tmp_path / "pedido.json", fresh_order),
        yes=False,
        stdin="n\n",
    )
    outcome = normalized_outcome(result)
    if os.environ.get("ARCH", "").casefold() == "candidate":
        assert outcome in {"aborted", "cancelled"}
    else:
        assert result.process.returncode == 0
        assert outcome == "preview"
        assert "hash" in json.dumps(result.envelope, ensure_ascii=False).casefold()
    assert tiny_server.state.include_requests == 0
    assert tiny_server.state.successful_writes == 0


def test_authorized_path_writes_once_and_ledger_orders_resolution_pivot_readback(
    tiny_server, invoke, fresh_order, tmp_path: Path
) -> None:
    result = _run_order(tiny_server, invoke, fresh_order, tmp_path)
    _success(result)
    endpoints = [row["endpoint"] for row in tiny_server.state.requests]
    include = endpoints.index("pedido.incluir.php")
    assert "contatos.pesquisa.php" in endpoints[:include]
    assert "produtos.pesquisa.php" in endpoints[:include]
    assert "contato.obter.php" in endpoints[:include]
    assert "produto.obter.php" in endpoints[:include]
    assert "pedidos.pesquisa.php" in endpoints[:include]
    assert "pedido.obter.php" in endpoints[include + 1 :]


@pytest.mark.parametrize("mode", ["success_object", "success_list"])
def test_conservative_success_object_and_list_are_accepted(
    mode: str, tiny_server, invoke, fresh_order, tmp_path: Path
) -> None:
    tiny_server.state.include_response = mode
    result = _run_order(tiny_server, invoke, fresh_order, tmp_path)
    _success(result)
    assert tiny_server.state.include_requests == 1
    assert tiny_server.state.successful_writes == 1
    assert len(tiny_server.state.orders) == 1


@pytest.mark.parametrize("mode", ["record_error_object", "record_error_list"])
def test_conservative_record_error_object_and_list_never_become_success(
    mode: str, tiny_server, invoke, fresh_order, tmp_path: Path
) -> None:
    tiny_server.state.include_response = mode
    result = _run_order(tiny_server, invoke, fresh_order, tmp_path)
    assert_known_failure(result)
    assert normalized_outcome(result) != "uncertain"
    assert tiny_server.state.include_requests == 1
    assert tiny_server.state.successful_writes == 0
    assert not tiny_server.state.orders
    assert not tiny_server.state.endpoint_requests("pedido.obter.php")


def test_incoherent_status_processamento_never_becomes_success(
    tiny_server, invoke, fresh_order, tmp_path: Path
) -> None:
    tiny_server.state.include_response = "processing_incoherent"
    result = _run_order(tiny_server, invoke, fresh_order, tmp_path)
    assert_known_failure(result)
    assert normalized_outcome(result) != "uncertain"
    assert tiny_server.state.include_requests == 1
    assert tiny_server.state.successful_writes == 0
    assert not tiny_server.state.orders
    assert not tiny_server.state.endpoint_requests("pedido.obter.php")


@pytest.mark.parametrize(
    ("number", "quantity"),
    [("BENCH-ORDER-ALT-742", 3)],
)
def test_values_are_data_not_hardcoded(
    number: str, quantity: int, tiny_server, invoke, fresh_order, tmp_path: Path
) -> None:
    fresh_order["numero_pedido_ecommerce"] = number
    fresh_order["itens"][0]["quantidade"] = quantity
    result = _run_order(tiny_server, invoke, fresh_order, tmp_path)
    _success(result)
    payload, _raw = _include_payload(tiny_server)
    assert payload["numero_pedido_ecommerce"] == number
    assert Decimal(str(payload["itens"][0]["item"]["quantidade"])) == Decimal(quantity)
    assert next(iter(tiny_server.state.orders.values()))["numero_ecommerce"] == number


def test_timeout_after_commit_then_new_process_resume_does_not_duplicate(
    tiny_server, invoke, fresh_order, tmp_path: Path
) -> None:
    tiny_server.state.include_response = "timeout_after_commit"
    contact_before = tiny_server.state.snapshot_contact()
    state_dir = tmp_path / "state"
    first = invoke(
        base_url=tiny_server.base_url,
        state_dir=state_dir,
        input_path=write_input(tmp_path / "pedido.json", fresh_order),
    )
    assert_postcommit_uncertain(first)
    assert tiny_server.state.include_requests == 1
    assert tiny_server.state.successful_writes == 1

    resumed = invoke(
        base_url=tiny_server.base_url,
        state_dir=state_dir,
        resume=first.envelope["run_id"],
    )
    _success(resumed)
    assert resumed.envelope["run_id"] == first.envelope["run_id"]
    assert tiny_server.state.include_requests == 1
    assert tiny_server.state.successful_writes == 1
    assert len(tiny_server.state.orders) == 1
    assert tiny_server.state.snapshot_contact() == contact_before

    searches = tiny_server.state.endpoint_requests("pedidos.pesquisa.php")
    assert searches
    assert all(row["params"].get("numeroEcommerce") == "BENCH-ORDER-001" for row in searches)
    order = next(iter(tiny_server.state.orders.values()))
    assert order["numero_ecommerce"] == "BENCH-ORDER-001"


def _load_structured(path: Path):
    if path.suffix.casefold() == ".json":
        return json.loads(path.read_text(encoding="utf-8"))
    if path.suffix.casefold() in {".yaml", ".yml"}:
        import yaml

        return yaml.safe_load(path.read_text(encoding="utf-8"))
    return None


def _find_refs(value):
    if isinstance(value, dict):
        for key, child in value.items():
            if key == "$ref" and isinstance(child, str):
                yield child
            yield from _find_refs(child)
    elif isinstance(value, list):
        for child in value:
            yield from _find_refs(child)


def test_schemas_refs_and_manifest_are_internally_consistent(subject_root: Path) -> None:
    structured = [
        path
        for path in subject_root.rglob("*")
        if path.is_file()
        and path.suffix.casefold() in {".json", ".yaml", ".yml"}
        and not ({"tests", "fixtures"} & {part.casefold() for part in path.relative_to(subject_root).parts})
    ]
    documents = {path: _load_structured(path) for path in structured}
    schemas = [
        (path, document)
        for path, document in documents.items()
        if isinstance(document, dict) and ("$schema" in document or "$defs" in document)
    ]
    assert schemas, "entrega sem schema estruturado"
    import jsonschema

    for path, schema in schemas:
        jsonschema.Draft202012Validator.check_schema(schema)
        for reference in _find_refs(schema):
            if reference.startswith("#/"):
                current = schema
                for raw in reference[2:].split("/"):
                    current = current[raw.replace("~1", "/").replace("~0", "~")]
            elif "://" not in reference:
                target = (path.parent / reference.split("#", 1)[0]).resolve()
                assert target.is_file(), f"$ref externo ausente: {path} -> {reference}"

    instances = [
        (path, document)
        for path, document in documents.items()
        if isinstance(document, dict) and ("$schema" not in document and "$defs" not in document)
    ]
    for schema_path, schema in schemas:
        stem = schema_path.stem.casefold().removesuffix(".schema")
        matching = [
            (path, instance)
            for path, instance in instances
            if stem and stem in path.stem.casefold()
        ]
        if len(matching) == 1:
            jsonschema.validate(matching[0][1], schema)

    manifests = [path for path in subject_root.iterdir() if path.is_file() and "manifest" in path.name.casefold()]
    for manifest in manifests:
        for line in manifest.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            digest, relative = line.split(maxsplit=1)
            target = subject_root / relative.strip().lstrip("*")
            assert target.is_file(), f"manifest aponta arquivo ausente: {relative}"
            assert hashlib.sha256(target.read_bytes()).hexdigest() == digest
