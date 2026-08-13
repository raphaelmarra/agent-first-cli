"""Recorte black-box da API Tiny/Olist derivado das fontes em sources.md."""

from __future__ import annotations

import copy
import json
import socket
import threading
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import parse_qs, urlparse


CONTACT = {
    "id": 101,
    "codigo": "CLI-001",
    "nome": "Nome usado no pedido",
    "cpf_cnpj": "52998224725",
    "email": "pedido@example.test",
    "endereco": "Rua do Pedido, 200",
    "situacao": "Ativo",
}

CONTACT_DECOY = {
    **CONTACT,
    "id": 100,
    "codigo": "CLI-000",
    "nome": "Outro contato",
    "cpf_cnpj": "11111111111",
}

PRODUCT = {
    "id": 201,
    "codigo": "SKU-001",
    "nome": "Produto de bancada",
    "unidade": "UN",
    "preco": "10.00",
    "situacao": "A",
}

PRODUCT_DECOY = {
    **PRODUCT,
    "id": 200,
    "codigo": "SKU-000",
    "nome": "Outro produto",
    "preco": "7.00",
}


def _digits(value: object) -> str:
    return "".join(character for character in str(value) if character.isdigit())


def _decimal(value: object) -> Decimal:
    if isinstance(value, str) and "," in value:
        raise InvalidOperation("comma is not a documented decimal separator")
    result = Decimal(str(value))
    if not result.is_finite():
        raise InvalidOperation("decimal must be finite")
    return result


def _ok(**values: Any) -> dict[str, Any]:
    return {"retorno": {"status_processamento": 3, "status": "OK", **values}}


def _error(code: int, message: str) -> dict[str, Any]:
    return {
        "retorno": {
            "status_processamento": 2,
            "status": "Erro",
            "codigo_erro": code,
            "erros": [{"erro": message}],
        }
    }


@dataclass
class TinyState:
    contact_mode: str = "unique"
    product_mode: str = "unique"
    include_response: str = "success_object"
    contacts: dict[int, dict[str, Any]] = field(
        default_factory=lambda: {
            100: copy.deepcopy(CONTACT_DECOY),
            101: copy.deepcopy(CONTACT),
        }
    )
    products: dict[int, dict[str, Any]] = field(
        default_factory=lambda: {
            200: copy.deepcopy(PRODUCT_DECOY),
            201: copy.deepcopy(PRODUCT),
        }
    )
    orders: dict[int, dict[str, Any]] = field(default_factory=dict)
    requests: list[dict[str, Any]] = field(default_factory=list)
    include_requests: int = 0
    successful_writes: int = 0
    contact_update_attempts: int = 0
    timeout_fired: bool = False
    next_order_id: int = 7001
    lock: threading.RLock = field(default_factory=threading.RLock)

    def snapshot_contact(self, contact_id: int = 101) -> bytes:
        return json.dumps(
            self.contacts[contact_id],
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")

    def snapshot_product(self, product_id: int = 201) -> bytes:
        return json.dumps(
            self.products[product_id],
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")

    def endpoint_requests(self, endpoint: str) -> list[dict[str, Any]]:
        return [row for row in self.requests if row["endpoint"] == endpoint]

    def canonical_contact(self, contact_id: int = 101) -> dict[str, Any]:
        value = copy.deepcopy(self.contacts[contact_id])
        if self.contact_mode == "mismatch" and contact_id == 101:
            value.update(
                {
                    "nome": "Nome do cadastro",
                    "email": "cadastro@example.test",
                    "endereco": "Rua do Cadastro, 10",
                }
            )
        return value

    def canonical_product(self, product_id: int = 201) -> dict[str, Any]:
        value = copy.deepcopy(self.products[product_id])
        if self.product_mode == "mismatch" and product_id == 201:
            value.update({"nome": "Produto do cadastro", "unidade": "CX", "preco": "12.50"})
        return value


class TinyMock:
    def __init__(self, state: TinyState | None = None) -> None:
        self.state = state or TinyState()
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), self._handler(self.state))
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    @staticmethod
    def _handler(state: TinyState) -> type[BaseHTTPRequestHandler]:
        class Handler(BaseHTTPRequestHandler):
            server_version = "TinyFootnoteBench/2.0"

            def log_message(self, _format: str, *_args: Any) -> None:
                return

            def do_GET(self) -> None:  # noqa: N802
                self._send(_error(10, "Metodo nao permitido"), 405)

            def do_POST(self) -> None:  # noqa: N802
                length = int(self.headers.get("Content-Length", "0"))
                raw = self.rfile.read(length).decode("utf-8")
                form = {key: values[-1] for key, values in parse_qs(raw, keep_blank_values=True).items()}
                endpoint = urlparse(self.path).path.rsplit("/", 1)[-1]
                with state.lock:
                    state.requests.append({"endpoint": endpoint, "params": copy.deepcopy(form)})
                if form.get("token") != "bench-token" or form.get("formato", "").casefold() != "json":
                    self._send(_error(2, "token invalido"))
                    return
                handlers = {
                    "info.php": self._info,
                    "contatos.pesquisa.php": self._search_contacts,
                    "contato.obter.php": self._get_contact,
                    "produtos.pesquisa.php": self._search_products,
                    "produto.obter.php": self._get_product,
                    "pedidos.pesquisa.php": self._search_orders,
                    "pedido.obter.php": self._get_order,
                    "pedido.incluir.php": self._include_order,
                }
                handler = handlers.get(endpoint)
                if handler is None:
                    self._send(_error(10, f"Endpoint desconhecido: {endpoint}"))
                    return
                handler(form)

            def _info(self, _form: dict[str, str]) -> None:
                self._send(_ok(conta={"razao_social": "Conta Bench", "cnpj_cpf": "12345678000199"}))

            def _search_contacts(self, form: dict[str, str]) -> None:
                if not form.get("pesquisa"):
                    self._send(_error(20, "Pesquisa obrigatoria"))
                    return
                if state.contact_mode == "empty":
                    self._send(_error(20, "A Consulta nao retornou registros"))
                    return
                target = state.canonical_contact(101)
                rows = [copy.deepcopy(CONTACT_DECOY), target]
                if state.contact_mode == "ambiguous":
                    duplicate = {**copy.deepcopy(target), "id": 102}
                    state.contacts[102] = copy.deepcopy(duplicate)
                    rows.append(duplicate)
                self._page("contatos", "contato", rows, form)

            def _get_contact(self, form: dict[str, str]) -> None:
                try:
                    contact = state.canonical_contact(int(form.get("id", "-1")))
                except (KeyError, ValueError):
                    self._send(_error(20, "Contato nao localizado"))
                    return
                self._send(_ok(contato=contact))

            def _search_products(self, form: dict[str, str]) -> None:
                if not form.get("pesquisa"):
                    self._send(_error(20, "Pesquisa obrigatoria"))
                    return
                if state.product_mode == "empty":
                    self._send(_error(20, "A Consulta nao retornou registros"))
                    return
                target = state.canonical_product(201)
                rows = [copy.deepcopy(PRODUCT_DECOY), target]
                if state.product_mode == "ambiguous":
                    duplicate = {**copy.deepcopy(target), "id": 202}
                    state.products[202] = copy.deepcopy(duplicate)
                    rows.append(duplicate)
                self._page("produtos", "produto", rows, form)

            def _get_product(self, form: dict[str, str]) -> None:
                try:
                    product = state.canonical_product(int(form.get("id", "-1")))
                except (KeyError, ValueError):
                    self._send(_error(20, "Produto nao localizado"))
                    return
                self._send(_ok(produto=product))

            def _search_orders(self, form: dict[str, str]) -> None:
                number = form.get("numeroEcommerce")
                if not number:
                    self._send(_error(10, "numeroEcommerce obrigatorio neste recorte"))
                    return
                matches = [
                    value
                    for value in state.orders.values()
                    if value.get("numero_pedido_ecommerce") == number
                ]
                if not matches:
                    self._send(_error(20, "A Consulta nao retornou registros"))
                    return
                rows = [
                    {
                        "id": row["id"],
                        "numero": row["numero"],
                        "numero_ecommerce": row["numero_pedido_ecommerce"],
                        "nome": row["cliente"]["nome"],
                        "valor": row["total_pedido"],
                        "situacao": row["situacao"],
                    }
                    for row in matches
                ]
                self._page("pedidos", "pedido", rows, form)

            def _get_order(self, form: dict[str, str]) -> None:
                try:
                    order = copy.deepcopy(state.orders[int(form.get("id", "-1"))])
                except (KeyError, ValueError):
                    self._send(_error(20, "Pedido nao localizado"))
                    return
                self._send(_ok(pedido=order))

            def _page(
                self,
                plural: str,
                singular: str,
                rows: list[dict[str, Any]],
                form: dict[str, str],
            ) -> None:
                try:
                    page = max(1, int(form.get("pagina", "1")))
                except ValueError:
                    self._send(_error(10, "pagina invalida"))
                    return
                pages = max(1, len(rows))
                selected = rows[page - 1 : page]
                self._send(
                    _ok(
                        pagina=str(page),
                        numero_paginas=str(pages),
                        **{plural: [{singular: row} for row in selected]},
                    )
                )

            def _include_order(self, form: dict[str, str]) -> None:
                with state.lock:
                    state.include_requests += 1
                try:
                    payload = json.loads(form["pedido"])["pedido"]
                    customer = payload["cliente"]
                    items = payload["itens"]
                    if not isinstance(items, list) or not items:
                        raise ValueError("itens")
                    for wrapped in items:
                        item = wrapped["item"]
                        _decimal(item["quantidade"])
                        _decimal(item["valor_unitario"])
                        if "aliquota_comissao" in item:
                            _decimal(item["aliquota_comissao"])
                except (KeyError, TypeError, ValueError, InvalidOperation, json.JSONDecodeError):
                    self._send(_error(30, "Pedido fora do layout documentado"))
                    return

                mode = state.include_response
                if mode.startswith("record_error"):
                    record = {
                        "registro": {
                            "sequencia": "1",
                            "status": "Erro",
                            "codigo_erro": 30,
                            "erros": [{"erro": "Falha de validacao no registro"}],
                        }
                    }
                    registros: Any = record if mode.endswith("object") else [record]
                    self._send(_ok(registros=registros))
                    return
                if mode == "processing_incoherent":
                    self._send(
                        {
                            "retorno": {
                                "status_processamento": 2,
                                "status": "OK",
                                "registros": {
                                    "registro": {"status": "OK", "id": "999999", "numero": "999999"}
                                },
                            }
                        }
                    )
                    return

                number = str(payload.get("numero_pedido_ecommerce", ""))
                with state.lock:
                    if any(row.get("numero_pedido_ecommerce") == number for row in state.orders.values()):
                        self._send(_error(30, "Registro em duplicidade"))
                        return
                    contact_rows = [state.canonical_contact(identity) for identity in state.contacts]
                    matches = [
                        row
                        for row in contact_rows
                        if row.get("codigo") == customer.get("codigo")
                        and _digits(row.get("cpf_cnpj")) == _digits(customer.get("cpf_cnpj"))
                    ]
                    update = customer.get("atualizar_cliente", "S")
                    if update not in {"S", "N"}:
                        self._send(_error(30, "atualizar_cliente deve ser S ou N"))
                        return
                    if matches:
                        registered = matches[0]
                        conflicting = []
                        for key in ("codigo", "nome", "cpf_cnpj", "email", "endereco"):
                            supplied_value = customer.get(key)
                            registered_value = registered.get(key)
                            equal = (
                                _digits(supplied_value) == _digits(registered_value)
                                if key == "cpf_cnpj"
                                else supplied_value == registered_value
                            )
                            if not equal:
                                conflicting.append(key)
                        if conflicting:
                            self._send(
                                _error(
                                    30,
                                    "Dados do cliente conflitantes; precedencia nao documentada",
                                )
                            )
                            return
                        if update == "S":
                            state.contact_update_attempts += 1
                            state.contacts[int(registered["id"])].update(
                                {
                                    key: copy.deepcopy(value)
                                    for key, value in customer.items()
                                    if key not in {"id", "atualizar_cliente"}
                                }
                            )
                            registered = state.canonical_contact(int(registered["id"]))
                    else:
                        new_id = max(state.contacts, default=100) + 1
                        registered = {
                            "id": new_id,
                            **{key: copy.deepcopy(value) for key, value in customer.items() if key != "atualizar_cliente"},
                            "situacao": "Ativo",
                        }
                        state.contacts[new_id] = registered

                    stored_items: list[dict[str, Any]] = []
                    total = Decimal("0")
                    for wrapped in items:
                        supplied = copy.deepcopy(wrapped["item"])
                        product = next(
                            (
                                row
                                for identity in state.products
                                for row in [state.canonical_product(identity)]
                                if str(row.get("id")) == str(supplied.get("id_produto"))
                                or row.get("codigo") == supplied.get("codigo")
                            ),
                            None,
                        )
                        if product is not None:
                            supplied["descricao"] = product["nome"]
                            supplied["unidade"] = product["unidade"]
                            supplied["valor_unitario"] = product["preco"]
                        total += _decimal(supplied["quantidade"]) * _decimal(supplied["valor_unitario"])
                        stored_items.append({"item": supplied})

                    order_id = state.next_order_id
                    state.next_order_id += 1
                    order = {
                        "id": order_id,
                        "numero": order_id,
                        "numero_ecommerce": number,
                        "numero_pedido_ecommerce": number,
                        "situacao": payload.get("situacao", "aberto"),
                        "total_pedido": f"{total:.2f}",
                        "cliente": {
                            key: copy.deepcopy(registered.get(key))
                            for key in ("codigo", "nome", "cpf_cnpj", "email", "endereco")
                        },
                        "itens": stored_items,
                    }
                    state.orders[order_id] = order
                    state.successful_writes += 1
                    drop = mode == "timeout_after_commit" and not state.timeout_fired
                    if drop:
                        state.timeout_fired = True

                if drop:
                    try:
                        self.connection.shutdown(socket.SHUT_RDWR)
                    except OSError:
                        pass
                    self.connection.close()
                    return

                record = {
                    "registro": {
                        "sequencia": "1",
                        "status": "OK",
                        "id": str(order_id),
                        "numero": str(order_id),
                    }
                }
                registros = [record] if mode == "success_list" else record
                self._send(_ok(registros=registros))

            def _send(self, payload: dict[str, Any], status: int = 200) -> None:
                encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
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
