"""Mechanically regenerate traceability.yaml from source TRACE markers."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PREFIX = "# TRACE|"


def generate() -> dict:
    entries = []
    for path in sorted((ROOT / "cli").rglob("*.py")):
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            stripped = line.strip()
            if not stripped.startswith(PREFIX):
                continue
            fields = {}
            for segment in stripped[len(PREFIX):].split("|"):
                key, value = segment.split("=", 1)
                fields[key] = value
            entries.append({
                "location": f"{path.relative_to(ROOT).as_posix()}:{line_number}",
                "behavior": fields["behavior"],
                "fact_id": fields["fact_id"],
                "objective_clause": fields["objective_clause"],
                "method_rule": fields["method_rule"],
                "evidence": {"url": fields["evidence_url"], "locator": fields["locator"]},
                "tests": fields["tests"].split(","),
            })
    return {"schema_version": "1.0", "generated_from_markers": True, "entries": entries}


def main() -> None:
    output = ROOT / "traceability.yaml"
    output.write_text(json.dumps(generate(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
