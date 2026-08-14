from __future__ import annotations

import unittest

from cli.tiny_order import OPEN_SITUATION, build_payload, validate_input


class DomainUnitTest(unittest.TestCase):
    def test_payload_explicitly_sets_documented_open_situation(self) -> None:
        payload = build_payload(10, [(100, 2, 19.9)])
        self.assertEqual(OPEN_SITUATION, 0)
        self.assertEqual(payload, {"situacao": 0, "idContato": 10, "itens": [{"produto": {"id": 100}, "quantidade": 2, "valorUnitario": 19.9}]})

    def test_input_validation_rejects_bool_as_number_and_extra_fields(self) -> None:
        with self.assertRaises(ValueError):
            validate_input({"chaveExterna": "x", "cliente": {"codigo": "c"}, "itens": [{"codigoProduto": "p", "quantidade": True, "valorUnitario": 1}]})
        with self.assertRaises(ValueError):
            validate_input({"chaveExterna": "x", "cliente": {"codigo": "c", "nome": "x"}, "itens": [{"codigoProduto": "p", "quantidade": 1, "valorUnitario": 1}]})


if __name__ == "__main__":
    unittest.main()
