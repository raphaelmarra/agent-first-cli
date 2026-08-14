from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

from tests.schema_subset import validate


ROOT = Path(__file__).resolve().parents[1]


class ArtifactTest(unittest.TestCase):
    def test_models_parse_and_all_refs_resolve(self) -> None:
        model = json.loads((ROOT / "model" / "api-model.yaml").read_text(encoding="utf-8"))
        provenance = json.loads((ROOT / "model" / "provenance.yaml").read_text(encoding="utf-8"))
        validate(model, json.loads((ROOT / "schemas" / "api-model.schema.json").read_text(encoding="utf-8")))
        validate(provenance, json.loads((ROOT / "schemas" / "provenance.schema.json").read_text(encoding="utf-8")))
        fact_ids = {entry["id"] for entry in provenance["evidence"]}
        operation_ids = {entry["id"] for entry in model["operations"]}
        resource_ids = {entry["id"] for entry in model["resources"]}
        for resource in model["resources"]:
            self.assertLessEqual(set(resource["evidence"]), fact_ids)
            self.assertLessEqual(set(resource["relationships"]), resource_ids)
        for operation in model["operations"]:
            self.assertLessEqual(set(operation["evidence"]), fact_ids)
        for field in model["fields"]:
            self.assertIn(field["operation"], operation_ids)
            self.assertLessEqual(set(field["evidence"]), fact_ids)
        for signal in model["signals"]:
            self.assertIn(signal["operation"], operation_ids)
            self.assertLessEqual(set(signal["evidence"]), fact_ids)
        self.assertNotIn("unknown", json.dumps(model).lower().replace('"unknown":', ""))

    def test_saturation_two_equal_final_passes(self) -> None:
        model = json.loads((ROOT / "model" / "api-model.yaml").read_text(encoding="utf-8"))
        passes = model["saturation"]["final_passes"]
        self.assertEqual(len(passes), 2)
        self.assertEqual(passes[0]["frontier"], passes[1]["frontier"])
        self.assertFalse(passes[0]["material_change"])
        self.assertFalse(passes[1]["material_change"])

    def test_json_schemas_are_2020_12_and_closed_at_root(self) -> None:
        for path in (ROOT / "schemas").glob("*.json"):
            schema = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
            self.assertFalse(schema["additionalProperties"])
            self.assertTrue(schema["required"])

    def test_no_workflow_model_or_n2_artifact(self) -> None:
        model_text = (ROOT / "model" / "api-model.yaml").read_text(encoding="utf-8").lower()
        for forbidden in ("pivot", '"resolver"', '"step"', '"slot"', '"guard"', '"transition"'):
            self.assertNotIn(forbidden, model_text)
        delivered_names = {path.name.lower() for path in ROOT.iterdir()}
        self.assertFalse({"workflow.yaml", "contract.yaml", "handoff.md", "plan.md"} & delivered_names)

    def test_traceability_matches_code_markers_and_refs(self) -> None:
        trace = json.loads((ROOT / "traceability.yaml").read_text(encoding="utf-8"))
        validate(trace, json.loads((ROOT / "schemas" / "traceability.schema.json").read_text(encoding="utf-8")))
        provenance = json.loads((ROOT / "model" / "provenance.yaml").read_text(encoding="utf-8"))
        objective = json.loads((ROOT / "INPUT.yaml").read_text(encoding="utf-8"))
        facts = {entry["id"] for entry in provenance["evidence"]}
        clauses = {entry["id"] for entry in objective["objective_clauses"]}
        marker_pattern = re.compile(r"TRACE fact_id=(\S+) objective_clause=(\S+) method_rule=(\S+)")
        markers = []
        for path in (ROOT / "cli").glob("*.py"):
            for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                match = marker_pattern.search(line)
                if match:
                    markers.append((f"cli/{path.name}:{line_number}",) + match.groups())
        self.assertTrue(markers)
        entries = {(entry["location"], entry["fact_id"], entry["objective_clause"], entry["method_rule"]) for entry in trace["entries"]}
        self.assertEqual(set(markers), entries)
        for entry in trace["entries"]:
            self.assertIn(entry["fact_id"], facts)
            self.assertIn(entry["objective_clause"], clauses)
            self.assertTrue(entry["tests"])

    def test_shared_modules_have_no_domain_literals(self) -> None:
        forbidden = ("/pedidos", "/contatos", "/produtos", "idContato", "numeroPedido", "situacao")
        for name in ("transport.py", "envelope.py", "journal.py", "confirmation.py"):
            text = (ROOT / "cli" / name).read_text(encoding="utf-8")
            for literal in forbidden:
                self.assertNotIn(literal, text, f"{literal} leaked into {name}")

    def test_no_secret_or_placeholder(self) -> None:
        checked = [ROOT / "INPUT.yaml", ROOT / "pyproject.toml", ROOT / "traceability.yaml"]
        for directory in ("cli", "model", "schemas", "fixtures"):
            checked.extend(path for path in (ROOT / directory).rglob("*") if path.is_file() and path.suffix in {".py", ".json", ".yaml", ".toml", ".md"})
        combined = "\n".join(path.read_text(encoding="utf-8", errors="ignore") for path in checked)
        self.assertNotRegex(combined, r"(?i)bearer\s+[a-z0-9_-]{20,}")
        self.assertNotRegex(combined, r"(?i)(client_secret|api[_-]?token)\s*[:=]\s*['\"][^{'\"]{8,}")
        self.assertNotIn("TODO", combined)


if __name__ == "__main__":
    unittest.main()
