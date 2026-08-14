from __future__ import annotations

import argparse
import json
import os
import sys
import uuid
from pathlib import Path
from typing import Any
from urllib.parse import urlencode, urlsplit

from .confirmation import confirm
from .envelope import make_envelope
from .journal import Journal
from .transport import Response, Transport, TransportFailure


COMMAND = "pedido criar"
CONTACTS_PATH = "/contatos"  # TRACE fact_id=F-CONTACT-001 objective_clause=OBJ-002 method_rule=resolve_identity
PRODUCTS_PATH = "/produtos"  # TRACE fact_id=F-PRODUCT-001 objective_clause=OBJ-003 method_rule=resolve_identity
ORDERS_PATH = "/pedidos"  # TRACE fact_id=F-CREATE-001 objective_clause=OBJ-001 method_rule=write_once
CONTACT_CODE_PARAM = "codigo"  # TRACE fact_id=F-CONTACT-001 objective_clause=OBJ-002 method_rule=exact_filter
PRODUCT_CODE_PARAM = "codigo"  # TRACE fact_id=F-PRODUCT-001 objective_clause=OBJ-003 method_rule=filtered_identity
PAGE_LIMIT = 100  # TRACE fact_id=F-CONTACT-002 objective_clause=OBJ-002 method_rule=complete_pagination
OPEN_SITUATION = 0  # TRACE fact_id=F-CREATE-003 objective_clause=OBJ-001 method_rule=explicit_local_mock_value
TOKEN_ENV = "TINY_API_TOKEN"  # TRACE fact_id=F-AUTH-001 objective_clause=OBJ-009 method_rule=bearer_auth
LIVE_GAPS = (
    ("GAP-EXTKEY", "Documented external-key/idempotency mapping is required."),
    ("GAP-CREATE-OMISSION", "Documented create defaults and side effects are required."),
    ("GAP-PRODUCT-IDENTITY", "Documented product codigo-to-sku identity semantics are required."),
)  # TRACE fact_id=F-CREATE-001 objective_clause=OBJ-010 method_rule=fail_closed_live


class DomainStop(Exception):
    def __init__(self, outcome: str, code: str, message: str, *, data: dict[str, Any] | None = None, evidence: list[dict[str, Any]] | None = None, writes: int = 0, state: str | None = None, next_action: str | None = None) -> None:
        super().__init__(message)
        self.outcome = outcome
        self.code = code
        self.message = message
        self.data = data
        self.evidence = evidence or []
        self.writes = writes
        self.state = state or ("blocked" if outcome == "blocked" else "error")
        self.next_action = next_action


def validate_input(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != {"chaveExterna", "cliente", "itens"}:
        raise ValueError("root must contain exactly chaveExterna, cliente and itens")
    if not _nonempty(value["chaveExterna"]):
        raise ValueError("chaveExterna must be a non-empty string")
    customer = value["cliente"]
    if not isinstance(customer, dict) or set(customer) != {"codigo"} or not _nonempty(customer["codigo"]):
        raise ValueError("cliente must contain exactly a non-empty codigo")
    items = value["itens"]
    if not isinstance(items, list) or not items:
        raise ValueError("itens must be a non-empty array")
    for index, item in enumerate(items):
        if not isinstance(item, dict) or set(item) != {"codigoProduto", "quantidade", "valorUnitario"}:
            raise ValueError(f"itens[{index}] has invalid fields")
        if not _nonempty(item["codigoProduto"]):
            raise ValueError(f"itens[{index}].codigoProduto must be non-empty")
        if not _positive_number(item["quantidade"]):
            raise ValueError(f"itens[{index}].quantidade must be positive")
        if not _positive_number(item["valorUnitario"]):
            raise ValueError(f"itens[{index}].valorUnitario must be positive")
    return value


def build_payload(contact_id: int, items: list[tuple[int, int | float, int | float]]) -> dict[str, Any]:
    # The value is documented, but live safety still remains blocked by omission gaps.
    return {
        "situacao": OPEN_SITUATION, "idContato": contact_id,
        "itens": [{"produto": {"id": product_id}, "quantidade": quantity, "valorUnitario": unit_value} for product_id, quantity, unit_value in items],
    }  # TRACE fact_id=F-CREATE-001 objective_clause=OBJ-008 method_rule=compile_documented_payload


def execute(args: argparse.Namespace) -> tuple[int, dict[str, Any]]:
    if args.resume:
        return _resume(args)
    run_id = uuid.uuid4().hex
    try:
        raw = _read_input(args.input)
        intention = validate_input(raw)
    except (OSError, json.JSONDecodeError, UnicodeDecodeError, ValueError) as error:
        return 1, _stop_envelope(run_id, DomainStop("error", "INVALID_INPUT", str(error)))

    if not _is_loopback(args.base_url):
        stop = DomainStop(
            "blocked", "LIVE_GAPS", "Live write is blocked by material documentation gaps.",
            evidence=[{"gap_id": gap_id, "reason": reason} for gap_id, reason in LIVE_GAPS],
            next_action="Close every listed gap with official documentation or explicitly authorized live validation.",
        )
        return 2, _stop_envelope(run_id, stop)

    token = os.environ.get(TOKEN_ENV)
    if not token:
        return 2, _stop_envelope(run_id, DomainStop("blocked", "AUTH_REQUIRED", f"Set {TOKEN_ENV}.", next_action=f"Provide {TOKEN_ENV} without logging it."))

    journal = Journal(Path(args.state_dir), run_id)
    journal.append("started", {"base_url": args.base_url, "chaveExterna": intention["chaveExterna"]})
    transport = Transport(_timeout())
    headers = {"Authorization": f"Bearer {token}"}
    try:
        contact = _resolve_contact(transport, args.base_url, headers, intention["cliente"]["codigo"])
        resolved_items = []
        resolved_evidence = []
        for item in intention["itens"]:
            product = _resolve_product(transport, args.base_url, headers, item["codigoProduto"])
            resolved_items.append((product["id"], item["quantidade"], item["valorUnitario"]))
            resolved_evidence.append({"codigoProduto": item["codigoProduto"], "id": product["id"], "sku": product["sku"]})
        payload = build_payload(contact["id"], resolved_items)
    except DomainStop as stop:
        envelope = _stop_envelope(run_id, stop)
        journal.append("terminal", {"envelope": envelope})
        return _exit_for(stop.outcome), envelope

    preview = {
        "chaveExterna": intention["chaveExterna"],
        "contact": {"codigo": intention["cliente"]["codigo"], "id": contact["id"]},
        "products": resolved_evidence, "payload": payload,
    }
    journal.append("resolved", preview)
    if args.dry_run:
        envelope = make_envelope(run_id=run_id, command=COMMAND, outcome="dry_run", state="not_written", code="DRY_RUN", message="Resolution completed; no write was sent.", writes=0, data=preview)
        journal.append("terminal", {"envelope": envelope})
        return 0, envelope

    if not args.yes:
        if args.input == "-":
            envelope = _stop_envelope(run_id, DomainStop("blocked", "CONFIRMATION_UNAVAILABLE", "stdin input consumed the confirmation channel.", next_action="Repeat with --yes after reviewing a --dry-run preview."))
            journal.append("terminal", {"envelope": envelope})
            return 2, envelope
        if not confirm(preview):
            envelope = make_envelope(run_id=run_id, command=COMMAND, outcome="aborted", state="not_written", code="ABORTED", message="Cancelled before write.", writes=0, data=preview)
            journal.append("terminal", {"envelope": envelope})
            return 0, envelope
    journal.append("confirmed", {"bypass": bool(args.yes)})
    prepared = {"base_url": args.base_url, "intention": intention, "contact": contact, "resolved_items": resolved_items, "payload": payload, "preview": preview}
    journal.append("prepared", prepared)
    if os.environ.get("TINY_E2E_TEST_CRASH_AFTER_PREPARED") == "1":
        os._exit(91)
    return _send_and_confirm(run_id, journal, transport, headers, prepared)


def _resume(args: argparse.Namespace) -> tuple[int, dict[str, Any]]:
    run_id = args.resume
    try:
        journal = Journal(Path(args.state_dir), run_id)
        records = journal.load()
    except (OSError, ValueError, json.JSONDecodeError) as error:
        return 1, _stop_envelope(run_id, DomainStop("error", "JOURNAL_INVALID", str(error)))
    if not records:
        return 1, _stop_envelope(run_id, DomainStop("error", "RUN_NOT_FOUND", "No journal exists for this run_id."))
    if records[-1]["event"] == "terminal":
        prior = records[-1]["data"].get("envelope")
        if isinstance(prior, dict) and prior.get("outcome") == "uncertain":
            return 2, _reconciliation_block(run_id, journal)
        if isinstance(prior, dict):
            return _exit_for(prior["outcome"]), prior
        return 1, _stop_envelope(run_id, DomainStop("error", "JOURNAL_INVALID", "Terminal record has no envelope."))
    events = [record["event"] for record in records]
    if "send_started" in events and "write_result" not in events:
        return 2, _reconciliation_block(run_id, journal)
    prepared_records = [record for record in records if record["event"] == "prepared"]
    if not prepared_records:
        return 2, _stop_envelope(run_id, DomainStop("blocked", "RESUME_NOT_PREPARED", "The run did not reach a durable prepared state.", next_action="Start a new run after reviewing the input."))
    prepared = prepared_records[-1]["data"]
    if prepared.get("base_url") != args.base_url:
        return 2, _stop_envelope(run_id, DomainStop("blocked", "RESUME_BASE_MISMATCH", "The supplied base URL differs from the durable intention.", next_action="Resume with the original base URL."))
    token = os.environ.get(TOKEN_ENV)
    if not token:
        return 2, _stop_envelope(run_id, DomainStop("blocked", "AUTH_REQUIRED", f"Set {TOKEN_ENV}.", next_action=f"Provide {TOKEN_ENV} without logging it."))
    headers = {"Authorization": f"Bearer {token}"}
    return _send_and_confirm(run_id, journal, Transport(_timeout()), headers, prepared)


def _send_and_confirm(run_id: str, journal: Journal, transport: Transport, headers: dict[str, str], prepared: dict[str, Any]) -> tuple[int, dict[str, Any]]:
    write_headers = dict(headers)
    write_headers["Content-Type"] = "application/json"
    journal.append("send_started", {"method": "POST", "base_url": prepared["base_url"]})
    try:
        response = transport.request("POST", _url(prepared["base_url"], ORDERS_PATH), write_headers, prepared["payload"])
    except TransportFailure:
        envelope = make_envelope(
            run_id=run_id, command=COMMAND, outcome="uncertain", state="commit_unknown", code="COMMIT_UNKNOWN",
            message="Transport failed after send_started; the write may have committed.", writes=1,
            data={"chaveExterna": prepared["intention"]["chaveExterna"], "intention": prepared["payload"]},
            evidence=[{"journal_event": "send_started"}], retryable=False,
            next_action="Resume this run_id; never submit the order again automatically.",
        )  # TRACE fact_id=F-CREATE-002 objective_clause=OBJ-005 method_rule=commit_unknown_no_retry
        journal.append("terminal", {"envelope": envelope})
        return 3, envelope
    try:
        created = _interpret_create(response)
    except DomainStop as stop:
        stop.writes = 1
        envelope = _stop_envelope(run_id, stop)
        journal.append("terminal", {"envelope": envelope})
        return 1, envelope
    journal.append("write_result", created)
    try:
        readback_response = transport.request("GET", _url(prepared["base_url"], f"{ORDERS_PATH}/{created['id']}"), headers)
        readback = _interpret_readback(readback_response)
        _validate_postcondition(prepared, created, readback)
    except TransportFailure:
        stop = DomainStop("error", "POSTCONDITION_UNVERIFIED", "Create succeeded definitively, but final read failed.", writes=1, next_action="Read the returned order id manually; do not create again.")
        envelope = _stop_envelope(run_id, stop)
        journal.append("terminal", {"envelope": envelope})
        return 1, envelope
    except DomainStop as stop:
        stop.writes = 1
        envelope = _stop_envelope(run_id, stop)
        journal.append("terminal", {"envelope": envelope})
        return 1, envelope
    data = {"chaveExterna": prepared["intention"]["chaveExterna"], "pedido": _order_summary(readback)}
    envelope = make_envelope(run_id=run_id, command=COMMAND, outcome="ok", state="confirmed", code="ORDER_CREATED", message="Order created once and confirmed by read-back.", writes=1, data=data, evidence=[{"operation": "GET order", "id": created["id"]}])
    journal.append("confirmed_final", data)
    journal.append("terminal", {"envelope": envelope})
    return 0, envelope


def _resolve_contact(transport: Transport, base_url: str, headers: dict[str, str], code: str) -> dict[str, Any]:
    items = _list_all(transport, base_url, headers, CONTACTS_PATH, {CONTACT_CODE_PARAM: code})
    exact = [item for item in items if item.get("codigo") == code and isinstance(item.get("id"), int)]
    if not exact:
        raise DomainStop("blocked", "CONTACT_NOT_FOUND", f"No contact found for code {code!r}.", next_action="Create or correct the contact, then retry.")
    if len(exact) != 1:
        raise DomainStop("blocked", "CONTACT_AMBIGUOUS", f"Multiple contacts found for code {code!r}.", data={"candidate_ids": [item["id"] for item in exact]}, next_action="Resolve duplicate contact codes before retrying.")
    return exact[0]


def _resolve_product(transport: Transport, base_url: str, headers: dict[str, str], code: str) -> dict[str, Any]:
    items = _list_all(transport, base_url, headers, PRODUCTS_PATH, {PRODUCT_CODE_PARAM: code})
    exact = [item for item in items if item.get("sku") == code and isinstance(item.get("id"), int)]
    if not exact:
        raise DomainStop("blocked", "PRODUCT_NOT_FOUND", f"No product found for code {code!r}.", next_action="Create or correct the product, then retry.")
    if len(exact) != 1:
        raise DomainStop("blocked", "PRODUCT_AMBIGUOUS", f"Multiple products found for code {code!r}.", data={"candidate_ids": [item["id"] for item in exact]}, next_action="Resolve duplicate product identities before retrying.")
    return exact[0]


def _list_all(transport: Transport, base_url: str, headers: dict[str, str], path: str, filters: dict[str, str]) -> list[dict[str, Any]]:
    offset = 0
    collected: list[dict[str, Any]] = []
    while True:
        query = dict(filters)
        query.update({"limit": str(PAGE_LIMIT), "offset": str(offset)})
        try:
            response = transport.request("GET", f"{_url(base_url, path)}?{urlencode(query)}", headers)
        except TransportFailure as error:
            raise DomainStop("error", "TRANSPORT_ERROR", f"Read failed before write: {error}.") from error
        body = _interpret_list(response)
        page = body["itens"]
        pagination = body["paginacao"]
        total = pagination["total"]
        collected.extend(page)
        if len(collected) >= total:
            return collected
        if not page:
            raise DomainStop("error", "INCOHERENT_PAGINATION", "Pagination declared remaining records but returned an empty page.")
        offset += len(page)


def _interpret_list(response: Response) -> dict[str, Any]:
    if response.status == 400 and _validation_error(response.body):
        raise DomainStop("error", "API_VALIDATION_ERROR", response.body["mensagem"], data={"details": response.body["detalhes"]})
    if response.status != 200:
        raise DomainStop("error", "API_ERROR", f"Definitive API response HTTP {response.status}.")
    body = response.body
    if not isinstance(body, dict) or not isinstance(body.get("itens"), list) or not isinstance(body.get("paginacao"), dict):
        raise DomainStop("error", "INCOHERENT_LIST_RESPONSE", "List response does not match the documented envelope.")
    pagination = body["paginacao"]
    if not all(isinstance(pagination.get(key), int) and pagination[key] >= 0 for key in ("limit", "offset", "total")):
        raise DomainStop("error", "INCOHERENT_LIST_RESPONSE", "Pagination fields are invalid.")
    return body


def _interpret_create(response: Response) -> dict[str, Any]:
    if response.status == 400 and _validation_error(response.body):
        raise DomainStop("error", "API_VALIDATION_ERROR", response.body["mensagem"], data={"details": response.body["detalhes"]})
    if response.status != 200:
        raise DomainStop("error", "API_ERROR", f"Definitive API response HTTP {response.status}.")
    body = response.body
    if not isinstance(body, dict) or not isinstance(body.get("id"), int) or isinstance(body.get("id"), bool) or not isinstance(body.get("numeroPedido"), str):
        raise DomainStop("error", "INCOHERENT_CREATE_RESPONSE", "HTTP 200 lacked the documented success signals.")
    return {"id": body["id"], "numeroPedido": body["numeroPedido"]}  # TRACE fact_id=F-CREATE-002 objective_clause=OBJ-006 method_rule=closed_success_signal


def _interpret_readback(response: Response) -> dict[str, Any]:
    if response.status == 400 and _validation_error(response.body):
        raise DomainStop("error", "API_VALIDATION_ERROR", response.body["mensagem"], data={"details": response.body["detalhes"]})
    if response.status != 200 or not isinstance(response.body, dict):
        raise DomainStop("error", "INCOHERENT_READBACK", f"Final read returned HTTP {response.status} or an invalid body.")
    return response.body


def _validate_postcondition(prepared: dict[str, Any], created: dict[str, Any], readback: dict[str, Any]) -> None:
    intention = prepared["intention"]
    if readback.get("id") != created["id"] or readback.get("numeroPedido") != created["numeroPedido"]:
        raise DomainStop("error", "POSTCONDITION_FAILED", "Read-back identity differs from create response.")
    customer = readback.get("cliente")
    if not isinstance(customer, dict) or customer.get("id") != prepared["contact"]["id"] or customer.get("codigo") != intention["cliente"]["codigo"]:
        raise DomainStop("error", "POSTCONDITION_FAILED", "Read-back customer differs from the resolved contact.")
    observed = readback.get("itens")
    if not isinstance(observed, list):
        raise DomainStop("error", "POSTCONDITION_FAILED", "Read-back items are absent.")
    expected_tuples = sorted((product_id, quantity, unit) for product_id, quantity, unit in prepared["resolved_items"])
    try:
        observed_tuples = sorted((item["produto"]["id"], item["quantidade"], item["valorUnitario"]) for item in observed)
    except (KeyError, TypeError):
        raise DomainStop("error", "POSTCONDITION_FAILED", "Read-back items are malformed.")
    if observed_tuples != expected_tuples or readback.get("situacao") != OPEN_SITUATION:
        raise DomainStop("error", "POSTCONDITION_FAILED", "Read-back values differ from the durable intention.")
    # TRACE fact_id=F-READ-002 objective_clause=OBJ-006 method_rule=readback_postcondition


def _reconciliation_block(run_id: str, journal: Journal) -> dict[str, Any]:
    envelope = make_envelope(
        run_id=run_id, command=COMMAND, outcome="blocked", state="blocked", code="RECONCILIATION_UNDOCUMENTED",
        message="A send may have occurred and no documented unique reconciliation key exists.", writes=1,
        evidence=[{"gap_id": "GAP-EXTKEY", "journal_event": "send_started"}], retryable=False,
        next_action="Inspect the ERP manually using the journal intention; never resend this run automatically.",
    )
    journal.append("resume_blocked", {"envelope": envelope})
    return envelope


def _validation_error(body: Any) -> bool:
    return isinstance(body, dict) and isinstance(body.get("mensagem"), str) and isinstance(body.get("detalhes"), list) and all(isinstance(item, dict) and isinstance(item.get("campo"), str) and isinstance(item.get("mensagem"), str) for item in body["detalhes"])
    # TRACE fact_id=F-ERROR-001 objective_clause=OBJ-001 method_rule=definitive_error_precedence


def _order_summary(readback: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": readback["id"], "numeroPedido": readback["numeroPedido"],
        "cliente": {"id": readback["cliente"]["id"], "codigo": readback["cliente"]["codigo"]},
        "itens": [
            {
                "produto": {"id": item["produto"]["id"], "sku": item["produto"]["sku"]},
                "quantidade": item["quantidade"], "valorUnitario": item["valorUnitario"],
            }
            for item in readback["itens"]
        ],
        "situacao": readback["situacao"],
    }


def _stop_envelope(run_id: str, stop: DomainStop) -> dict[str, Any]:
    return make_envelope(run_id=run_id, command=COMMAND, outcome=stop.outcome, state=stop.state, code=stop.code, message=stop.message, writes=stop.writes, data=stop.data, evidence=stop.evidence, retryable=False, next_action=stop.next_action)


def _read_input(source: str) -> Any:
    if source == "-":
        return json.load(sys.stdin)
    return json.loads(Path(source).read_text(encoding="utf-8"))


def _is_loopback(base_url: str) -> bool:
    parsed = urlsplit(base_url)
    return parsed.scheme == "http" and parsed.hostname in {"127.0.0.1", "localhost", "::1"}


def _url(base_url: str, path: str) -> str:
    return f"{base_url.rstrip('/')}{path}"


def _timeout() -> float:
    try:
        timeout = float(os.environ.get("TINY_HTTP_TIMEOUT", "15"))
    except ValueError:
        return 15.0
    return min(max(timeout, 0.01), 60.0)


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _positive_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0


def _exit_for(outcome: str) -> int:
    if outcome in {"ok", "dry_run", "aborted", "preview"}:
        return 0
    if outcome == "uncertain":
        return 3
    if outcome == "blocked":
        return 2
    return 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m cli")
    parser.add_argument("resource")
    parser.add_argument("action")
    parser.add_argument("--input")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--yes", action="store_true")
    parser.add_argument("--resume")
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--state-dir", required=True)
    return parser


def validate_args(args: argparse.Namespace) -> None:
    if (args.resource, args.action) != ("pedido", "criar"):
        raise ValueError("only 'pedido criar' is supported")
    if not args.json:
        raise ValueError("--json is required")
    if args.resume:
        if args.input or args.dry_run or args.yes:
            raise ValueError("--resume cannot be combined with --input, --dry-run or --yes")
    elif not args.input:
        raise ValueError("--input is required unless --resume is used")
    if args.dry_run and args.yes:
        raise ValueError("--dry-run and --yes are mutually exclusive")
