import json
from pathlib import Path


class Journal:
    def __init__(self, state_dir, run_id):
        self.path = Path(state_dir) / f"{run_id}.jsonl"
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def append(self, event, **fields):
        record = {"event": event, **fields}
        with self.path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
            stream.flush()

    def records(self):
        if not self.path.exists():
            return []
        return [json.loads(line) for line in self.path.read_text(encoding="utf-8").splitlines() if line]

    def last(self, event):
        found = [item for item in self.records() if item.get("event") == event]
        return found[-1] if found else None
