"""Tiny/Olist-specific compilation of the documented sales-order behavior."""

from __future__ import annotations

import hashlib
import json
import math
import os
import sys
import urllib.parse
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

from . import __version__
from .confirmation import confirm, present
from .envelope import base, blocked, error
from .journal import LockHeld, RunJournal
from .transport import TransportFailure, request


COMMAND = "cadastrar-pedido"
MODEL_SHA256 = "da521390d1fb2020fcb30299ebe693ba72662dab1647424b582f86c00d1a3730"

# TRACE|behavior=Use POST form endpoint pedido.incluir.php|fact_id=F-INCLUDE-TRANSPORT|objective_clause=OBJ-001|method_rule=domain-literals-confined|evidence_url=https://tiny.com.br/api-docs/api2-pedidos-incluir|locator=Exemplos da chamada em REST|tests=tests.test_cli.CliE2ETests.test_happy_path
INCLUDE_PATH = "pedido.incluir.php"
# TRACE|behavior=Search every order page by numeroEcommerce|fact_id=F-SEARCH-ORDER|objective_clause=OBJ-001|method_rule=reconcile-unknown-commit|evidence_url=https://tiny.com.br/api-docs/api2-pedidos-pesquisar|locator=Parametros numeroEcommerce e pagina; retorno numero_paginas|tests=tests.test_cli.CliE2ETests.test_timeout_after_commit_is_uncertain_then_resume_reconciles_without_duplicate
ORDER_SEARCH_PATH = "pedidos.pesquisa.php"
# TRACE|behavior=Read back order by returned id|fact_id=F-GET-ORDER|objective_clause=OBJ-001|method_rule=validate-postcondition|evidence_url=https://tiny.com.br/api-docs/api2-pedidos-obter|locator=Parametro id e retorno pedido|tests=tests.test_cli.CliE2ETests.test_postcondition_mismatch_is_error_and_never_retries
ORDER_GET_PATH = "pedido.obter.php"
# TRACE|behavior=Resolve contact across all pages|fact_id=F-SEARCH-CONTACT|objective_clause=OBJ-004|method_rule=resolve-unambiguous-identity|evidence_url=https://tiny.com.br/api-docs/api2-contatos-pesquisar|locator=Parametros pesquisa cpf_cnpj pagina; retorno numero_paginas|tests=tests.test_cli.CliE2ETests.test_customer_ambiguous_blocks_before_write
CONTACT_SEARCH_PATH = "contatos.pesquisa.php"
# TRACE|behavior=Snapshot resolved contact|fact_id=F-GET-CONTACT|objective_clause=OBJ-004|method_rule=prove-no-prohibited-effect|evidence_url=https://tiny.com.br/api-docs/api2-contatos-obter|locator=Parametro id e retorno contato|tests=tests.test_cli.CliE2ETests.test_happy_path
CONTACT_GET_PATH = "contato.obter.php"
# TRACE|behavior=Resolve product across all pages|fact_id=F-SEARCH-PRODUCT|objective_clause=OBJ-004|method_rule=resolve-unambiguous-identity|evidence_url=https://tiny.com.br/api-docs/api2-produtos-pesquisar|locator=Parametros pesquisa pagina; retorno numero_paginas|tests=tests.test_cli.CliE2ETests.test_product_empty_and_ambiguous_block_before_write
PRODUCT_SEARCH_PATH = "produtos.pesquisa.php"
# TRACE|behavior=Snapshot resolved product|fact_id=F-GET-PRODUCT|objective_clause=OBJ-004|method_rule=prove-no-prohibited-effect|evidence_url=https://tiny.com.br/api-docs/api2-produtos-obter|locator=Parametro id e retorno produto|tests=tests.test_cli.CliE2ETests.test_happy_path
PRODUCT_GET_PATH = "produto.obter.php"
# TRACE|behavior=Bind intent to non-secret account identity|fact_id=F-ACCOUNT-INFO|objective_clause=OBJ-005|method_rule=fingerprint-account|evidence_url=https://tiny.com.br/api-docs/api2-info|locator=Retorno conta cnpj_cpf|tests=tests.test_cli.CliE2ETests.test_resume_fingerprint_mismatch_blocks_before_io
INFO_PATH = "info.php"


class CommandFailure(Exception):
    def __init__(self, envelope: dict, exit_code: int):
        super().__init__(envelope.get("outcome", "failure"))
        self.envelope = envelope
        self.exit_code = exit_code


class ApiFailure(Exception):
    def __init__(self, code: int, message: str, endpoint: str):
        super().__init__(message)
        self.code = code
        self.message = message
        self.endpoint = endpoint


def _canon(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def _sha(value: Any) -> str:
    return hashlib.sha256(_canon(value)).hexdigest()


def _model_digest() -> str:
    return MODEL_SHA256


def _digits(value: object) -> str:
    return "".join(ch for ch in str(value) if ch.isdigit())


def _scalar_record(value):
    if isinstance(value, list):
        return value
    if value is None:
        return []
    return [value]


def _messages(retorno: dict) -> list[str]:
    values = []
    for item in _scalar_record(retorno.get("erros")):
        if isinstance(item, dict):
            values.append(str(item.get("erro", item)))
        else:
            values.append(str(item))
    return values


# TRACE|behavior=Classify every documented Tiny error code|fact_id=F-ERROR-TAXONOMY|objective_clause=OBJ-001|method_rule=structured-corrections|evidence_url=https://tiny.com.br/api-docs/api2-tabelas-processamento|locator=Codigos de Erros 1-99|tests=tests.test_cli.CliE2ETests.test_documented_error_classification
def classify_api_error(code: int, message: str) -> dict:
    retryable = code in {6, 11, 35, 99}
    suggestions = {
        1: "Configure TINY_API_TOKEN.", 2: "Gere ou corrija o token da conta.",
        3: "Corrija a serializacao do pedido.", 4: "Revise o payload conforme o layout oficial.",
        5: "Habilite o acesso da conta a API.", 6: "Aguarde o limite por minuto e retome sem repetir uma escrita incerta.",
        7: "Libere espaco na conta.", 8: "Regularize o bloqueio da empresa.",
        9: "Elimine sequencias duplicadas.", 10: "Informe o parametro obrigatorio.",
        11: "Reduza concorrencia e retome sem repetir uma escrita incerta.",
        20: "Revise o filtro; a consulta ficou vazia.", 21: "Refine o filtro de pesquisa.",
        22: "Reduza o lote para o limite documentado.", 23: "Use uma pagina dentro de numero_paginas.",
        30: "Reconcile o registro duplicado antes de qualquer nova escrita.",
        31: "Corrija os campos indicados pela validacao.", 32: "Corrija a identidade do recurso.",
        33: "Desambigue a identidade antes de continuar.", 34: "Regularize a autorizacao da nota fiscal.",
        35: "Tente uma leitura segura mais tarde; nao repita escrita incerta.",
        99: "Aguarde o fim da manutencao e retome pelo mesmo run-id.",
    }
    return {
        "channel": "api", "code": f"TINY_{code}", "kind": "documented_api_error",
        "retryable": retryable, "field": None, "expected": "retorno.status=OK",
        "received": {"codigo_erro": code, "message": message},
        "suggestion": suggestions.get(code, "Preserve o journal e investigue o erro nao catalogado."),
    }


def _read_input(source: str) -> dict:
    raw = sys.stdin.read() if source == "-" else Path(source).read_text(encoding="utf-8")
    value = json.loads(raw)
    if not isinstance(value, dict):
        raise ValueError("the input root must be an object")
    return value


def _input_error(run_id: str, field: str, expected, received, suggestion: str) -> CommandFailure:
    return CommandFailure(error(run_id, COMMAND, "input", "INVALID_INPUT", "validation", False, field, expected, received, suggestion), 2)


def _validate_input(value: dict, run_id: str) -> None:
    # TRACE|behavior=Validate documented required fields and sizes before I/O|fact_id=F-INCLUDE-REQUIRED|objective_clause=OBJ-004|method_rule=validate-before-io|evidence_url=https://tiny.com.br/api-docs/api2-pedidos-incluir|locator=Layout do parametro pedido|tests=tests.test_cli.CliE2ETests.test_input_validation_and_missing_token_happen_before_io
    allowed = {"numero_pedido_ecommerce", "cliente", "itens"}
    if set(value) != allowed:
        raise _input_error(run_id, "$", sorted(allowed), sorted(value), "Forneca somente o objeto de negocio documentado no briefing.")
    number = value.get("numero_pedido_ecommerce")
    if not isinstance(number, str) or not (1 <= len(number) <= 50):
        raise _input_error(run_id, "numero_pedido_ecommerce", "string 1..50", number, "Informe um identificador estavel do sistema de origem.")
    customer = value.get("cliente")
    if not isinstance(customer, dict):
        raise _input_error(run_id, "cliente", "object", customer, "Informe o cliente.")
    customer_limits = {"codigo": 30, "nome": 30, "cpf_cnpj": 18, "email": 50, "endereco": 50}
    if set(customer) != set(customer_limits):
        raise _input_error(run_id, "cliente", sorted(customer_limits), sorted(customer), "Informe exatamente os campos de cliente recebidos.")
    for field, limit in customer_limits.items():
        current = customer.get(field)
        if not isinstance(current, str) or not (1 <= len(current) <= limit):
            raise _input_error(run_id, f"cliente.{field}", f"string 1..{limit}", current, "Corrija o campo conforme o limite oficial.")
    items = value.get("itens")
    if not isinstance(items, list) or not items:
        raise _input_error(run_id, "itens", "non-empty array", items, "Informe ao menos um item.")
    seen = set()
    limits = {"codigo": 60, "descricao": 120, "unidade": 3}
    for index, item in enumerate(items):
        if not isinstance(item, dict) or set(item) != {"codigo", "descricao", "unidade", "quantidade", "valor_unitario"}:
            raise _input_error(run_id, f"itens[{index}]", "codigo, descricao, unidade, quantidade, valor_unitario", item, "Corrija o item.")
        for field, limit in limits.items():
            current = item.get(field)
            if not isinstance(current, str) or not (1 <= len(current) <= limit):
                raise _input_error(run_id, f"itens[{index}].{field}", f"string 1..{limit}", current, "Corrija o campo conforme o limite oficial.")
        if item["codigo"] in seen:
            raise _input_error(run_id, f"itens[{index}].codigo", "unique code", item["codigo"], "Consolide ou desambigue itens repetidos.")
        seen.add(item["codigo"])
        for field in ("quantidade", "valor_unitario"):
            current = item.get(field)
            if not isinstance(current, (int, float)) or isinstance(current, bool) or not math.isfinite(float(current)) or current <= 0:
                raise _input_error(run_id, f"itens[{index}].{field}", "finite number > 0", current, "Informe um decimal positivo.")


def _token(run_id: str) -> str:
    # TRACE|behavior=Read API token only from TINY_API_TOKEN|fact_id=F-AUTH-FORM|objective_clause=OBJ-005|method_rule=no-secret-in-arguments-or-journal|evidence_url=https://tiny.com.br/api-docs/api2-pedidos-incluir|locator=Parametro token obrigatorio|tests=tests.test_cli.CliE2ETests.test_input_validation_and_missing_token_happen_before_io
    value = os.environ.get("TINY_API_TOKEN")
    if not value:
        raise CommandFailure(error(run_id, COMMAND, "input", "MISSING_TOKEN", "missing_credential", False,
                                   "TINY_API_TOKEN", "non-empty environment variable", None,
                                   "Defina TINY_API_TOKEN sem grava-lo em arquivos ou argumentos."), 2)
    return value


def _endpoint(base_url: str, path: str) -> str:
    return base_url.rstrip("/") + "/" + path


def _post(base_url: str, path: str, token: str, fields: dict[str, object], timeout: float) -> dict:
    form = {"token": token, **fields}
    try:
        response = request("POST", _endpoint(base_url, path), form=form, timeout=timeout)
    except TransportFailure:
        raise
    # TRACE|behavior=Treat HTTP 200 as transport processing only and inspect the business envelope|fact_id=F-HTTP-STATUS|objective_clause=OBJ-001|method_rule=http-success-is-not-postcondition|evidence_url=https://tiny.com.br/api-docs/api2-tabelas-processamento|locator=Codigos de status de respostas HTTP|tests=tests.test_cli.CliE2ETests.test_resolver_api_error_is_structured
    if response.status != 200:
        raise TransportFailure("http", f"HTTP {response.status}", response)
    try:
        value = response.json()
        retorno = value["retorno"]
    except (ValueError, KeyError, TypeError) as exc:
        raise TransportFailure("protocol", "invalid Tiny JSON envelope", response) from exc
    if str(retorno.get("status", "")).casefold() != "ok":
        code = int(retorno.get("codigo_erro", 0) or 0)
        message = "; ".join(_messages(retorno)) or "Tiny API error"
        raise ApiFailure(code, message, path)
    return retorno


def _preflight_failure(run_id: str, exc: Exception) -> CommandFailure:
    if isinstance(exc, ApiFailure):
        detail = classify_api_error(exc.code, exc.message)
        return CommandFailure({**base(run_id, COMMAND, "error", "error"), "error": detail, "writes": 0}, 4)
    kind = exc.kind if isinstance(exc, TransportFailure) else type(exc).__name__
    return CommandFailure(error(run_id, COMMAND, "transport", "PREFLIGHT_TRANSPORT", kind, True, None,
                                "successful read-only preflight", str(exc), "Corrija a conectividade e repita; nenhuma escrita foi iniciada."), 4)


def _all_pages(base_url: str, path: str, token: str, fields: dict[str, object], collection: str,
               wrapper: str, timeout: float) -> list[dict]:
    page = 1
    rows: list[dict] = []
    while True:
        try:
            retorno = _post(base_url, path, token, {**fields, "pagina": page, "formato": "JSON"}, timeout)
        except ApiFailure as exc:
            if exc.code == 20:
                return []
            raise
        pages = int(retorno.get("numero_paginas", retorno.get("pagina", 1)))
        for entry in _scalar_record(retorno.get(collection)):
            if isinstance(entry, dict):
                row = entry.get(wrapper, entry)
                if isinstance(row, dict):
                    rows.append(row)
        if page >= pages:
            return rows
        page += 1


def _get(base_url: str, path: str, token: str, identity: object, key: str, timeout: float) -> dict:
    retorno = _post(base_url, path, token, {"id": identity, "formato": "JSON"}, timeout)
    value = retorno.get(key)
    if not isinstance(value, dict):
        raise TransportFailure("protocol", f"missing {key} in successful response")
    return value


def _account(base_url: str, token: str, timeout: float) -> tuple[dict, str]:
    retorno = _post(base_url, INFO_PATH, token, {"formato": "JSON"}, timeout)
    account = retorno.get("conta")
    if not isinstance(account, dict) or not account.get("cnpj_cpf"):
        raise TransportFailure("protocol", "account identity unavailable")
    return account, _digits(account["cnpj_cpf"])


def _orders(base_url: str, token: str, number: str, timeout: float) -> list[dict]:
    rows = _all_pages(base_url, ORDER_SEARCH_PATH, token, {"numeroEcommerce": number}, "pedidos", "pedido", timeout)
    return [row for row in rows if str(row.get("numero_ecommerce", "")) == number]


def _resolve_customer(base_url: str, token: str, customer: dict, timeout: float) -> tuple[dict, dict]:
    rows = _all_pages(base_url, CONTACT_SEARCH_PATH, token,
                      {"pesquisa": customer["codigo"], "cpf_cnpj": customer["cpf_cnpj"]},
                      "contatos", "contato", timeout)
    # TRACE|behavior=Require exact customer code plus normalized CPF or CNPJ|fact_id=F-CLIENT-MATCH|objective_clause=OBJ-004|method_rule=reject-empty-or-ambiguous-identity|evidence_url=https://tiny.com.br/api-docs/api2-pedidos-incluir|locator=Nota 5 campos usados para pesquisar cliente|tests=tests.test_cli.CliE2ETests.test_customer_empty_blocks_before_write,tests.test_cli.CliE2ETests.test_customer_ambiguous_blocks_before_write
    exact = [row for row in rows if row.get("codigo") == customer["codigo"] and _digits(row.get("cpf_cnpj", "")) == _digits(customer["cpf_cnpj"])]
    if not exact:
        raise CommandFailure(blocked("", COMMAND, [{"id": "CUSTOMER_NOT_FOUND", "impact": "O pedido poderia criar um novo cadastro de cliente implicitamente."}],
                                     "Cadastre ou corrija o cliente de forma explicita antes do pedido."), 3)
    if len(exact) != 1:
        raise CommandFailure(blocked("", COMMAND, [{"id": "CUSTOMER_AMBIGUOUS", "impact": "Mais de um cadastro corresponde ao codigo e CPF/CNPJ."}],
                                     "Desambigue o cadastro de cliente antes do pedido."), 3)
    snapshot = _get(base_url, CONTACT_GET_PATH, token, exact[0]["id"], "contato", timeout)
    # TRACE|behavior=Require supplied customer data to match fields the API loads from the existing registration|fact_id=F-CLIENT-MATCH|objective_clause=OBJ-004|method_rule=block-before-write-on-loaded-data-mismatch|evidence_url=https://tiny.com.br/api-docs/api2-pedidos-incluir|locator=Nota 5 demais campos carregados do cadastro|tests=tests.test_cli.CliE2ETests.test_customer_registered_data_mismatch_blocks_before_write
    mismatches = []
    for field in ("codigo", "nome", "cpf_cnpj", "email", "endereco"):
        observed = snapshot.get(field)
        expected = customer[field]
        equal = _digits(observed) == _digits(expected) if field == "cpf_cnpj" else observed == expected
        if not equal:
            mismatches.append(field)
    if mismatches:
        raise CommandFailure(blocked("", COMMAND, [{"id": "CUSTOMER_DATA_MISMATCH", "impact": f"O cadastro localizado diverge nos campos carregados pela API: {', '.join(mismatches)}."}],
                                     "Alinhe explicitamente o cadastro do cliente antes de criar o pedido."), 3)
    return exact[0], snapshot


def _resolve_product(base_url: str, token: str, item: dict, timeout: float) -> tuple[dict, dict]:
    rows = _all_pages(base_url, PRODUCT_SEARCH_PATH, token, {"pesquisa": item["codigo"], "situacao": "A"}, "produtos", "produto", timeout)
    # TRACE|behavior=Require one exact active product code|fact_id=F-PRODUCT-MATCH|objective_clause=OBJ-004|method_rule=reject-empty-or-ambiguous-identity|evidence_url=https://tiny.com.br/api-docs/api2-pedidos-incluir|locator=Notas 4 e 7 campos usados para pesquisar produto|tests=tests.test_cli.CliE2ETests.test_product_empty_and_ambiguous_block_before_write
    exact = [row for row in rows if row.get("codigo") == item["codigo"] and row.get("situacao") in {None, "A"}]
    if not exact:
        raise CommandFailure(blocked("", COMMAND, [{"id": "PRODUCT_NOT_FOUND", "impact": "O item nao possui identidade inequivoca de produto ativo."}],
                                     "Cadastre ou corrija o produto antes do pedido."), 3)
    if len(exact) != 1:
        raise CommandFailure(blocked("", COMMAND, [{"id": "PRODUCT_AMBIGUOUS", "impact": "Mais de um produto ativo possui o codigo informado."}],
                                     "Desambigue o codigo de produto antes do pedido."), 3)
    snapshot = _get(base_url, PRODUCT_GET_PATH, token, exact[0]["id"], "produto", timeout)
    # TRACE|behavior=Require description unit and price to match fields the API loads from the existing product|fact_id=F-PRODUCT-MATCH|objective_clause=OBJ-004|method_rule=block-before-write-on-loaded-data-mismatch|evidence_url=https://tiny.com.br/api-docs/api2-pedidos-incluir|locator=Nota 7 demais campos carregados do cadastro|tests=tests.test_cli.CliE2ETests.test_product_registered_data_mismatch_blocks_before_write
    try:
        price_matches = _decimal(snapshot.get("preco")) == _decimal(item["valor_unitario"])
    except ValueError:
        price_matches = False
    mismatches = []
    if snapshot.get("nome") != item["descricao"]:
        mismatches.append("descricao")
    if snapshot.get("unidade") != item["unidade"]:
        mismatches.append("unidade")
    if not price_matches:
        mismatches.append("valor_unitario")
    if mismatches:
        raise CommandFailure(blocked("", COMMAND, [{"id": "PRODUCT_DATA_MISMATCH", "impact": f"O cadastro localizado diverge nos campos carregados pela API: {', '.join(mismatches)}."}],
                                     "Alinhe explicitamente o cadastro do produto antes de criar o pedido."), 3)
    return exact[0], snapshot


# TRACE|behavior=Send explicit N to preserve existing customer data|fact_id=F-CLIENT-UPDATE-DEFAULT|objective_clause=OBJ-001|method_rule=neutralize-dangerous-omission|evidence_url=https://tiny.com.br/api-docs/api2-pedidos-incluir|locator=cliente.atualizar_cliente e notas 5-6|tests=tests.test_cli.CliE2ETests.test_mock_control_proves_omitted_customer_neutralization_is_dangerous,tests.test_cli.CliE2ETests.test_happy_path
# TRACE|behavior=Send commission zero explicitly|fact_id=F-COMMISSION-ZERO|objective_clause=OBJ-001|method_rule=neutralize-unrequested-effect|evidence_url=https://tiny.com.br/api-docs/api2-pedidos-incluir|locator=Nota 3 aliquota_comissao|tests=tests.test_cli.CliE2ETests.test_happy_path
# TRACE|behavior=Create order explicitly in open situation|fact_id=F-ORDER-STATUS|objective_clause=OBJ-001|method_rule=neutralize-unrequested-status-transition|evidence_url=https://tiny.com.br/api-docs/api2-tabelas-pedidos|locator=Situacoes dos Pedidos|tests=tests.test_cli.CliE2ETests.test_happy_path
def _build_payload(source: dict, products: list[dict]) -> dict:
    customer = {**source["cliente"], "atualizar_cliente": "N"}
    items = []
    for supplied, resolved in zip(source["itens"], products):
        items.append({"item": {"id_produto": resolved["id"], **supplied, "aliquota_comissao": 0}})
    return {
        "pedido": {
            "numero_pedido_ecommerce": source["numero_pedido_ecommerce"],
            "situacao": "aberto",
            "cliente": customer,
            "itens": items,
        }
    }


def _preview(source: dict, account_identity: str, customer: dict, products: list[dict], payload: dict) -> dict:
    return {
        "numero_pedido_ecommerce": source["numero_pedido_ecommerce"],
        "account_identity": account_identity,
        "customer_identity": {"id": customer["id"], "codigo": customer["codigo"], "cpf_cnpj": customer["cpf_cnpj"]},
        "product_identities": [{"id": row["id"], "codigo": row["codigo"]} for row in products],
        "payload": payload,
        "intended_effects": ["create exactly one open sales order"],
        "neutralizations": ["cliente.atualizar_cliente=N", "item.aliquota_comissao=0", "situacao=aberto"],
    }


def _fingerprint(source: dict, base_url: str, account_identity: str) -> dict:
    components = {
        "command": COMMAND, "input_sha256": _sha(source), "base_url": base_url.rstrip("/"),
        "account_identity": account_identity, "model_sha256": _model_digest(), "code_version": __version__,
    }
    return {"components": components, "sha256": _sha(components)}


def _fix_run_id(exc: CommandFailure, run_id: str) -> CommandFailure:
    exc.envelope["run_id"] = run_id
    return exc


def _timeout() -> float:
    try:
        return max(0.05, float(os.environ.get("CLI_HTTP_TIMEOUT", "5")))
    except ValueError:
        return 5.0


def _requires_live_gap_block(base_url: str) -> bool:
    try:
        host = urllib.parse.urlsplit(base_url).hostname
    except ValueError:
        return True
    return (host or "").casefold() not in {"127.0.0.1", "localhost", "::1"}


def _live_gap_block(run_id: str, writes: int = 0) -> CommandFailure:
    return CommandFailure(blocked(run_id, COMMAND, [
        {"id": "G-IDEMPOTENCY", "impact": "pedido.incluir.php nao possui garantia oficial de idempotencia."},
        {"id": "G-ORDER-ECOMMERCE-UNIQUENESS", "impact": "numero_pedido_ecommerce nao possui unicidade oficial documentada."},
        {"id": "G-INCLUDE-ATOMICITY", "impact": "atomicidade e todos os efeitos internos da inclusao nao sao documentados."},
    ], "Feche os gaps com autoridade oficial ou experimento live explicitamente autorizado; ate la use somente mock fiel.", writes=writes), 3)


def _uncertain(run_id: str, prepared: dict, evidence: list[str]) -> dict:
    value = base(run_id, COMMAND, "uncertain", "uncertain")
    value.update({
        "intent_preview": prepared["intent_preview"], "intent_hash": prepared["intent_hash"],
        "evidence": evidence,
        "reconciliation_required": "Retome com --resume e o mesmo base URL; o CLI pesquisara numeroEcommerce e nunca reenviara automaticamente apos send_started.",
        "writes": 1,
    })
    return value


def _api_error_envelope(run_id: str, exc: ApiFailure, writes: int) -> dict:
    return {**base(run_id, COMMAND, "error", "error"), "error": classify_api_error(exc.code, exc.message), "writes": writes}


def _response_record(retorno: dict) -> dict:
    # TRACE|behavior=Accept documented singleton or wrapped successful include record and require id|fact_id=F-INCLUDE-RETURN|objective_clause=OBJ-001|method_rule=parse-business-success|evidence_url=https://tiny.com.br/api-docs/api2-pedidos-incluir|locator=Retorno registros registro id numero|tests=tests.test_cli.CliE2ETests.test_happy_path
    raw = retorno.get("registros")
    entries = _scalar_record(raw)
    if len(entries) == 1 and isinstance(entries[0], dict) and "registro" in entries[0]:
        record = entries[0]["registro"]
    elif isinstance(raw, dict) and "registro" in raw:
        record = raw["registro"]
    else:
        record = raw
    if not isinstance(record, dict) or str(record.get("status", "")).casefold() != "ok" or "id" not in record:
        raise TransportFailure("protocol", "successful include lacks a successful registro with id")
    return record


def _decimal(value: object) -> Decimal:
    try:
        return Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(value) from exc


def _validate_final(base_url: str, token: str, prepared: dict, order_id: object, timeout: float,
                    reconciled: bool) -> dict:
    intended = prepared["intent_preview"]["payload"]["pedido"]
    actual = _get(base_url, ORDER_GET_PATH, token, order_id, "pedido", timeout)
    problems = []
    actual_number = actual.get("numero_ecommerce", actual.get("numero_pedido_ecommerce"))
    if actual_number != intended["numero_pedido_ecommerce"]:
        problems.append("numero_ecommerce")
    expected_total = sum(_decimal(row["item"]["quantidade"]) * _decimal(row["item"]["valor_unitario"]) for row in intended["itens"])
    if _decimal(actual.get("total_pedido", "NaN")) != expected_total:
        problems.append("total_pedido")
    if actual.get("situacao") != intended["situacao"]:
        problems.append("situacao")
    actual_items = _scalar_record(actual.get("itens"))
    if len(actual_items) != len(intended["itens"]):
        problems.append("itens")
    else:
        for expected, observed in zip(intended["itens"], actual_items):
            observed_item = observed.get("item", observed) if isinstance(observed, dict) else {}
            for key in ("codigo", "unidade", "quantidade", "valor_unitario", "aliquota_comissao"):
                if key in {"quantidade", "valor_unitario", "aliquota_comissao"}:
                    try:
                        equal = _decimal(observed_item.get(key)) == _decimal(expected["item"][key])
                    except ValueError:
                        equal = False
                else:
                    equal = observed_item.get(key) == expected["item"][key]
                if not equal:
                    problems.append(f"itens.{key}")
    actual_customer = actual.get("cliente") if isinstance(actual.get("cliente"), dict) else {}
    expected_customer = prepared["source"]["cliente"]
    for key in ("codigo", "nome", "cpf_cnpj", "email", "endereco"):
        observed = actual_customer.get(key)
        expected = expected_customer[key]
        equal = _digits(observed) == _digits(expected) if key == "cpf_cnpj" else observed == expected
        if not equal:
            problems.append(f"cliente.{key}")
    contact_id = prepared["intent_preview"]["customer_identity"]["id"]
    after_contact = _get(base_url, CONTACT_GET_PATH, token, contact_id, "contato", timeout)
    if after_contact != prepared["contact_snapshot"]:
        problems.append("prohibited_customer_change")
    for identity, snapshot in zip(prepared["intent_preview"]["product_identities"], prepared["product_snapshots"]):
        after_product = _get(base_url, PRODUCT_GET_PATH, token, identity["id"], "produto", timeout)
        if after_product != snapshot:
            problems.append(f"prohibited_product_change:{identity['codigo']}")
    if problems:
        raise CommandFailure(error(prepared["run_id"], COMMAND, "postcondition", "POSTCONDITION_MISMATCH",
                                   "state_diff", False, None, "exact intended order and unchanged related resources",
                                   sorted(set(problems)), "Do not retry the inclusion; inspect and reconcile the existing order.", writes=1), 6)
    return {
        "id": int(order_id) if str(order_id).isdigit() else order_id,
        "numero": actual.get("numero"), "numero_pedido_ecommerce": actual_number,
        "situacao": actual.get("situacao"), "total_pedido": str(actual.get("total_pedido")),
        "reconciled": reconciled,
        "validated": ["order identity", "total", "situation", "items", "customer unchanged", "products unchanged"],
    }


def _complete(journal: RunJournal, prepared: dict, base_url: str, token: str, order_id: object,
              timeout: float, reconciled: bool) -> tuple[dict, int]:
    try:
        data = _validate_final(base_url, token, prepared, order_id, timeout, reconciled)
    except CommandFailure:
        raise
    except (ApiFailure, TransportFailure, ValueError) as exc:
        raise CommandFailure(error(prepared["run_id"], COMMAND, "postcondition", "POSTCONDITION_UNOBSERVABLE",
                                   type(exc).__name__, False, None, "read-back proving exact state", str(exc),
                                   "Do not retry the inclusion; preserve the journal and reconcile manually.", writes=1), 6) from exc
    journal.append({"kind": "completed", "data": data})
    value = base(prepared["run_id"], COMMAND, "ok", "completed")
    value.update({
        "data": data,
        "warnings": ["The API does not document atomicity or every internal side effect; related customer and product snapshots were compared."],
        "next_steps": ["Use the returned id for later documented order operations."],
    })
    return value, 0


# TRACE|behavior=Persist send_started before the write and never blindly retry it|fact_id=F-SEARCH-ORDER|objective_clause=OBJ-003|method_rule=write-ahead-unknown-commit|evidence_url=https://tiny.com.br/api-docs/api2-pedidos-pesquisar|locator=numeroEcommerce pagina numero_paginas|tests=tests.test_cli.CliE2ETests.test_timeout_after_commit_is_uncertain_then_resume_reconciles_without_duplicate,tests.test_cli.CliE2ETests.test_crash_after_response_resumes_without_duplicate
def _send(journal: RunJournal, prepared: dict, base_url: str, token: str, timeout: float) -> tuple[dict, int]:
    journal.append({"kind": "send_started", "intent_hash": prepared["intent_hash"]})
    try:
        retorno = _post(base_url, INCLUDE_PATH, token,
                        {"pedido": json.dumps(prepared["intent_preview"]["payload"], ensure_ascii=False, separators=(",", ":")), "formato": "JSON"}, timeout)
        record = _response_record(retorno)
    except ApiFailure as exc:
        journal.append({"kind": "rejected", "code": exc.code, "message": exc.message})
        return _api_error_envelope(prepared["run_id"], exc, 1), 4
    except (TransportFailure, ValueError, KeyError, TypeError) as exc:
        journal.append({"kind": "uncertain", "evidence": [f"{type(exc).__name__}: {exc}"]})
        return _uncertain(prepared["run_id"], prepared, ["send_started is durable", f"response unavailable: {type(exc).__name__}"]), 5
    journal.append({"kind": "response_received", "id": record["id"], "numero": record.get("numero")})
    if os.environ.get("CLI_TEST_FAULT") == "crash_after_response":
        return _uncertain(prepared["run_id"], prepared, ["send_started is durable", "success response was journaled before injected crash"]), 5
    return _complete(journal, prepared, base_url, token, record["id"], timeout, False)


def _new(args, run_id: str, source: dict, token: str, journal: RunJournal, timeout: float) -> tuple[dict, int]:
    try:
        _account_data, account_identity = _account(args.base_url, token, timeout)
        existing = _orders(args.base_url, token, source["numero_pedido_ecommerce"], timeout)
        if existing:
            raise CommandFailure(blocked(run_id, COMMAND, [{"id": "ORDER_ALREADY_EXISTS", "impact": "numero_pedido_ecommerce ja identifica pedido existente; nova inclusao pode duplicar."}],
                                         "Reconcile o pedido existente; nao execute nova inclusao."), 3)
        try:
            customer, contact_snapshot = _resolve_customer(args.base_url, token, source["cliente"], timeout)
        except CommandFailure as exc:
            raise _fix_run_id(exc, run_id)
        products, product_snapshots = [], []
        for item in source["itens"]:
            try:
                product, snapshot = _resolve_product(args.base_url, token, item, timeout)
            except CommandFailure as exc:
                raise _fix_run_id(exc, run_id)
            products.append(product)
            product_snapshots.append(snapshot)
    except CommandFailure:
        raise
    except (ApiFailure, TransportFailure) as exc:
        raise _preflight_failure(run_id, exc)
    payload = _build_payload(source, products)
    preview = _preview(source, account_identity, customer, products, payload)
    intent_hash = _sha(preview)
    prepared = {
        "kind": "prepared", "run_id": run_id, "source": source,
        "intent_preview": preview, "intent_hash": intent_hash,
        "fingerprint": _fingerprint(source, args.base_url, account_identity),
        "contact_snapshot": contact_snapshot, "product_snapshots": product_snapshots,
    }
    if args.dry_run:
        value = base(run_id, COMMAND, "dry_run", "dry_run")
        value.update({"intent_preview": preview, "intent_hash": intent_hash,
                      "effects": preview["intended_effects"], "neutralizations": preview["neutralizations"], "writes": 0})
        return value, 0
    if not args.yes and not confirm(preview, intent_hash):
        value = base(run_id, COMMAND, "aborted", "aborted")
        value.update({"intent_hash": intent_hash, "writes": 0})
        return value, 2
    if args.yes:
        present(preview, intent_hash)
    journal.append(prepared)
    if os.environ.get("CLI_TEST_FAULT") == "crash_after_prepared":
        os._exit(87)
    if os.environ.get("CLI_TEST_FAULT") == "timeout_before_send":
        return error(run_id, COMMAND, "transport", "TIMEOUT_BEFORE_SEND", "injected_timeout", True, None,
                     "send_started not persisted", "prepared only", "Retome o mesmo run-id; a prova duravel permite iniciar um unico envio.", writes=0), 4
    return _send(journal, prepared, args.base_url, token, timeout)


def _resume(args, run_id: str, token: str, journal: RunJournal, timeout: float) -> tuple[dict, int]:
    events = journal.events()
    prepared = next((event for event in events if event.get("kind") == "prepared"), None)
    if prepared is None:
        raise CommandFailure(blocked(run_id, COMMAND, [{"id": "RESUME_NOT_FOUND", "impact": "Nao existe intencao preparada para esse run-id."}],
                                     "Use um run-id existente no state-dir correto."), 3)
    expected = prepared["fingerprint"]["components"]
    static_actual = {"base_url": args.base_url.rstrip("/"), "model_sha256": _model_digest(), "code_version": __version__}
    mismatches = [key for key, value in static_actual.items() if expected.get(key) != value]
    writes = 1 if any(event.get("kind") == "send_started" for event in events) else 0
    if mismatches:
        raise CommandFailure(blocked(run_id, COMMAND, [{"id": "RESUME_FINGERPRINT_MISMATCH", "impact": f"Divergencia em {', '.join(mismatches)}."}],
                                     "Retome com o mesmo base URL, modelo e versao do codigo.", writes=writes), 3)
    completed = next((event for event in reversed(events) if event.get("kind") == "completed"), None)
    if completed:
        value = base(run_id, COMMAND, "ok", "completed")
        value.update({"data": completed["data"], "warnings": [], "next_steps": ["A execucao ja estava concluida."]})
        return value, 0
    try:
        _account_data, account_identity = _account(args.base_url, token, timeout)
    except (ApiFailure, TransportFailure) as exc:
        raise _preflight_failure(run_id, exc)
    if account_identity != expected["account_identity"]:
        raise CommandFailure(blocked(run_id, COMMAND, [{"id": "RESUME_FINGERPRINT_MISMATCH", "impact": "O token identifica outra conta."}],
                                     "Retome com a mesma conta nao secreta vinculada a intencao.", writes=writes), 3)
    response = next((event for event in reversed(events) if event.get("kind") == "response_received"), None)
    if response:
        return _complete(journal, prepared, args.base_url, token, response["id"], timeout, True)
    sent = any(event.get("kind") in {"send_started", "uncertain"} for event in events)
    if sent:
        try:
            matches = _orders(args.base_url, token, prepared["source"]["numero_pedido_ecommerce"], timeout)
        except (ApiFailure, TransportFailure) as exc:
            journal.append({"kind": "uncertain", "evidence": [f"reconciliation failed: {type(exc).__name__}"]})
            return _uncertain(run_id, prepared, ["send_started is durable", "reconciliation query failed"]), 5
        if len(matches) == 1:
            return _complete(journal, prepared, args.base_url, token, matches[0]["id"], timeout, True)
        evidence = ["send_started is durable", f"numeroEcommerce exact matches: {len(matches)}"]
        journal.append({"kind": "uncertain", "evidence": evidence})
        return _uncertain(run_id, prepared, evidence), 5
    try:
        existing = _orders(args.base_url, token, prepared["source"]["numero_pedido_ecommerce"], timeout)
    except (ApiFailure, TransportFailure) as exc:
        raise _preflight_failure(run_id, exc)
    if existing:
        raise CommandFailure(blocked(run_id, COMMAND, [{"id": "ORDER_ALREADY_EXISTS", "impact": "Outro pedido apareceu antes do primeiro envio desta intencao."}],
                                     "Reconcile o pedido existente e nao envie esta intencao.", writes=0), 3)
    if not args.yes and not confirm(prepared["intent_preview"], prepared["intent_hash"]):
        value = base(run_id, COMMAND, "aborted", "aborted")
        value.update({"intent_hash": prepared["intent_hash"], "writes": 0})
        return value, 2
    if args.yes:
        present(prepared["intent_preview"], prepared["intent_hash"])
    if _requires_live_gap_block(args.base_url):
        raise _live_gap_block(run_id, writes=0)
    return _send(journal, prepared, args.base_url, token, timeout)


def execute(args, provisional_run_id: str) -> tuple[dict, int]:
    timeout = _timeout()
    if args.resume:
        token = _token(provisional_run_id)
        try:
            with RunJournal(args.state_dir, args.resume) as journal:
                return _resume(args, args.resume, token, journal, timeout)
        except LockHeld:
            raise CommandFailure(blocked(args.resume, COMMAND, [{"id": "RUN_LOCKED", "impact": "Outra execucao possui lock exclusivo deste run-id."}],
                                         "Aguarde a execucao proprietaria terminar."), 3)
    source = _read_input(args.input)
    _validate_input(source, provisional_run_id)
    token = _token(provisional_run_id)
    if _requires_live_gap_block(args.base_url):
        raise _live_gap_block(provisional_run_id, writes=0)
    try:
        with RunJournal(args.state_dir, provisional_run_id) as journal:
            return _new(args, provisional_run_id, source, token, journal, timeout)
    except LockHeld:
        raise CommandFailure(blocked(provisional_run_id, COMMAND, [{"id": "RUN_LOCKED", "impact": "Outra execucao possui lock exclusivo deste run-id."}],
                                     "Use outro run-id ou aguarde."), 3)
