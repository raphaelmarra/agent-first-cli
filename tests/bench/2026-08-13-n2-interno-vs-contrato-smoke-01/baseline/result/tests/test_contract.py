from __future__ import annotations

import json
import unittest
from pathlib import Path

from cli.contract import (
    ContractError,
    canonical_json,
    dump_yaml,
    load_contract,
    load_yaml,
    validate_contract,
    validate_json_schema_instance,
)


ROOT = Path(__file__).resolve().parents[1]


class ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.contract_path = ROOT / "contracts" / "agent-first.yaml"
        cls.schema_path = ROOT / "contracts" / "agent-first.schema.json"
        cls.contract = load_contract(cls.contract_path)
        cls.schema = json.loads(cls.schema_path.read_text(encoding="utf-8"))

    def test_contract_parses_and_validates(self) -> None:
        validate_json_schema_instance(self.contract, self.schema)
        report = validate_contract(self.contract)
        self.assertEqual(report["errors"], [])
        self.assertGreater(report["id_count"], 50)
        self.assertGreater(report["resolved_ref_count"], 100)

    def test_yaml_round_trip_has_no_semantic_loss(self) -> None:
        rendered = dump_yaml(self.contract)
        reparsed = load_yaml(rendered)
        self.assertEqual(canonical_json(self.contract), canonical_json(reparsed))

    def test_schema_is_draft_2020_12_and_closes_all_object_shapes(self) -> None:
        self.assertEqual(self.schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        for name, definition in self.schema["$defs"].items():
            if definition.get("type") == "object":
                self.assertIs(definition.get("additionalProperties"), False, name)

    def test_duplicate_id_is_rejected(self) -> None:
        mutated = json.loads(json.dumps(self.contract))
        mutated["sources"][1]["id"] = mutated["sources"][0]["id"]
        with self.assertRaises(ContractError):
            validate_contract(mutated)

    def test_unresolved_reference_is_rejected(self) -> None:
        mutated = json.loads(json.dumps(self.contract))
        mutated["workflow"]["pivot"]["step_ref"] = "step-does-not-exist"
        with self.assertRaises(ContractError):
            validate_contract(mutated)

    def test_required_set_equalities(self) -> None:
        coverage = self.contract["validation"]["coverage"]
        self.assertEqual(set(coverage["task_needs"]), set(coverage["modeled_or_gapped_task_needs"]))
        self.assertEqual(set(coverage["documented_error_signals"]), set(coverage["modeled_error_signals"]))
        self.assertEqual(
            set(coverage["documented_default_effect_refs"]),
            set(coverage["modeled_default_effect_refs"]),
        )
        self.assertEqual(
            set(coverage["pagination_contract_refs"]),
            set(coverage["complete_or_gapped_pagination_refs"]),
        )
        saturation = self.contract["validation"]["saturation"]
        excluded = {row["ref"] for row in saturation["justified_exclusions"]}
        self.assertEqual(
            set(saturation["discovered_relevant_refs"]),
            set(saturation["inspected_refs"]).union(excluded),
        )
        self.assertEqual(set(saturation["relevant_source_refs"]), set(saturation["pass_1_source_refs"]))
        self.assertEqual(set(saturation["relevant_source_refs"]), set(saturation["pass_2_source_refs"]))
        self.assertEqual(saturation["pass_1_material_changes"], 0)
        self.assertEqual(saturation["pass_2_material_changes"], 0)

    def test_engine_contains_no_api_paths_or_business_input_paths(self) -> None:
        production = "\n".join(
            path.read_text(encoding="utf-8")
            for path in (ROOT / "cli").glob("*.py")
        )
        forbidden_exact_literals = {
            op["invocation"]["path"] for op in self.contract["api_model"]["operations"]
        }
        forbidden_exact_literals.add(self.contract["task"]["command"])
        forbidden_exact_literals.update(
            binding["from_ref"]
            for binding in self.contract["runtime_types"]["bindings"]
            if isinstance(binding["from_ref"], str) and binding["from_ref"].startswith("input.")
        )
        forbidden_exact_literals.update(
            field["path"]
            for operation in self.contract["api_model"]["operations"]
            for side in (operation["request"]["fields"], operation["response"]["fields"])
            for field in side
            if "." in field["path"] or "[*]" in field["path"]
        )
        forbidden_exact_literals.update(
            value
            for operation in self.contract["api_model"]["operations"]
            for field in operation["request"]["fields"]
            if field["vocabulary"]["status"] == "closed"
            for value in field["vocabulary"]["values"]
            if isinstance(value, str)
        )
        for literal in forbidden_exact_literals:
            self.assertNotIn(f'"{literal}"', production, literal)
            self.assertNotIn(f"'{literal}'", production, literal)


if __name__ == "__main__":
    unittest.main()
