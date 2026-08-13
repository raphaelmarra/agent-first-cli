import argparse
import json
import os
import sys
import uuid
from pathlib import Path

from jsonschema import ValidationError

from .contracts import load_contract, validate_envelope
from .engine import Engine, envelope


def parser():
    root = argparse.ArgumentParser(prog="python -m cli")
    sub = root.add_subparsers(dest="command", required=True)
    command = sub.add_parser("cadastrar-pedido")
    command.add_argument("--input", required=True)
    command.add_argument("--json", action="store_true")
    command.add_argument("--dry-run", action="store_true")
    command.add_argument("--yes", action="store_true")
    command.add_argument("--base-url", default=None)
    command.add_argument("--state-dir", required=True)
    command.add_argument("--run-id", default=None)
    return root


def read_input(path):
    text = sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8")
    value = json.loads(text)
    if not isinstance(value, dict):
        raise ValueError("input must be an object")
    client = value.get("cliente")
    items = value.get("itens")
    if not isinstance(client, dict) or not isinstance(items, list) or not items:
        raise ValueError("cliente object and non-empty itens list are required")
    for field in ("codigo", "nome", "cpf_cnpj"):
        if not client.get(field):
            raise ValueError(f"cliente.{field} is required by task policy")
    for index, item in enumerate(items):
        for field in ("descricao", "unidade", "quantidade", "valor_unitario"):
            if field not in item:
                raise ValueError(f"itens[{index}].{field} is required")
    return value


def emit(result):
    validate_envelope(result)
    print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))


def run(argv=None):
    args = parser().parse_args(argv)
    run_id = args.run_id or str(uuid.uuid4())
    try:
        contract = load_contract()
        business = read_input(args.input)
    except (OSError, ValueError, json.JSONDecodeError, ValidationError) as exc:
        result = envelope(run_id, "error", "failed", error={"channel": "input", "code": "INVALID_INPUT", "kind": "validation", "retryable": False, "field": None, "expected": "valid pedido business object", "received": None, "suggestion": str(exc)})
        emit(result)
        return 1
    token = os.environ.get("TINY_API_TOKEN")
    if not token:
        result = envelope(run_id, "blocked", "blocked", gaps=contract["task"]["blocking_gap_refs"], action_required="Defina TINY_API_TOKEN com credencial autorizada.", writes=0)
        emit(result)
        return 1
    base_url = args.base_url or contract["api_model"]["base_url"]
    try:
        result = Engine(contract, base_url, args.state_dir, token, run_id).execute(business, yes=args.yes, dry_run=args.dry_run)
    except Exception as exc:
        result = envelope(run_id, "error", "failed", error={"channel": "transport", "code": "EXECUTION_FAILED", "kind": "transport", "retryable": False, "field": None, "expected": "successful request", "received": type(exc).__name__, "suggestion": str(exc)})
    emit(result)
    return 0 if result["outcome"] in {"ok", "preview", "dry_run"} else 1


def main():
    raise SystemExit(run())
