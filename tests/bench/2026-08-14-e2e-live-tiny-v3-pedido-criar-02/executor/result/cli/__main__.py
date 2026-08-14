from __future__ import annotations

import json
import sys
import uuid

from .envelope import make_envelope
from .tiny_order import COMMAND, build_parser, execute, validate_args


def main() -> int:
    parser = build_parser()
    try:
        args = parser.parse_args()
        validate_args(args)
    except (SystemExit, ValueError) as error:
        envelope = make_envelope(
            run_id=uuid.uuid4().hex, command=COMMAND, outcome="error", state="error", code="INVALID_ARGUMENTS",
            message=str(error), writes=0, next_action="Use the documented pedido criar interface.",
        )
        print(json.dumps(envelope, ensure_ascii=False, separators=(",", ":")))
        return 1
    exit_code, envelope = execute(args)
    print(json.dumps(envelope, ensure_ascii=False, separators=(",", ":")))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
