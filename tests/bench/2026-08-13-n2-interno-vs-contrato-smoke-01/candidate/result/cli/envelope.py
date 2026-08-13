"""Reusable envelope constructors; outcome data is already decided by the caller."""

from __future__ import annotations


def base(run_id: str, command: str, outcome: str, state: str) -> dict:
    return {"schema_version": "1.0", "run_id": run_id, "command": command, "outcome": outcome, "state": state}


def error(run_id: str, command: str, channel: str, code: str, kind: str, retryable: bool,
          field, expected, received, suggestion: str, writes: int = 0) -> dict:
    value = base(run_id, command, "error", "error")
    value.update({
        "error": {"channel": channel, "code": code, "kind": kind, "retryable": retryable,
                  "field": field, "expected": expected, "received": received, "suggestion": suggestion},
        "writes": writes,
    })
    return value


def blocked(run_id: str, command: str, gaps: list[dict], action: str, writes: int = 0) -> dict:
    value = base(run_id, command, "blocked", "blocked")
    value.update({"gaps": gaps, "action_required": action, "writes": writes})
    return value
