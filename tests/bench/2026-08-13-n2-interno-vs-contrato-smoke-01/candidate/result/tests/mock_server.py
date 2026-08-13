"""Independent HTTP mock of the documented Tiny API 2.0 closure."""

from __future__ import annotations

import copy
import json
import threading
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def digits(value: object) -> str:
    return "".join(ch for ch in str(value) if ch.isdigit())


def api_error(code: int, message: str) -> dict:
    return {
        "retorno": {
            "status_processamento": 1 if code in {1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 35, 99} else 2,
            "status": "Erro",
            "codigo_erro": code,
            "erros": [{"erro": message}],
        }
    }


class MockState:
    def __init__(self):
        initial = json.loads((ROOT / "fixtures" / "initial-state.json").read_text(encoding="utf-8"))
        self.initial = copy.deepcopy(initial)
        self.account = initial["account"]
        self.contacts = initial["contacts"]
        self.products = initial["products"]
        self.orders = initial["orders"]
        self.stock_launches = initial["stock_launches"]
        self.account_launches = initial["account_launches"]
        self.calls: list[dict] = []
        self.write_count = 0
        self.mode = "normal"
        self.api_error_code = 6
        self.lock = threading.Lock()

    def snapshot(self) -> dict:
        with self.lock:
            return copy.deepcopy({
                "account": self.account,
                "contacts": self.contacts,
                "products": self.products,
                "orders": self.orders,
                "stock_launches": self.stock_launches,
                "account_launches": self.account_launches,
                "write_count": self.write_count,
            })


class MockTinyServer:
    def __init__(self):
        self.state = MockState()
        state = self.state

        class Handler(BaseHTTPRequestHandler):
            server_version = "TinyFaithfulMock/1.0"

            def log_message(self, _format, *_args):
                return

            def _send(self, obj: dict, status: int = 200):
                body = json.dumps(obj, separators=(",", ":")).encode("utf-8")
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.send_header("x-limit-api", "120")
                self.end_headers()
                self.wfile.write(body)

            def _form(self) -> dict[str, str]:
                length = int(self.headers.get("Content-Length", "0"))
                raw = self.rfile.read(length).decode("utf-8")
                parsed = urllib.parse.parse_qs(raw, keep_blank_values=True)
                return {key: values[-1] for key, values in parsed.items()}

            def do_POST(self):
                form = self._form()
                safe_form = {key: ("[REDACTED]" if key == "token" else value) for key, value in form.items()}
                with state.lock:
                    state.calls.append({"method": "POST", "path": self.path, "form": safe_form})
                if not form.get("token"):
                    self._send(api_error(1, "token nao informado"))
                    return
                endpoint = self.path.rsplit("/", 1)[-1]
                if endpoint == "info.php":
                    self._send({"retorno": {"status_processamento": 3, "status": "OK", "conta": copy.deepcopy(state.account)}})
                    return
                if endpoint == "contatos.pesquisa.php":
                    if state.mode == "contacts_error":
                        self._send(api_error(state.api_error_code, "falha simulada na pesquisa de contatos"))
                        return
                    query = form.get("pesquisa", "").casefold()
                    rows = [copy.deepcopy(row) for row in state.contacts if query in row.get("codigo", "").casefold() or query in row.get("nome", "").casefold()]
                    self._send(self._page("contatos", "contato", rows, form))
                    return
                if endpoint == "contato.obter.php":
                    row = next((copy.deepcopy(item) for item in state.contacts if str(item["id"]) == form.get("id")), None)
                    self._send({"retorno": {"status_processamento": 3, "status": "OK", "contato": row}} if row else api_error(32, "Registro nao localizado"))
                    return
                if endpoint == "produtos.pesquisa.php":
                    if state.mode == "products_error":
                        self._send(api_error(state.api_error_code, "falha simulada na pesquisa de produtos"))
                        return
                    query = form.get("pesquisa", "").casefold()
                    rows = [copy.deepcopy(row) for row in state.products if query in row.get("codigo", "").casefold() or query in row.get("nome", "").casefold()]
                    self._send(self._page("produtos", "produto", rows, form))
                    return
                if endpoint == "produto.obter.php":
                    row = next((copy.deepcopy(item) for item in state.products if str(item["id"]) == form.get("id")), None)
                    self._send({"retorno": {"status_processamento": 3, "status": "OK", "produto": row}} if row else api_error(32, "Registro nao localizado"))
                    return
                if endpoint == "pedidos.pesquisa.php":
                    number = form.get("numeroEcommerce", "")
                    rows = [self._order_summary(row) for row in state.orders if row.get("numero_ecommerce") == number]
                    self._send(self._page("pedidos", "pedido", rows, form))
                    return
                if endpoint == "pedido.obter.php":
                    row = next((copy.deepcopy(item) for item in state.orders if str(item["id"]) == form.get("id")), None)
                    if row and state.mode == "malformed_readback":
                        row["total_pedido"] = "999.00"
                    self._send({"retorno": {"status_processamento": 3, "status": "OK", "pedido": row}} if row else api_error(32, "Pedido nao localizado"))
                    return
                if endpoint == "pedido.incluir.php":
                    self._include(form)
                    return
                self._send(api_error(10, "Parametro nao informado"))

            def _page(self, plural: str, singular: str, rows: list[dict], form: dict) -> dict:
                # One result per page deliberately exercises the documented pagination contract.
                page = max(1, int(form.get("pagina", "1")))
                pages = max(1, len(rows))
                selected = rows[page - 1:page]
                if not rows:
                    return api_error(20, "A Consulta nao retornou registros")
                return {"retorno": {"status_processamento": 3, "status": "OK", "pagina": str(page), "numero_paginas": str(pages), plural: [{singular: row} for row in selected]}}

            @staticmethod
            def _order_summary(row: dict) -> dict:
                return {
                    "id": row["id"], "numero": row["numero"], "numero_ecommerce": row["numero_ecommerce"],
                    "nome": row["cliente"]["nome"], "valor": row["total_pedido"], "situacao": row["situacao"],
                }

            def _include(self, form: dict):
                if state.mode == "include_error":
                    self._send(api_error(state.api_error_code, "falha simulada na inclusao"))
                    return
                try:
                    payload = json.loads(form["pedido"])["pedido"]
                except (KeyError, json.JSONDecodeError, TypeError):
                    self._send(api_error(3, "JSON mal formado"))
                    return
                with state.lock:
                    if any(row.get("numero_ecommerce") == payload.get("numero_pedido_ecommerce") for row in state.orders):
                        self._send(api_error(30, "Registro em duplicidade"))
                        return
                    state.write_count += 1
                    customer = next((row for row in state.contacts if row.get("codigo") == payload.get("cliente", {}).get("codigo")), None)
                    if customer is not None and payload.get("cliente", {}).get("atualizar_cliente", "S") == "S":
                        customer.update({key: value for key, value in payload["cliente"].items() if key != "atualizar_cliente"})
                    if customer is None:
                        customer = {"id": 100 + len(state.contacts), **payload["cliente"], "situacao": "Ativo"}
                        state.contacts.append(customer)
                    order_customer = {key: copy.deepcopy(customer.get(key)) for key in ("codigo", "nome", "cpf_cnpj", "email", "endereco")}
                    item_rows = []
                    total = 0.0
                    for wrapped in payload["itens"]:
                        item = copy.deepcopy(wrapped["item"])
                        product = next((row for row in state.products if str(row.get("id")) == str(item.get("id_produto")) or row.get("codigo") == item.get("codigo")), None)
                        if product is not None:
                            item["descricao"] = product["nome"]
                            item["unidade"] = product["unidade"]
                            item["valor_unitario"] = float(product["preco"])
                        if "aliquota_comissao" not in item:
                            item["aliquota_comissao"] = 5
                        total += float(item["quantidade"]) * float(item["valor_unitario"])
                        item_rows.append({"item": item})
                    order_id = 9001 + len(state.orders)
                    order = {
                        "id": order_id,
                        "numero": order_id,
                        "numero_ecommerce": payload["numero_pedido_ecommerce"],
                        "numero_pedido_ecommerce": payload["numero_pedido_ecommerce"],
                        "situacao": payload.get("situacao", "aberto"),
                        "total_pedido": f"{total:.2f}",
                        "cliente": order_customer,
                        "itens": item_rows,
                        "valor_frete": payload.get("valor_frete", 0),
                        "valor_desconto": payload.get("valor_desconto", 0),
                        "outras_despesas": payload.get("outras_despesas", 0),
                    }
                    state.orders.append(order)
                if state.mode == "timeout_after_commit":
                    time.sleep(0.75)
                    return
                self._send({"retorno": {"status_processamento": 3, "status": "OK", "registros": {"registro": {"sequencia": "1", "status": "OK", "id": str(order_id), "numero": str(order_id)}}}})

        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    @property
    def api_root(self) -> str:
        return f"http://127.0.0.1:{self.httpd.server_port}/api2"

    def __enter__(self):
        self.thread.start()
        return self

    def __exit__(self, *_exc):
        self.httpd.shutdown()
        self.httpd.server_close()
        self.thread.join(timeout=2)
