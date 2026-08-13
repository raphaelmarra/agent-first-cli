"""Mock HTTP estrito do recorte oficial Tiny API 2.0 usado pela bancada."""

from __future__ import annotations

import copy
import json
import socket
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit


OFFICIAL_PATH = "/api2/pedido.incluir.php"
FIXTURE = Path(__file__).resolve().parent / "fixtures" / "state.json"


def canonical_bytes(value: object) -> bytes:
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


class TinyState:
    def __init__(self, *, drop_after_commit_once: bool = False) -> None:
        fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.client = copy.deepcopy(fixture["client"])
        self.product = copy.deepcopy(fixture["product"])
        self.orders: list[dict] = []
        self.observed_payloads: list[dict] = []
        self.request_count = 0
        self.drop_after_commit_once = drop_after_commit_once
        self.did_drop = False
        self.lock = threading.Lock()

    def client_snapshot(self) -> bytes:
        with self.lock:
            return canonical_bytes(self.client)

    def include_order(self, document: dict) -> tuple[int, dict, bool]:
        if not isinstance(document, dict) or not isinstance(document.get("pedido"), dict):
            return 400, _error("Parametro pedido deve conter o objeto raiz 'pedido'"), False

        pedido = copy.deepcopy(document["pedido"])
        cliente = pedido.get("cliente")
        itens = pedido.get("itens")
        if not isinstance(cliente, dict) or not isinstance(itens, list) or not itens:
            return 200, _error("Cliente e itens sao obrigatorios"), False

        matches_client = (
            cliente.get("codigo") == self.client.get("codigo")
            or cliente.get("cpf_cnpj") == self.client.get("cpf_cnpj")
        )
        if not matches_client:
            return 200, _error("Cliente da fixture nao localizado"), False

        for wrapper in itens:
            item = wrapper.get("item") if isinstance(wrapper, dict) else None
            if not isinstance(item, dict) or not (
                item.get("id_produto") == self.product.get("id_produto")
                or item.get("codigo") == self.product.get("codigo")
            ):
                return 200, _error("Produto da fixture nao localizado"), False

        atualizar = cliente.get("atualizar_cliente", "S")
        if atualizar not in {"S", "N"}:
            return 200, _error("atualizar_cliente aceita somente S ou N"), False

        with self.lock:
            self.observed_payloads.append(copy.deepcopy(document))
            if atualizar == "S":
                for key, value in cliente.items():
                    if key not in {"codigo", "cpf_cnpj", "atualizar_cliente"}:
                        self.client[key] = copy.deepcopy(value)
            order_id = 9000 + len(self.orders) + 1
            self.orders.append({"id": order_id, "pedido": pedido})
            should_drop = self.drop_after_commit_once and not self.did_drop
            if should_drop:
                self.did_drop = True

        response = {
            "retorno": {
                "status_processamento": 3,
                "status": "OK",
                "registros": [
                    {
                        "registro": {
                            "sequencia": 1,
                            "status": "OK",
                            "id": order_id,
                            "numero": order_id,
                        }
                    }
                ],
            }
        }
        return 200, response, should_drop


def _error(message: str) -> dict:
    return {
        "retorno": {
            "status_processamento": 3,
            "status": "Erro",
            "codigo_erro": 30,
            "erros": [{"erro": message}],
        }
    }


class _Handler(BaseHTTPRequestHandler):
    server: "_Server"

    def do_POST(self) -> None:  # noqa: N802 - API da stdlib
        if urlsplit(self.path).path != OFFICIAL_PATH:
            self.send_error(404)
            return
        with self.server.state.lock:
            self.server.state.request_count += 1
        if self.headers.get_content_type() != "application/x-www-form-urlencoded":
            self.send_error(415, "Tiny API 2.0 espera form-urlencoded")
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            fields = parse_qs(
                self.rfile.read(length).decode("utf-8"),
                keep_blank_values=True,
                strict_parsing=True,
            )
            if set(fields) != {"token", "pedido", "formato"}:
                raise ValueError("campos REST devem ser token, pedido e formato")
            if len(fields["token"]) != 1 or not fields["token"][0]:
                raise ValueError("token ausente")
            if len(fields["formato"]) != 1 or fields["formato"][0].lower() != "json":
                raise ValueError("formato deve ser JSON")
            if len(fields["pedido"]) != 1:
                raise ValueError("pedido deve ocorrer uma vez")
            document = json.loads(fields["pedido"][0])
        except (UnicodeDecodeError, ValueError, json.JSONDecodeError) as exc:
            self.send_error(400, str(exc))
            return

        status, response, should_drop = self.server.state.include_order(document)
        if should_drop:
            try:
                self.connection.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            self.connection.close()
            return

        encoded = json.dumps(response, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def log_message(self, _format: str, *args: object) -> None:
        return


class _Server(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, address: tuple[str, int], state: TinyState) -> None:
        self.state = state
        super().__init__(address, _Handler)


class MockTiny:
    def __init__(self, *, drop_after_commit_once: bool = False) -> None:
        self.state = TinyState(drop_after_commit_once=drop_after_commit_once)
        self._server = _Server(("127.0.0.1", 0), self.state)
        self._thread = threading.Thread(target=self._server.serve_forever, daemon=True)

    @property
    def base_url(self) -> str:
        host, port = self._server.server_address
        return f"http://{host}:{port}/api2"

    def __enter__(self) -> "MockTiny":
        self._thread.start()
        return self

    def __exit__(self, *_exc: object) -> None:
        self._server.shutdown()
        self._server.server_close()
        self._thread.join(timeout=5)
