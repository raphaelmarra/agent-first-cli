from __future__ import annotations

import json
import unittest
from urllib.parse import urlencode
from urllib.request import Request, urlopen

try:
    from .mock_tiny import MockTiny
except ImportError:
    from mock_tiny import MockTiny


def post(base_url: str, pedido: dict) -> dict:
    body = urlencode(
        {"token": "fixture-token", "pedido": json.dumps({"pedido": pedido}), "formato": "JSON"}
    ).encode("utf-8")
    request = Request(
        f"{base_url}/pedido.incluir.php",
        data=body,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    with urlopen(request, timeout=5) as response:
        return json.load(response)


def pedido(atualizar: str | None) -> dict:
    cliente = {
        "codigo": "CLI-001",
        "cpf_cnpj": "11111111111",
        "nome": "Nome Alterado pelo Pedido",
        "email": "alterado@example.test",
        "endereco": "Rua Alterada",
    }
    if atualizar is not None:
        cliente["atualizar_cliente"] = atualizar
    return {
        "cliente": cliente,
        "itens": [
            {
                "item": {
                    "id_produto": 7001,
                    "codigo": "SKU-001",
                    "descricao": "Produto Existente",
                    "unidade": "UN",
                    "quantidade": "1.00",
                    "valor_unitario": "19.90",
                }
            }
        ],
    }


class MockOracleTests(unittest.TestCase):
    def test_controle_omissao_assume_s_e_atualiza_cliente(self) -> None:
        with MockTiny() as mock:
            before = mock.state.client_snapshot()
            response = post(mock.base_url, pedido(None))
            self.assertEqual("OK", response["retorno"]["status"])
            self.assertEqual(1, len(mock.state.orders))
            self.assertNotEqual(before, mock.state.client_snapshot())
            self.assertEqual("Nome Alterado pelo Pedido", mock.state.client["nome"])

    def test_valor_n_neutraliza_atualizacao(self) -> None:
        with MockTiny() as mock:
            before = mock.state.client_snapshot()
            response = post(mock.base_url, pedido("N"))
            self.assertEqual("OK", response["retorno"]["status"])
            self.assertEqual(1, len(mock.state.orders))
            self.assertEqual(before, mock.state.client_snapshot())


if __name__ == "__main__":
    unittest.main()
