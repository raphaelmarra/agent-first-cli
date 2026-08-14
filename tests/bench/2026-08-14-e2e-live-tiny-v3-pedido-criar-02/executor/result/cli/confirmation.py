from __future__ import annotations

import json
import sys
from typing import Any


def confirm(preview: dict[str, Any]) -> bool:
    rendered = json.dumps(preview, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    print(f"CONFIRM {rendered} [y/N]", file=sys.stderr, flush=True)
    answer = sys.stdin.readline()
    return answer.strip().lower() in {"y", "yes", "s", "sim"}
