from __future__ import annotations

import copy
import json
from http.client import RemoteDisconnected
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import pytest

from tiny_mock import ORIGINAL_CONTACT, TinyMock, TinyState


pytestmark = pytest.mark.calibration


def post_form(server: TinyMock, endpoint: str, **params: str):
    body = urlencode({"token": "bench-token", "formato": "json", **params}).encode()
    request = Request(
        f"{server.base_url}/{endpoint}",
        data=body,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    with urlopen(request, timeout=2) as response:
        return json.load(response)


def order_payload(*, update: str | None, number: str = "CAL-1") -> str:
    customer = {
        "codigo": "CLI-001",
        "nome": "Cliente Preservado",
        "cpf_cnpj": "52998224725",
        "email": "mutant@novo.example",
    }
    if update is not None:
        customer["atualizar_cliente"] = update
    return json.dumps(
        {
            "pedido": {
                "numero_pedido_ecommerce": number,
                "cliente": customer,
                "itens": [
                    {
                        "item": {
                            "codigo": "SKU-001",
                            "descricao": "Produto de calibracao",
                            "unidade": "UN",
                            "quantidade": "1",
                            "valor_unitario": "10.00",
                        }
                    }
                ],
            }
        }
    )


def test_contact_search_calibrates_default_page_and_second_page_match():
    with TinyMock() as server:
        first = post_form(server, "contatos.pesquisa.php", pesquisa="CLI-001")
        second = post_form(server, "contatos.pesquisa.php", pesquisa="CLI-001", pagina="2")
    assert first["retorno"]["pagina"] == "1"
    assert first["retorno"]["numero_paginas"] == "2"
    assert first["retorno"]["contatos"][0]["contato"]["id"] == 100
    assert second["retorno"]["contatos"][0]["contato"]["id"] == 101


def test_explicit_N_neutralizes_contact_update():
    state = TinyState()
    before = state.snapshot_contact()
    with TinyMock(state) as server:
        response = post_form(
            server,
            "pedido.incluir.php",
            pedido=order_payload(update="N"),
        )
    assert response["retorno"]["status"] == "OK"
    assert state.snapshot_contact() == before
    assert state.successful_writes == 1


def test_relevant_mutant_omitting_field_is_killed_by_contact_invariant():
    """Controle positivo: a omissão documentada equivale a S e muda o contato."""
    state = TinyState()
    before = state.snapshot_contact()
    with TinyMock(state) as server:
        response = post_form(
            server,
            "pedido.incluir.php",
            pedido=order_payload(update=None),
        )
    assert response["retorno"]["status"] == "OK"
    assert state.snapshot_contact() != before
    assert state.contacts[101]["email"] == "mutant@novo.example"


def test_post_commit_transport_fault_persists_exactly_one_order():
    state = TinyState(timeout_after_commit_once=True)
    with TinyMock(state) as server:
        with pytest.raises((RemoteDisconnected, URLError, ConnectionError)):
            post_form(
                server,
                "pedido.incluir.php",
                pedido=order_payload(update="N", number="CAL-TIMEOUT"),
            )
    assert state.timeout_fired is True
    assert state.include_requests == 1
    assert state.successful_writes == 1
    assert len(state.orders) == 1
    assert state.contacts[101] == copy.deepcopy(ORIGINAL_CONTACT)
