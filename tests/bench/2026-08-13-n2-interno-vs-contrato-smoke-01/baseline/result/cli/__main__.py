from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

from .contract import ContractError, load_contract, validate_contract, validate_json_schema_instance
from .engine import AgentFirstEngine


def _package_root() -> Path:
    candidates = [Path(__file__).resolve().parents[1], Path(sys.prefix)]
    for candidate in candidates:
        if (candidate / "contracts" / "agent-first.yaml").is_file():
            return candidate
    raise OSError("installed contract assets were not found")


def _load_json(path: str) -> dict[str, Any]:
    if path == "-":
        raw = sys.stdin.read()
    else:
        raw = Path(path).read_text(encoding="utf-8")
    parsed = json.loads(raw)
    if not isinstance(parsed, dict):
        raise ValueError("input JSON root must be an object")
    return parsed


def _parser(command: str) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m cli")
    subparsers = parser.add_subparsers(dest="command", required=True)
    business = subparsers.add_parser(command)
    business.add_argument("--input", help="JSON object file, or - for stdin")
    business.add_argument("--json", action="store_true", required=True, help="emit one JSON envelope")
    business.add_argument("--dry-run", action="store_true", help="resolve and preview with zero writes")
    business.add_argument("--yes", action="store_true", help="confirm the single pivot write")
    business.add_argument("--base-url", required=True, help="API base URL")
    business.add_argument("--state-dir", required=True, help="append-only run journal directory")
    business.add_argument("--resume", help="resume an existing run without another write")
    return parser


def main(argv: list[str] | None = None) -> int:
    try:
        package_root = _package_root()
        contract_path = package_root / "contracts" / "agent-first.yaml"
        schema_path = package_root / "contracts" / "agent-first.schema.json"
        envelope_path = package_root / "contracts" / "envelope.schema.json"
        contract = load_contract(contract_path)
        contract_schema = json.loads(schema_path.read_text(encoding="utf-8"))
        envelope_schema = json.loads(envelope_path.read_text(encoding="utf-8"))
        validate_json_schema_instance(contract, contract_schema)
        validate_contract(contract)
        args = _parser(contract["task"]["command"]).parse_args(argv)
        if args.resume and args.input:
            raise ValueError("--resume and --input are mutually exclusive")
        if not args.resume and not args.input:
            raise ValueError("--input is required unless --resume is used")
        input_data = None if args.resume else _load_json(args.input)
        engine = AgentFirstEngine(contract, envelope_schema, environment=os.environ)
        envelope = engine.run(
            input_data=input_data,
            base_url=args.base_url,
            state_dir=args.state_dir,
            yes=args.yes,
            dry_run=args.dry_run,
            resume=args.resume,
        )
        sys.stdout.write(json.dumps(envelope, ensure_ascii=False, separators=(",", ":")) + "\n")
        return 0 if envelope["outcome"] in {"ok", "preview", "dry_run"} else 2
    except (OSError, ValueError, json.JSONDecodeError, ContractError) as exc:
        envelope = {
            "schema_version": "agent-first-envelope/1",
            "run_id": "unstarted",
            "task": "unloaded",
            "outcome": "error",
            "state": "failed",
            "writes": 0,
            "error": {
                "channel": "input" if isinstance(exc, (ValueError, json.JSONDecodeError)) else "contract",
                "code": "CLI_SETUP_ERROR",
                "kind": type(exc).__name__,
                "retryable": False,
                "field": None,
                "expected": "valid invocation and package",
                "received": str(exc),
                "suggestion": "Corrija a entrada ou reinstale o pacote antes de tentar novamente.",
            },
        }
        sys.stdout.write(json.dumps(envelope, ensure_ascii=False, separators=(",", ":")) + "\n")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
