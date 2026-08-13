from __future__ import annotations

import argparse
import json
import os
import sys
import uuid

from .tiny_order import CommandFailure, execute


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(prog="python -m cli")
    commands = root.add_subparsers(dest="command", required=True)
    command = commands.add_parser("cadastrar-pedido", help="Cadastrar um pedido de venda na API 2.0 da Tiny/Olist")
    source = command.add_mutually_exclusive_group(required=True)
    source.add_argument("--input", help="Objeto JSON por arquivo ou - para stdin")
    source.add_argument("--resume", help="Retomar a intencao persistida pelo run-id")
    command.add_argument("--json", action="store_true", required=True, help="Emitir um unico envelope JSON em stdout")
    command.add_argument("--dry-run", action="store_true")
    command.add_argument("--yes", action="store_true", help="Confirmacao explicita nao interativa")
    command.add_argument("--base-url", required=True, help="Raiz da API, por exemplo https://api.tiny.com.br/api2")
    command.add_argument("--state-dir", required=True, help="Diretorio persistente de journals")
    return root


def _error(run_id: str, code: str, kind: str, field, expected, received, suggestion: str) -> dict:
    return {
        "schema_version": "1.0", "run_id": run_id, "command": "cadastrar-pedido",
        "outcome": "error", "state": "error",
        "error": {
            "channel": "input", "code": code, "kind": kind, "retryable": False,
            "field": field, "expected": expected, "received": received, "suggestion": suggestion,
        },
        "writes": 0,
    }


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    provisional_run_id = args.resume or str(uuid.uuid4())
    try:
        envelope, status = execute(args, provisional_run_id)
    except CommandFailure as exc:
        envelope, status = exc.envelope, exc.exit_code
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        envelope = _error(provisional_run_id, "INVALID_INPUT", type(exc).__name__, "--input", "valid UTF-8 JSON object", str(exc), "Corrija o arquivo de entrada e tente novamente.")
        status = 2
    except Exception as exc:  # fail closed while preserving the stdout contract
        envelope = {
            "schema_version": "1.0", "run_id": provisional_run_id, "command": "cadastrar-pedido",
            "outcome": "error", "state": "error",
            "error": {
                "channel": "internal", "code": "INTERNAL_ERROR", "kind": type(exc).__name__, "retryable": False,
                "field": None, "expected": "safe deterministic execution", "received": str(exc),
                "suggestion": "Preserve the state directory and inspect the journal before any new attempt.",
            },
            "writes": 0,
        }
        status = 70
    print(json.dumps(envelope, ensure_ascii=False, separators=(",", ":")), flush=True)
    if os.environ.get("CLI_TEST_FAULT") == "crash_after_response" and envelope.get("outcome") == "uncertain":
        os._exit(86)
    return status


if __name__ == "__main__":
    sys.exit(main())
