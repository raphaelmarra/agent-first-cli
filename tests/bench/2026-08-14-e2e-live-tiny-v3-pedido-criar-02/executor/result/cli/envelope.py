from __future__ import annotations

from typing import Any


OUTCOMES = {"preview", "ok", "dry_run", "aborted", "blocked", "uncertain", "error"}


def make_envelope(
    *, run_id: str, command: str, outcome: str, state: str, code: str,
    message: str, writes: int, data: dict[str, Any] | None = None,
    evidence: list[dict[str, Any]] | None = None, retryable: bool = False,
    next_action: str | None = None,
) -> dict[str, Any]:
    if outcome not in OUTCOMES:
        raise ValueError(f"unsupported outcome: {outcome}")
    if writes not in (0, 1):
        raise ValueError("writes must be zero or one")
    return {
        "schema_version": "1.0", "run_id": run_id, "command": command,
        "outcome": outcome, "state": state, "code": code, "message": message,
        "writes": writes, "data": data, "evidence": evidence or [],
        "retryable": retryable, "next_action": next_action,
    }
