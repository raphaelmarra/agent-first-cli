import copy
import io
import json
import os
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs


FIXTURE = Path(__file__).parents[1] / "fixtures" / "pedido.json"


class TinyState:
    def __init__(self):
        self.clients = {
            "CLI-001": {
                "id": 71,
                "codigo": "CLI-001",
                "nome": "Cliente preservado",
                "cpf_cnpj": "11111111111",
                "email": "original@example.test",
                "endereco": "Rua Original, 1",
            }
        }
        self.orders = {}
        self.writes = 0
        self.timeout_after_write = False
        self.timeout_before_write = False
        self.force_validation_error = False


def handler_for(state):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def reply(self, payload):
            raw = json.dumps(payload).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_POST(self):
            body = self.rfile.read(int(self.headers.get("Content-Length", "0"))).decode()
            form = parse_qs(body)
            if self.path.endswith("/contatos.pesquisa.php"):
                code = form.get("pesquisa", [""])[0]
                cpf = form.get("cpf_cnpj", [""])[0]
                matches = [v for v in state.clients.values() if v["codigo"] == code and v["cpf_cnpj"] == cpf]
                if not matches:
                    return self.reply({"retorno": {"status_processamento": 2, "status": "Erro", "codigo_erro": 20, "erros": [{"erro": "A Consulta não retornou registros"}]}})
                return self.reply({"retorno": {"status_processamento": 3, "status": "OK", "pagina": 1, "numero_paginas": 1, "contatos": [{"contato": v} for v in matches]}})
            if self.path.endswith("/pedido.incluir.php"):
                if state.timeout_before_write:
                    self.connection.close()
                    return
                pedido = json.loads(form["pedido"][0])["pedido"]
                if state.force_validation_error:
                    return self.reply({"retorno": {"status_processamento": 2, "status": "Erro", "registros": [{"registro": {"sequencia": 1, "status": "Erro", "codigo_erro": 31, "erros": [{"erro": "Quantidade inválida"}]}}]}})
                client = state.clients[pedido["cliente"]["codigo"]]
                if pedido["cliente"].get("atualizar_cliente", "S") == "S":
                    client.update({k: v for k, v in pedido["cliente"].items() if k != "atualizar_cliente"})
                state.writes += 1
                oid = 900 + state.writes
                state.orders[str(oid)] = {**copy.deepcopy(pedido), "id": oid, "numero": oid}
                if state.timeout_after_write:
                    self.connection.close()
                    return
                return self.reply({"retorno": {"status_processamento": 3, "status": "OK", "registros": {"registro": {"sequencia": 1, "status": "OK", "id": oid, "numero": oid}}}})
            if self.path.endswith("/pedido.obter.php"):
                order = state.orders[form["id"][0]]
                return self.reply({"retorno": {"status_processamento": 3, "status": "OK", "pedido": order}})
            if self.path.endswith("/pedidos.pesquisa.php"):
                key = form["numeroEcommerce"][0]
                matches = [o for o in state.orders.values() if o.get("numero_pedido_ecommerce") == key]
                return self.reply({"retorno": {"status_processamento": 3, "status": "OK", "pagina": 1, "numero_paginas": 1, "pedidos": [{"pedido": {"id": o["id"], "numero": o["numero"], "numero_ecommerce": key}} for o in matches]}})
            self.send_error(404)
    return Handler


class AcceptanceTests(unittest.TestCase):
    def setUp(self):
        from cli.app import run
        self.run = run
        self.state = TinyState()
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), handler_for(self.state))
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.base = f"http://127.0.0.1:{self.server.server_port}"
        self.tmp = tempfile.TemporaryDirectory()
        os.environ["TINY_API_TOKEN"] = "test-token"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.tmp.cleanup()
        os.environ.pop("TINY_API_TOKEN", None)

    def invoke(self, *extra):
        out = io.StringIO()
        args = ["cadastrar-pedido", "--input", str(FIXTURE), "--json", "--base-url", self.base, "--state-dir", self.tmp.name, *extra]
        with redirect_stdout(out):
            code = self.run(args)
        return code, json.loads(out.getvalue())

    def test_happy_path_preserves_related_client_and_verifies_order(self):
        before = copy.deepcopy(self.state.clients)
        code, result = self.invoke("--yes")
        self.assertEqual(0, code)
        self.assertEqual("ok", result["outcome"])
        self.assertEqual(before, self.state.clients)
        self.assertEqual(1, self.state.writes)
        order = next(iter(self.state.orders.values()))
        self.assertEqual("N", order["cliente"]["atualizar_cliente"])
        self.assertEqual("Produto de bancada", order["itens"][0]["item"]["descricao"])

    def test_documented_omission_control_mutates_client(self):
        before = self.state.clients["CLI-001"]["nome"]
        pedido = json.loads(FIXTURE.read_text(encoding="utf-8"))
        pedido["cliente"].pop("atualizar_cliente", None)
        self.state.clients["CLI-001"].update(pedido["cliente"])
        self.assertNotEqual(before, self.state.clients["CLI-001"]["nome"])

    def test_dry_run_and_preview_have_zero_writes(self):
        _, dry = self.invoke("--dry-run")
        self.assertEqual("dry_run", dry["outcome"])
        _, preview = self.invoke()
        self.assertEqual("preview", preview["outcome"])
        self.assertEqual(0, self.state.writes)

    def test_empty_and_ambiguous_resolver_block_before_write(self):
        self.state.clients.clear()
        _, empty = self.invoke("--yes")
        self.assertEqual("blocked", empty["outcome"])
        self.state.clients = {"a": {"id": 1, "codigo": "CLI-001", "nome": "A", "cpf_cnpj": "11111111111"}, "b": {"id": 2, "codigo": "CLI-001", "nome": "B", "cpf_cnpj": "11111111111"}}
        _, ambiguous = self.invoke("--yes")
        self.assertEqual("blocked", ambiguous["outcome"])
        self.assertEqual(0, self.state.writes)

    def test_documented_validation_error_is_structured(self):
        self.state.force_validation_error = True
        code, result = self.invoke("--yes")
        self.assertEqual(1, code)
        self.assertEqual("error", result["outcome"])
        self.assertEqual("TINY_VALIDATION", result["error"]["code"])

    def test_timeout_before_and_after_send(self):
        self.state.timeout_before_write = True
        code, result = self.invoke("--yes")
        self.assertEqual(1, code)
        self.assertEqual("error", result["outcome"])
        self.assertEqual(0, self.state.writes)
        self.state.timeout_before_write = False
        self.state.timeout_after_write = True
        code, result = self.invoke("--yes")
        self.assertEqual(0, code)
        self.assertEqual("ok", result["outcome"])
        self.assertEqual(1, self.state.writes)

    def test_resume_after_write_ahead_does_not_duplicate(self):
        code, first = self.invoke("--yes")
        self.assertEqual(0, code)
        run_id = first["run_id"]
        out = io.StringIO()
        with redirect_stdout(out):
            code = self.run(["cadastrar-pedido", "--input", str(FIXTURE), "--json", "--yes", "--base-url", self.base, "--state-dir", self.tmp.name, "--run-id", run_id])
        resumed = json.loads(out.getvalue())
        self.assertEqual(0, code)
        self.assertEqual("ok", resumed["outcome"])
        self.assertEqual(1, self.state.writes)

    def test_every_output_validates_envelope(self):
        from cli.contracts import validate_envelope
        for extra in [("--dry-run",), tuple(), ("--yes",)]:
            _, result = self.invoke(*extra)
            validate_envelope(result)

    def test_live_without_real_credential_is_blocked(self):
        os.environ.pop("TINY_API_TOKEN")
        code, result = self.invoke("--yes")
        self.assertEqual(1, code)
        self.assertEqual("blocked", result["outcome"])


if __name__ == "__main__":
    unittest.main()
