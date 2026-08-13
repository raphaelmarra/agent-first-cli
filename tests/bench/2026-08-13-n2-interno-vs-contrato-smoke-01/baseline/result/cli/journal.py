from __future__ import annotations

import json
import os
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


class JournalError(RuntimeError):
    pass


class Journal:
    """Append-only JSONL journal. Every append is flushed before returning."""

    def __init__(self, state_dir: str | Path, run_id: str | None = None, *, create: bool = False):
        self.state_dir = Path(state_dir)
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.run_id = run_id or uuid.uuid4().hex
        if not self.run_id or any(char not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_" for char in self.run_id):
            raise JournalError("invalid run_id")
        self.path = self.state_dir / f"{self.run_id}.jsonl"
        if create and self.path.exists():
            raise JournalError("run journal already exists")

    def append(self, event: str, data: dict[str, Any]) -> None:
        record = {
            "event": event,
            "at": datetime.now(timezone.utc).isoformat(),
            "data": data,
        }
        encoded = json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        with self.path.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(encoded + "\n")
            handle.flush()
            os.fsync(handle.fileno())

    def read(self) -> list[dict[str, Any]]:
        if not self.path.exists():
            raise JournalError("run journal not found")
        records: list[dict[str, Any]] = []
        with self.path.open("r", encoding="utf-8") as handle:
            for number, line in enumerate(handle, 1):
                try:
                    record = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise JournalError(f"invalid journal record at line {number}") from exc
                if not isinstance(record, dict) or set(record) != {"event", "at", "data"}:
                    raise JournalError(f"invalid journal shape at line {number}")
                records.append(record)
        return records

    def latest(self, event: str) -> dict[str, Any] | None:
        for record in reversed(self.read()):
            if record["event"] == event:
                return record["data"]
        return None

    def has(self, event: str) -> bool:
        return any(record["event"] == event for record in self.read())
