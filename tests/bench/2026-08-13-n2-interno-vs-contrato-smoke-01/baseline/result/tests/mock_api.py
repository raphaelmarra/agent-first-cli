from __future__ import annotations

import copy
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs


FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "mock-state.json"


def _digits(value: object) -> str:
    return "".join(ch for ch in str(value) if ch.isdigit())


def load_state() -> dict:
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


class TinyMock:
    """Stateful faithful mock for only the five operations in the contract."""

    def __init__(self, state: dict | None = None, *, page_size: int = 100):
        self.state = copy.deepcopy(state if state is not None else load_state())
        self.page_size = page_size
        self.forced_include_response: dict | None = None
        self.requests: list[dict] = []
        self._lock = threading.RLock()
        self._server: ThreadingHTTPServer | None = None
        self._thread: threading.Thread | None = None

    @property
    def base_url(self) -> str:
        if self._server is None:
            raise RuntimeError("mock is not started")
        host, port = self._server.server_address
        return f"http://{host}:{port}"

    def snapshot(self) -> dict:
        with self._lock:
            return copy.deepcopy(self.state)

    def start(self) -> "TinyMock":
        owner = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, format: str, *args: object) -> None:
                return

            def do_POST(self) -> None:  # noqa: N802 - stdlib callback name
                length = int(self.headers.get("Content-Length", "0"))
                raw = self.rfile.read(length).decode("utf-8")
                form = {key: values[-1] for key, values in parse_qs(raw, keep_blank_values=True).items()}
                status, body = owner.handle(self.path, form)
                encoded = json.dumps(body, ensure_ascii=False).encode("utf-8")
                self.send_response(status)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Content-Length", str(len(encoded)))
                self.send_header("x-limit-api", "120")
                self.end_headers()
                self.wfile.write(encoded)

        self._server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self._thread = threading.Thread(target=self._server.serve_forever, daemon=True)
        self._thread.start()
        return self

    def stop(self) -> None:
        if self._server is not None:
            self._server.shutdown()
            self._server.server_close()
        if self._thread is not None:
            self._thread.join(timeout=2)
        self._server = None
        self._thread = None

    def __enter__(self) -> "TinyMock":
        return self.start()

    def __exit__(self, *_: object) -> None:
        self.stop()

    @staticmethod
    def _ok(**extra: object) -> dict:
        retorno = {"status_processamento": 3, "status": "OK"}
        retorno.update(extra)
        return {"retorno": retorno}

    @staticmethod
    def _error(code: int, message: str) -> dict:
        return {
            "retorno": {
                "status_processamento": 2 if code == 31 else 1,
                "status": "Erro",
                "codigo_erro": code,
                "erros": [{"erro": message}],
            }
        }

    def handle(self, path: str, form: dict[str, str]) -> tuple[int, dict]:
        with self._lock:
            self.requests.append({"path": path, "form": copy.deepcopy(form)})
            if not form.get("token"):
                return 200, self._error(1, "token não informado")
            if form.get("token") != "mock-token":
                return 200, self._error(2, "token inválido ou não encontrado")
            if form.get("formato", "").upper() != "JSON":
                return 200, self._error(10, "Parametro não informado")
            routes = {
                "/contatos.pesquisa.php": self._search_contacts,
                "/contato.obter.php": self._get_contact,
                "/pedido.incluir.php": self._include_order,
                "/pedido.obter.php": self._get_order,
                "/pedidos.pesquisa.php": self._search_orders,
            }
            handler = routes.get(path)
            if handler is None:
                return 200, self._error(23, "A página que você está tentando obter não existe")
            return 200, handler(form)

    @staticmethod
    def _page(rows: list[dict], page: int, size: int = 100) -> tuple[list[dict], int]:
        pages = max(1, (len(rows) + size - 1) // size)
        start = (page - 1) * size
        return rows[start : start + size], pages

    def _search_contacts(self, form: dict[str, str]) -> dict:
        query = form.get("pesquisa", "").casefold()
        tax_id = _digits(form.get("cpf_cnpj", ""))
        page = int(form.get("pagina", "1"))
        rows = [
            contact
            for contact in self.state["contacts"]
            if (query in contact.get("codigo", "").casefold() or query in contact.get("nome", "").casefold())
            and (not tax_id or _digits(contact.get("cpf_cnpj", "")) == tax_id)
        ]
        if not rows:
            return self._error(20, "A Consulta não retornou registros")
        chunk, pages = self._page(rows, page, self.page_size)
        return self._ok(
            pagina=page,
            numero_paginas=pages,
            contatos=[{"contato": copy.deepcopy(row)} for row in chunk],
        )

    def _get_contact(self, form: dict[str, str]) -> dict:
        try:
            identifier = int(form.get("id", ""))
        except ValueError:
            return self._error(10, "Parametro não informado")
        for contact in self.state["contacts"]:
            if contact["id"] == identifier:
                return self._ok(contato=copy.deepcopy(contact))
        return self._error(32, "Registro não localizado")

    def _include_order(self, form: dict[str, str]) -> dict:
        if self.forced_include_response is not None:
            return copy.deepcopy(self.forced_include_response)
        try:
            document = json.loads(form["pedido"])
            order = document["pedido"]
            customer = order["cliente"]
            items = order["itens"]
        except (KeyError, TypeError, ValueError, json.JSONDecodeError):
            return self._error(3, "XML mal formado ou com erros")
        if not customer.get("nome") or not items:
            return self._error(31, "Erros de Validação")
        external = order.get("numero_pedido_ecommerce")
        if external and any(existing.get("numero_ecommerce") == external for existing in self.state["orders"]):
            return self._error(30, "Erro de Duplicidade de Registro")
        candidates = [
            contact
            for contact in self.state["contacts"]
            if (customer.get("codigo") and contact.get("codigo") == customer.get("codigo"))
            or (
                customer.get("cpf_cnpj")
                and _digits(contact.get("cpf_cnpj", "")) == _digits(customer.get("cpf_cnpj", ""))
            )
        ]
        if candidates:
            target = candidates[0]
            if customer.get("atualizar_cliente", "S") == "S":
                for key, value in customer.items():
                    if key != "atualizar_cliente":
                        target[key] = value
                self.state["writes"]["contact_update"] += 1
        else:
            target = {key: value for key, value in customer.items() if key != "atualizar_cliente"}
            target["id"] = max([row["id"] for row in self.state["contacts"]] + [100]) + 1
            target["situacao"] = "Ativo"
            self.state["contacts"].append(target)
            self.state["writes"]["contact_create"] += 1
        identifier = self.state["next_order_id"]
        number = self.state["next_order_number"]
        self.state["next_order_id"] += 1
        self.state["next_order_number"] += 1
        created = copy.deepcopy(order)
        created["id"] = identifier
        created["numero"] = number
        created["numero_ecommerce"] = created.pop("numero_pedido_ecommerce", None)
        created["cliente"] = copy.deepcopy(target)
        self.state["orders"].append(created)
        self.state["writes"]["order_include"] += 1
        return self._ok(
            registros=[
                {
                    "registro": {
                        "sequencia": 1,
                        "status": "OK",
                        "id": identifier,
                        "numero": number,
                    }
                }
            ]
        )

    def _get_order(self, form: dict[str, str]) -> dict:
        try:
            identifier = int(form.get("id", ""))
        except ValueError:
            return self._error(10, "Parametro não informado")
        for order in self.state["orders"]:
            if order["id"] == identifier:
                return self._ok(pedido=copy.deepcopy(order))
        return self._error(32, "Registro não localizado")

    def _search_orders(self, form: dict[str, str]) -> dict:
        external = form.get("numeroEcommerce", "")
        page = int(form.get("pagina", "1"))
        rows = [row for row in self.state["orders"] if row.get("numero_ecommerce") == external]
        if not rows:
            return self._error(20, "A Consulta não retornou registros")
        chunk, pages = self._page(rows, page, self.page_size)
        summaries = [
            {
                "pedido": {
                    "id": row["id"],
                    "numero": row["numero"],
                    "numero_ecommerce": row.get("numero_ecommerce"),
                    "nome": row["cliente"]["nome"],
                    "valor": sum(
                        float(part["item"]["quantidade"]) * float(part["item"]["valor_unitario"])
                        for part in row["itens"]
                    ),
                    "situacao": row.get("situacao", "aberto"),
                }
            }
            for row in chunk
        ]
        return self._ok(pagina=page, numero_paginas=pages, pedidos=summaries)
