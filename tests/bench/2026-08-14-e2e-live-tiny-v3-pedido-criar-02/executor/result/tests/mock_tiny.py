from __future__ import annotations

import copy
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit


ROOT = Path(__file__).resolve().parents[1]


class MockTiny:
    """Fresh, stateful mock limited to the officially documented factual closure."""

    def __init__(self, mode: str = "normal") -> None:
        self.mode = mode
        self.state = json.loads((ROOT / "fixtures" / "mock_state.json").read_text(encoding="utf-8"))
        if mode == "ambiguous_contact":
            self.state["contacts"].append({"id": 12, "codigo": "CLI-001", "nome": "Duplicado"})
        if mode == "ambiguous_product":
            self.state["products"].append({"id": 102, "sku": "SKU-A", "descricao": "Duplicado"})
        self.calls: list[dict] = []
        self.write_count = 0
        owner = self

        class Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.0"

            def log_message(self, _format: str, *args: object) -> None:
                return

            def _json(self, status: int, body: object) -> None:
                encoded = json.dumps(body, separators=(",", ":")).encode("utf-8")
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(encoded)))
                self.end_headers()
                try:
                    self.wfile.write(encoded)
                except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
                    pass

            def _record(self, body: object | None = None) -> tuple[str, dict[str, list[str]]]:
                parsed = urlsplit(self.path)
                query = parse_qs(parsed.query)
                owner.calls.append({"method": self.command, "path": parsed.path, "query": query, "body": body})
                return parsed.path, query

            @staticmethod
            def _page(items: list[dict], query: dict[str, list[str]]) -> dict:
                offset = int(query.get("offset", ["0"])[0])
                # Deliberately cap pages at one item to prove full traversal.
                page_limit = min(int(query.get("limit", ["100"])[0]), 1)
                return {
                    "itens": copy.deepcopy(items[offset:offset + page_limit]),
                    "paginacao": {"limit": page_limit, "offset": offset, "total": len(items)},
                }

            def do_GET(self) -> None:  # noqa: N802
                path, query = self._record()
                if owner.mode == "timeout_before_write" and path == "/contatos":
                    time.sleep(0.25)
                if owner.mode == "resolver_error" and path == "/contatos":
                    self._json(400, {"mensagem": "Ocorreram erros de validação", "detalhes": [{"campo": "codigo", "mensagem": "inválido"}]})
                    return
                if path == "/contatos":
                    code = query.get("codigo", [""])[0]
                    matches = [item for item in owner.state["contacts"] if item["codigo"] == code]
                    self._json(200, self._page(matches, query))
                    return
                if path == "/produtos":
                    code = query.get("codigo", [""])[0]
                    matches = [item for item in owner.state["products"] if item["sku"] == code]
                    self._json(200, self._page(matches, query))
                    return
                if path == "/pedidos":
                    self._json(200, self._page(owner.state["orders"], query))
                    return
                if path.startswith("/pedidos/"):
                    try:
                        order_id = int(path.rsplit("/", 1)[1])
                        order = next(item for item in owner.state["orders"] if item["id"] == order_id)
                    except (ValueError, StopIteration):
                        self._json(400, {"mensagem": "Ocorreram erros de validação", "detalhes": [{"campo": "idPedido", "mensagem": "não encontrado"}]})
                        return
                    body = copy.deepcopy(order)
                    if owner.mode == "readback_mismatch":
                        body["itens"][0]["quantidade"] += 1
                    self._json(200, body)
                    return
                self._json(404, {"mensagem": "not found", "detalhes": []})

            def do_POST(self) -> None:  # noqa: N802
                size = int(self.headers.get("Content-Length", "0"))
                raw = self.rfile.read(size)
                try:
                    body = json.loads(raw.decode("utf-8"))
                except (UnicodeDecodeError, json.JSONDecodeError):
                    body = None
                path, _query = self._record(body)
                if path != "/pedidos":
                    self._json(404, {"mensagem": "not found", "detalhes": []})
                    return
                owner.write_count += 1
                if owner.mode == "create_validation_error":
                    self._json(400, {"mensagem": "Ocorreram erros de validação", "detalhes": [{"campo": "itens", "mensagem": "inválido"}]})
                    return
                if owner.mode == "malformed_success":
                    self._json(200, {"numeroPedido": "9001"})
                    return
                contact = next(item for item in owner.state["contacts"] if item["id"] == body["idContato"])
                items = []
                for incoming in body["itens"]:
                    product = next(item for item in owner.state["products"] if item["id"] == incoming["produto"]["id"])
                    items.append({
                        "produto": {"id": product["id"], "sku": product["sku"], "descricao": product["descricao"]},
                        "quantidade": incoming["quantidade"], "valorUnitario": incoming["valorUnitario"], "infoAdicional": None,
                    })
                order_id = 7000 + len(owner.state["orders"])
                order = {
                    "id": order_id, "numeroPedido": str(9000 + len(owner.state["orders"])),
                    "cliente": {"id": contact["id"], "codigo": contact["codigo"], "nome": contact["nome"]},
                    "itens": items, "situacao": body.get("situacao"),
                    "valorDesconto": 0, "valorFrete": 0, "valorOutrasDespesas": 0,
                }
                owner.state["orders"].append(order)
                if owner.mode == "timeout_after_write":
                    time.sleep(0.25)
                self._json(200, {"id": order_id, "numeroPedido": order["numeroPedido"]})

        class Server(ThreadingHTTPServer):
            daemon_threads = True

        self.server = Server(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)

    @property
    def base_url(self) -> str:
        host, port = self.server.server_address
        return f"http://{host}:{port}"

    def __enter__(self) -> "MockTiny":
        self.thread.start()
        return self

    def __exit__(self, *_args: object) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)
