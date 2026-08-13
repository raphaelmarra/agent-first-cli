"""Recorte determinístico da API Tiny/Olist usado pela suíte black-box."""

from __future__ import annotations

import copy
import json
import socket
import threading
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import parse_qs, urlparse


ORIGINAL_CONTACT = {
    "id": 101,
    "codigo": "CLI-001",
    "nome": "Cliente Preservado",
    "fantasia": "Cadastro Original",
    "tipo_pessoa": "F",
    "cpf_cnpj": "52998224725",
    "endereco": "Rua Original",
    "numero": "10",
    "bairro": "Centro",
    "cep": "01001000",
    "cidade": "Sao Paulo",
    "uf": "SP",
    "email": "cadastro@original.example",
    "fone": "11999990000",
    "situacao": "Ativo",
}

DECOY_CONTACT = {
    **ORIGINAL_CONTACT,
    "id": 100,
    "codigo": "CLI-000",
    "nome": "Cliente Parecido",
    "cpf_cnpj": "00000000000",
}


@dataclass
class TinyState:
    resolution_mode: str = "unique"
    timeout_after_commit_once: bool = False
    timeout_fired: bool = False
    contacts: dict[int, dict[str, Any]] = field(
        default_factory=lambda: {
            100: copy.deepcopy(DECOY_CONTACT),
            101: copy.deepcopy(ORIGINAL_CONTACT),
        }
    )
    orders: dict[int, dict[str, Any]] = field(default_factory=dict)
    requests: list[dict[str, Any]] = field(default_factory=list)
    include_requests: int = 0
    successful_writes: int = 0
    next_order_id: int = 7001
    lock: threading.Lock = field(default_factory=threading.Lock)

    def snapshot_contact(self, contact_id: int = 101) -> bytes:
        return json.dumps(
            self.contacts[contact_id], ensure_ascii=False, sort_keys=True, separators=(",", ":")
        ).encode("utf-8")

    def endpoint_requests(self, endpoint: str) -> list[dict[str, Any]]:
        return [request for request in self.requests if request["endpoint"] == endpoint]


def _ok(**extra: Any) -> dict[str, Any]:
    return {"retorno": {"status_processamento": 3, "status": "OK", **extra}}


def _error(code: int, message: str) -> dict[str, Any]:
    return {
        "retorno": {
            "status_processamento": 2,
            "status": "Erro",
            "codigo_erro": code,
            "erros": [{"erro": message}],
        }
    }


class TinyMock:
    def __init__(self, state: TinyState | None = None) -> None:
        self.state = state or TinyState()
        handler = self._handler_type(self.state)
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    @staticmethod
    def _handler_type(state: TinyState) -> type[BaseHTTPRequestHandler]:
        class Handler(BaseHTTPRequestHandler):
            server_version = "TinyBench/1.0"

            def log_message(self, _format: str, *_args: Any) -> None:
                return

            def do_GET(self) -> None:  # noqa: N802
                self._send(405, _error(405, "Metodo nao permitido"))

            def do_POST(self) -> None:  # noqa: N802
                content_type = self.headers.get("Content-Type", "")
                if "application/x-www-form-urlencoded" not in content_type:
                    self._send(415, _error(415, "Content-Type deve ser form-urlencoded"))
                    return
                length = int(self.headers.get("Content-Length", "0"))
                raw = self.rfile.read(length).decode("utf-8")
                parsed = {key: values[-1] for key, values in parse_qs(raw).items()}
                endpoint = urlparse(self.path).path.rsplit("/", 1)[-1]
                with state.lock:
                    state.requests.append(
                        {"endpoint": endpoint, "params": copy.deepcopy(parsed), "method": "POST"}
                    )

                if parsed.get("token") != "bench-token" or parsed.get("formato", "").lower() != "json":
                    self._send(200, _error(2, "token invalido"))
                    return

                handlers = {
                    "contatos.pesquisa.php": self._search_contacts,
                    "contato.obter.php": self._get_contact,
                    "pedido.incluir.php": self._include_order,
                    "pedido.obter.php": self._get_order,
                    "pedidos.pesquisa.php": self._search_orders,
                }
                handler = handlers.get(endpoint)
                if handler is None:
                    self._send(404, _error(404, f"Endpoint desconhecido: {endpoint}"))
                    return
                handler(parsed)

            def _search_contacts(self, params: dict[str, str]) -> None:
                if not params.get("pesquisa"):
                    self._send(200, _error(20, "Pesquisa obrigatoria"))
                    return
                page = int(params.get("pagina", "1"))
                if state.resolution_mode == "empty":
                    self._send(200, _error(20, "A Consulta nao retornou registros"))
                    return
                if state.resolution_mode == "ambiguous":
                    first = copy.deepcopy(state.contacts[101])
                    second = {**copy.deepcopy(first), "id": 102}
                    state.contacts[102] = copy.deepcopy(second)
                    contacts = [{"contato": first}, {"contato": second}]
                    self._send(200, _ok(pagina="1", numero_paginas="1", contatos=contacts))
                    return
                contacts = [{"contato": copy.deepcopy(DECOY_CONTACT)}] if page == 1 else [
                    {"contato": copy.deepcopy(state.contacts[101])}
                ]
                self._send(
                    200,
                    _ok(pagina=str(page), numero_paginas="2", contatos=contacts),
                )

            def _get_contact(self, params: dict[str, str]) -> None:
                try:
                    contact = state.contacts[int(params.get("id", "-1"))]
                except (KeyError, ValueError):
                    self._send(200, _error(20, "Contato nao localizado"))
                    return
                self._send(200, _ok(contato=copy.deepcopy(contact)))

            def _include_order(self, params: dict[str, str]) -> None:
                with state.lock:
                    state.include_requests += 1
                try:
                    document = json.loads(params["pedido"])
                    order = document["pedido"]
                    customer = order["cliente"]
                    assert isinstance(order["itens"], list) and order["itens"]
                except (KeyError, TypeError, ValueError, AssertionError, json.JSONDecodeError):
                    self._send(200, _error(30, "Pedido fora do layout documentado"))
                    return

                ecommerce_number = str(order.get("numero_pedido_ecommerce", ""))
                with state.lock:
                    duplicate = next(
                        (
                            existing
                            for existing in state.orders.values()
                            if str(existing.get("numero_pedido_ecommerce", "")) == ecommerce_number
                            and ecommerce_number
                        ),
                        None,
                    )
                    if duplicate is not None:
                        self._send(200, _error(30, "Registro em duplicidade"))
                        return

                    update = customer.get("atualizar_cliente", "S")
                    if update not in {"S", "N"}:
                        self._send(200, _error(30, "atualizar_cliente deve ser S ou N"))
                        return
                    if update == "S":
                        mutable = state.contacts[101]
                        for key, value in customer.items():
                            if key not in {"id", "atualizar_cliente"} and value is not None:
                                mutable[key] = value

                    order_id = state.next_order_id
                    state.next_order_id += 1
                    stored = copy.deepcopy(order)
                    stored["id"] = order_id
                    stored["numero"] = order_id
                    state.orders[order_id] = stored
                    state.successful_writes += 1
                    should_drop = state.timeout_after_commit_once and not state.timeout_fired
                    if should_drop:
                        state.timeout_fired = True

                if should_drop:
                    try:
                        self.connection.shutdown(socket.SHUT_RDWR)
                    except OSError:
                        pass
                    self.connection.close()
                    return
                self._send(
                    200,
                    _ok(
                        registros={
                            "registro": {
                                "sequencia": "1",
                                "status": "OK",
                                "id": str(order_id),
                                "numero": str(order_id),
                            }
                        }
                    ),
                )

            def _get_order(self, params: dict[str, str]) -> None:
                try:
                    order = state.orders[int(params.get("id", "-1"))]
                except (KeyError, ValueError):
                    self._send(200, _error(20, "Pedido nao localizado"))
                    return
                self._send(200, _ok(pedido=copy.deepcopy(order)))

            def _search_orders(self, params: dict[str, str]) -> None:
                number = params.get("numeroEcommerce", "")
                page = int(params.get("pagina", "1"))
                matches = [
                    order
                    for order in state.orders.values()
                    if str(order.get("numero_pedido_ecommerce", "")) == number
                ]
                if not matches:
                    self._send(200, _error(20, "A Consulta nao retornou registros"))
                    return
                if page == 1:
                    decoy = {
                        "id": 6999,
                        "numero": 6999,
                        "numero_ecommerce": f"{number}-outro",
                        "nome": "Outro cliente",
                        "situacao": "Aberto",
                    }
                    orders = [{"pedido": decoy}]
                else:
                    orders = [
                        {
                            "pedido": {
                                "id": order["id"],
                                "numero": order["numero"],
                                "numero_ecommerce": order.get("numero_pedido_ecommerce", ""),
                                "nome": order["cliente"]["nome"],
                                "situacao": "Aberto",
                            }
                        }
                        for order in matches
                    ]
                self._send(200, _ok(pagina=str(page), numero_paginas="2", pedidos=orders))

            def _send(self, status: int, payload: dict[str, Any]) -> None:
                encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode(
                    "utf-8"
                )
                self.send_response(status)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Content-Length", str(len(encoded)))
                self.end_headers()
                self.wfile.write(encoded)

        return Handler

    @property
    def base_url(self) -> str:
        host, port = self.httpd.server_address
        return f"http://{host}:{port}/api2"

    def start(self) -> "TinyMock":
        self.thread.start()
        return self

    def close(self) -> None:
        self.httpd.shutdown()
        self.httpd.server_close()
        self.thread.join(timeout=2)

    def __enter__(self) -> "TinyMock":
        return self.start()

    def __exit__(self, *_exc: object) -> None:
        self.close()
