from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any


RUN_ID = re.compile(r"^[0-9a-f]{32}$")


class Journal:
    def __init__(self, state_dir: Path, run_id: str) -> None:
        if not RUN_ID.fullmatch(run_id):
            raise ValueError("invalid run_id")
        self.state_dir = state_dir.resolve()
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.path = self.state_dir / f"{run_id}.jsonl"
        if self.path.parent != self.state_dir:
            raise ValueError("invalid journal path")

    def append(self, event: str, data: dict[str, Any]) -> None:
        record = json.dumps({"event": event, "data": data}, ensure_ascii=False, separators=(",", ":")) + "\n"
        with self.path.open("a", encoding="utf-8", newline="\n") as stream:
            stream.write(record)
            stream.flush()
            os.fsync(stream.fileno())

    def load(self) -> list[dict[str, Any]]:
        if not self.path.exists():
            return []
        records: list[dict[str, Any]] = []
        for line in self.path.read_text(encoding="utf-8").splitlines():
            parsed = json.loads(line)
            if set(parsed) != {"event", "data"} or not isinstance(parsed["event"], str) or not isinstance(parsed["data"], dict):
                raise ValueError("invalid journal record")
            records.append(parsed)
        return records
