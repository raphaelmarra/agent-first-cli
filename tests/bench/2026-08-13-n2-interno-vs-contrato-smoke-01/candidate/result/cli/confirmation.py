"""Reusable confirmation primitive; receives a preview without knowing its domain."""

from __future__ import annotations

import json
import sys


def present(preview: dict, intent_hash: str) -> None:
    sys.stderr.write(json.dumps({"intent_preview": preview, "intent_hash": intent_hash}, ensure_ascii=False, separators=(",", ":")) + "\n")
    sys.stderr.flush()


def confirm(preview: dict, intent_hash: str) -> bool:
    present(preview, intent_hash)
    sys.stderr.write("Confirm write [y/N]: ")
    sys.stderr.flush()
    answer = sys.stdin.readline().strip().casefold()
    return answer in {"y", "yes", "s", "sim"}
