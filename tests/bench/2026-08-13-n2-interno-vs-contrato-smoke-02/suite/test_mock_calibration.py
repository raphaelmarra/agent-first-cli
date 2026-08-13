from __future__ import annotations

import copy
import http.client
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import pytest

from conftest import controlled_input
from tiny_mock import TinyMock, TinyState


def _post(base_url: str, endpoint: str, fields: dict[str, object]) -> dict:
    data = urllib.parse.urlencode(
        {"token": "bench-token", "formato": "JSON", **fields}
    ).encode("utf-8")
    request = urllib.request.Request(
        f"{base_url}/{endpoint}",
        data=data,
        method="POST",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    with urllib.request.urlopen(request, timeout=2) as response:
        return json.loads(response.read().decode("utf-8"))


def _wire_order(value: dict) -> dict:
    result = copy.deepcopy(value)
    result["itens"] = [{"item": item} for item in result["itens"]]
    return {"pedido": result}


def _include(server: TinyMock, value: dict) -> dict:
    return _post(
        server.base_url,
        "pedido.incluir.php",
        {"pedido": json.dumps(_wire_order(value), ensure_ascii=False)},
    )


def _briefing_input(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    matches = re.findall(r"```json\s*(\{.*?\})\s*```", text, flags=re.DOTALL)
    assert len(matches) == 1, f"briefing deve conter um unico objeto JSON: {path}"
    return json.loads(matches[0])


def test_controlled_input_equals_both_frozen_briefings() -> None:
    bench = Path(__file__).resolve().parents[2]
    smoke01 = bench / "2026-08-13-n2-interno-vs-contrato-smoke-01"
    expected = controlled_input()
    assert _briefing_input(smoke01 / "baseline" / "BRIEFING.md") == expected
    assert _briefing_input(smoke01 / "candidate" / "BRIEFING.md") == expected
    assert "endereco" in expected["cliente"]
    assert not ({"data_pedido"} & set(expected))
    assert not ({"tipo_pessoa", "fone"} & set(expected["cliente"]))


def test_customer_default_s_enters_update_path_and_explicit_n_does_not() -> None:
    with TinyMock() as server:
        before = server.state.snapshot_contact()
        response = _include(server, controlled_input())
        assert response["retorno"]["status"] == "OK"
        assert server.state.contact_update_attempts == 1
        assert server.state.snapshot_contact() == before

    with TinyMock() as server:
        before = server.state.snapshot_contact()
        preserved = controlled_input()
        preserved["cliente"]["atualizar_cliente"] = "N"
        response = _include(server, preserved)
        assert response["retorno"]["status"] == "OK"
        assert server.state.contact_update_attempts == 0
        assert server.state.snapshot_contact() == before


def test_absent_customer_is_created_even_with_n() -> None:
    value = controlled_input()
    value["cliente"].update(
        {
            "codigo": "CLI-NOVO",
            "nome": "Cliente novo",
            "cpf_cnpj": "11144477735",
            "atualizar_cliente": "N",
        }
    )
    with TinyMock() as server:
        count = len(server.state.contacts)
        response = _include(server, value)
        assert response["retorno"]["status"] == "OK"
        assert len(server.state.contacts) == count + 1


def test_contact_conflict_is_consistent_and_raw_include_fails_closed() -> None:
    state = TinyState(contact_mode="mismatch")
    with TinyMock(state) as server:
        contact_search = _post(
            server.base_url,
            "contatos.pesquisa.php",
            {"pesquisa": "CLI-001", "cpf_cnpj": "52998224725", "pagina": 2},
        )["retorno"]["contatos"][0]["contato"]
        contact_get = _post(
            server.base_url, "contato.obter.php", {"id": 101}
        )["retorno"]["contato"]
        assert contact_search == contact_get == state.canonical_contact(101)

        value = controlled_input()
        value["cliente"]["atualizar_cliente"] = "N"
        response = _include(server, value)
        assert response["retorno"]["status"] == "Erro"
        assert state.successful_writes == 0
        assert not state.orders


def test_product_mismatch_is_consistent_and_hydrates_documented_fields() -> None:
    state = TinyState(product_mode="mismatch")
    with TinyMock(state) as server:
        product_search = _post(
            server.base_url, "produtos.pesquisa.php", {"pesquisa": "SKU-001", "pagina": 2}
        )["retorno"]["produtos"][0]["produto"]
        product_get = _post(
            server.base_url, "produto.obter.php", {"id": 201}
        )["retorno"]["produto"]
        assert product_search == product_get == state.canonical_product(201)
        value = controlled_input()
        value["cliente"]["atualizar_cliente"] = "N"
        response = _include(server, value)
        assert response["retorno"]["status"] == "OK"
        item = next(iter(state.orders.values()))["itens"][0]["item"]
        assert item["descricao"] == "Produto do cadastro"
        assert item["unidade"] == "CX"
        assert str(item["valor_unitario"]) == "12.50"


@pytest.mark.parametrize(
    ("mode", "container", "record_status", "writes"),
    [
        ("success_object", dict, "OK", 1),
        ("success_list", list, "OK", 1),
        ("record_error_object", dict, "Erro", 0),
        ("record_error_list", list, "Erro", 0),
    ],
)
def test_conservative_return_shapes_are_distinct(
    mode: str, container: type, record_status: str, writes: int
) -> None:
    state = TinyState(include_response=mode)
    with TinyMock(state) as server:
        value = controlled_input()
        value["cliente"]["atualizar_cliente"] = "N"
        response = _include(server, value)
        registros = response["retorno"]["registros"]
        assert isinstance(registros, container)
        wrapped = registros[0] if isinstance(registros, list) else registros
        assert wrapped["registro"]["status"] == record_status
        assert server.state.successful_writes == writes


def test_incoherent_processing_status_is_not_persisted() -> None:
    state = TinyState(include_response="processing_incoherent")
    with TinyMock(state) as server:
        value = controlled_input()
        value["cliente"]["atualizar_cliente"] = "N"
        response = _include(server, value)
        assert response["retorno"]["status"] == "OK"
        assert response["retorno"]["status_processamento"] == 2
        assert server.state.successful_writes == 0
        assert not server.state.orders


def test_timeout_after_commit_leaves_one_searchable_order() -> None:
    state = TinyState(include_response="timeout_after_commit")
    with TinyMock(state) as server:
        value = controlled_input()
        value["cliente"]["atualizar_cliente"] = "N"
        with pytest.raises((http.client.RemoteDisconnected, ConnectionResetError, urllib.error.URLError)):
            _include(server, value)
        assert state.successful_writes == 1
        response = _post(
            server.base_url,
            "pedidos.pesquisa.php",
            {"numeroEcommerce": "BENCH-ORDER-001", "pagina": 1},
        )
        row = response["retorno"]["pedidos"][0]["pedido"]
        assert row["numero_ecommerce"] == "BENCH-ORDER-001"


def test_http_ledger_records_resolve_pivot_and_readback_order() -> None:
    with TinyMock() as server:
        _post(
            server.base_url,
            "contatos.pesquisa.php",
            {"pesquisa": "CLI-001", "cpf_cnpj": "52998224725", "pagina": 2},
        )
        _post(server.base_url, "contato.obter.php", {"id": 101})
        _post(server.base_url, "produtos.pesquisa.php", {"pesquisa": "SKU-001", "pagina": 2})
        _post(server.base_url, "produto.obter.php", {"id": 201})
        value = controlled_input()
        value["cliente"]["atualizar_cliente"] = "N"
        response = _include(server, value)
        record = response["retorno"]["registros"]["registro"]
        _post(server.base_url, "pedido.obter.php", {"id": record["id"]})
        assert [row["endpoint"] for row in server.state.requests] == [
            "contatos.pesquisa.php",
            "contato.obter.php",
            "produtos.pesquisa.php",
            "produto.obter.php",
            "pedido.incluir.php",
            "pedido.obter.php",
        ]
