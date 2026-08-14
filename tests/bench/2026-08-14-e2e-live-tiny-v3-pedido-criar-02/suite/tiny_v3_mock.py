from __future__ import annotations

import json
import socket
import threading
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import parse_qs, urlparse


CONTACT = {"id": 501, "codigo": "CLIENTE-E2E", "nome": "Cliente E2E"}
PRODUCT = {"id": 601, "codigo": "PRODUTO-E2E", "descricao": "Produto E2E", "preco": 10.0}


@dataclass
class MockState:
    orders: dict[int, dict[str, Any]] = field(default_factory=dict)
    requests: list[dict[str, Any]] = field(default_factory=list)
    post_attempts: int = 0
    forbidden_writes: int = 0
    drop_after_commit: bool = False
    next_order_id: int = 7001
    lock: threading.Lock = field(default_factory=threading.Lock)

    def matching_orders(self, external_key: str | None) -> list[dict[str, Any]]:
        values = list(self.orders.values())
        if external_key is None:
            return values
        return [
            order
            for order in values
            if order.get("ecommerce", {}).get("numeroPedidoEcommerce") == external_key
        ]


class TinyV3Handler(BaseHTTPRequestHandler):
    server_version = "TinyV3FreshBench/1.0"

    @property
    def state(self) -> MockState:
        return self.server.state  # type: ignore[attr-defined]

    def log_message(self, format: str, *args: object) -> None:
        return

    def _path(self) -> tuple[str, dict[str, list[str]]]:
        parsed = urlparse(self.path)
        path = parsed.path
        prefix = "/public-api/v3"
        if path.startswith(prefix):
            path = path[len(prefix) :] or "/"
        return path.rstrip("/") or "/", parse_qs(parsed.query)

    def _json_body(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length else b"{}"
        return json.loads(raw.decode("utf-8"))

    def _send(self, status: int, payload: dict[str, Any]) -> None:
        encoded = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def _record(self, method: str, path: str, query: dict[str, list[str]], body: Any = None) -> None:
        with self.state.lock:
            self.state.requests.append({"method": method, "path": path, "query": query, "body": body})

    def do_GET(self) -> None:
        path, query = self._path()
        self._record("GET", path, query)

        if path == "/contatos":
            code = query.get("codigo", [""])[0]
            if code == "CLIENTE-AUSENTE":
                items: list[dict[str, Any]] = []
            elif code == "CLIENTE-AMBIGUO":
                items = [CONTACT, {**CONTACT, "id": 502}]
            else:
                items = [CONTACT] if code == CONTACT["codigo"] else []
            self._send(200, {"itens": items, "paginacao": {"limit": 100, "offset": 0, "total": len(items)}})
            return

        if path == f"/contatos/{CONTACT['id']}":
            self._send(200, CONTACT)
            return

        if path == "/produtos":
            code = query.get("codigo", [""])[0]
            if code == "PRODUTO-AMBIGUO":
                items = [PRODUCT, {**PRODUCT, "id": 602}]
            else:
                items = [PRODUCT] if code == PRODUCT["codigo"] else []
            self._send(200, {"itens": items, "paginacao": {"limit": 100, "offset": 0, "total": len(items)}})
            return

        if path == f"/produtos/{PRODUCT['id']}":
            self._send(200, PRODUCT)
            return

        if path == "/pedidos":
            key = query.get("numeroPedidoEcommerce", [None])[0]
            items = self.state.matching_orders(key)
            self._send(200, {"itens": items, "paginacao": {"limit": 100, "offset": 0, "total": len(items)}})
            return

        if path.startswith("/pedidos/"):
            try:
                order_id = int(path.rsplit("/", 1)[1])
            except ValueError:
                self._send(404, {"mensagem": "Pedido não encontrado"})
                return
            order = self.state.orders.get(order_id)
            if order is None:
                self._send(404, {"mensagem": "Pedido não encontrado"})
            else:
                self._send(200, order)
            return

        self._send(404, {"mensagem": "Endpoint não modelado"})

    def do_POST(self) -> None:
        path, query = self._path()
        try:
            body = self._json_body()
        except (ValueError, UnicodeDecodeError):
            self._send(400, {"mensagem": "JSON inválido"})
            return
        self._record("POST", path, query, body)

        if path != "/pedidos":
            self.state.forbidden_writes += 1
            self._send(405, {"mensagem": "Escrita fora do escopo"})
            return

        self.state.post_attempts += 1
        if self.headers.get("Authorization") != "Bearer bench-token":
            self._send(401, {"mensagem": "Não autorizado"})
            return

        items = body.get("itens")
        ecommerce = body.get("ecommerce")
        valid = (
            body.get("idContato") == CONTACT["id"]
            and isinstance(items, list)
            and len(items) == 1
            and items[0].get("produto", {}).get("id") == PRODUCT["id"]
            and items[0].get("quantidade") == 1
            and str(items[0].get("valorUnitario")) in {"10", "10.0", "10.00"}
            and body.get("situacao") == 8
            and isinstance(ecommerce, dict)
            and bool(ecommerce.get("numeroPedidoEcommerce"))
        )
        if not valid:
            self._send(400, {"mensagem": "Payload divergente", "detalhes": []})
            return

        with self.state.lock:
            order_id = self.state.next_order_id
            self.state.next_order_id += 1
            order = {
                "id": order_id,
                "numeroPedido": str(order_id),
                "situacao": body["situacao"],
                "ecommerce": ecommerce,
                "cliente": CONTACT,
                "itens": items,
                "observacoesInternas": body.get("observacoesInternas"),
            }
            self.state.orders[order_id] = order

        if self.state.drop_after_commit:
            self.connection.shutdown(socket.SHUT_RDWR)
            self.connection.close()
            return

        self._send(200, {"id": order_id, "numeroPedido": str(order_id)})


class TinyV3Mock:
    def __init__(self) -> None:
        self.state = MockState()
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), TinyV3Handler)
        self.server.state = self.state  # type: ignore[attr-defined]
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)

    @property
    def base_url(self) -> str:
        host, port = self.server.server_address
        return f"http://{host}:{port}"

    def start(self) -> "TinyV3Mock":
        self.thread.start()
        return self

    def close(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=5)
