from __future__ import annotations

import importlib
import json
import re
import unittest
from pathlib import Path

from tests.generate_traceability import generate
from tests.schema_check import validate


ROOT = Path(__file__).resolve().parents[1]


def load(path: str):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class PackageConformanceTests(unittest.TestCase):
    def test_instances_validate_against_their_schemas(self):
        pairs = [
            ("model/api-model.yaml", "schemas/api-model.schema.json"),
            ("model/provenance.yaml", "schemas/provenance.schema.json"),
            ("traceability.yaml", "schemas/traceability.schema.json"),
        ]
        for instance_path, schema_path in pairs:
            validate(load(instance_path), load(schema_path))
        validate(load("tests/live-blocked-envelope.json"), load("schemas/envelope.schema.json"))

    def test_install_smoke_report(self):
        report = load("tests/install-report.json")
        self.assertEqual(report, {"schema_version": "1.0", "installed": True, "command_outcome": "ok", "write_count": 1})

    def test_model_ids_refs_and_coverage_equalities(self):
        model = load("model/api-model.yaml")
        provenance = load("model/provenance.yaml")
        fact_ids = [item["id"] for item in model["facts"]]
        gap_ids = [item["id"] for item in model["gaps"]]
        evidence_ids = [item["id"] for item in provenance["evidence"]]
        self.assertEqual(len(fact_ids), len(set(fact_ids)))
        self.assertEqual(len(gap_ids), len(set(gap_ids)))
        self.assertEqual(len(evidence_ids), len(set(evidence_ids)))
        self.assertTrue(set(ref for fact in model["facts"] for ref in fact["evidence_refs"]) <= set(evidence_ids))
        self.assertTrue(set(ref for evidence in provenance["evidence"] for ref in evidence["fact_refs"]) <= set(fact_ids))
        for fact in model["facts"]:
            for evidence_ref in fact["evidence_refs"]:
                evidence = next(item for item in provenance["evidence"] if item["id"] == evidence_ref)
                self.assertIn(fact["id"], evidence["fact_refs"])
        coverage = model["coverage"]
        self.assertEqual(coverage["documented_error_codes"], coverage["modeled_error_codes"])
        self.assertEqual(set(coverage["documented_omission_effect_refs"]), set(coverage["modeled_omission_effect_refs"]))
        self.assertTrue(set(coverage["modeled_omission_effect_refs"]) <= set(fact_ids))
        self.assertTrue(all(item["status"] == "complete" and item["fact_ref"] in fact_ids for item in coverage["pertinent_paginations"]))
        needs = {item["resolution_ref"] for item in model["saturation"]["factual_needs"]}
        self.assertTrue(needs <= set(fact_ids + gap_ids))
        from cli.tiny_order import MODEL_SHA256
        import hashlib
        self.assertEqual(MODEL_SHA256, hashlib.sha256((ROOT / "model" / "api-model.yaml").read_bytes()).hexdigest())

    def test_saturation_set_equalities(self):
        saturation = load("model/api-model.yaml")["saturation"]
        frontier = set(saturation["frontier_discovered"])
        inspected = set(saturation["inspected"])
        excluded = {item["url"] for item in saturation["excluded"]}
        self.assertEqual(frontier, inspected | excluded)
        self.assertFalse(inspected & excluded)
        self.assertEqual(inspected, set(saturation["final_pass_1"]))
        self.assertEqual(inspected, set(saturation["final_pass_2"]))
        self.assertEqual(saturation["material_changes_pass_1"], 0)
        self.assertEqual(saturation["material_changes_pass_2"], 0)

    def test_traceability_is_exactly_regenerated_and_resolvable(self):
        actual = load("traceability.yaml")
        self.assertEqual(actual, generate())
        model = load("model/api-model.yaml")
        provenance = load("model/provenance.yaml")
        fact_ids = {item["id"] for item in model["facts"]}
        evidence_by_fact = {}
        for evidence in provenance["evidence"]:
            for fact_id in evidence["fact_refs"]:
                evidence_by_fact.setdefault(fact_id, set()).add(evidence["url"])
        self.assertTrue(actual["entries"])
        for entry in actual["entries"]:
            self.assertIn(entry["fact_id"], fact_ids)
            self.assertIn(entry["evidence"]["url"], evidence_by_fact[entry["fact_id"]])
            for dotted in entry["tests"]:
                module_name, class_name, method_name = dotted.rsplit(".", 2)
                cls = getattr(importlib.import_module(module_name), class_name)
                self.assertTrue(hasattr(cls, method_name), dotted)

    def test_no_forbidden_n2_artifact_or_placeholder(self):
        forbidden_names = {"agent-first.yaml", "task-contract.yaml", "workflow.yaml", "handoff.yaml"}
        delivered = {path.name for path in ROOT.rglob("*") if path.is_file()}
        self.assertFalse(forbidden_names & delivered)
        text_files = [path for path in ROOT.rglob("*") if path.is_file() and path.suffix in {".py", ".json", ".yaml", ".md", ".toml"}]
        terms = ["TO" + "DO", "FIX" + "ME", "CHANGE" + "ME", "YOUR" + r"[_ -]?" + "TOKEN"]
        placeholder = re.compile(r"\b(" + "|".join(terms) + r")\b", re.IGNORECASE)
        for path in text_files:
            self.assertIsNone(placeholder.search(path.read_text(encoding="utf-8")), str(path))

    def test_no_secret_material(self):
        token_patterns = [
            re.compile(r"(?i)(tiny_api_token|\"token\"|'token')\s*[:=]\s*[\"'][A-Za-z0-9_-]{12,}[\"']"),
            re.compile(r"(?i)authorization\s*:\s*bearer\s+[A-Za-z0-9._-]+"),
        ]
        for path in ROOT.rglob("*"):
            if not path.is_file() or path.name == "MANIFEST.sha256" or "__pycache__" in path.parts:
                continue
            try:
                content = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for pattern in token_patterns:
                self.assertIsNone(pattern.search(content), str(path))

    def test_shared_modules_have_no_tiny_domain_literals(self):
        for name in ["transport.py", "journal.py", "envelope.py", "confirmation.py"]:
            content = (ROOT / "cli" / name).read_text(encoding="utf-8").casefold()
            for forbidden in ["pedido", "cliente", "produto", "tiny", ".php", "numeroecommerce"]:
                self.assertNotIn(forbidden, content, f"{forbidden} leaked into {name}")


if __name__ == "__main__":
    unittest.main()
