from __future__ import annotations

import copy
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from jsonschema import Draft202012Validator


BENCH = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[4]
CANDIDATE = BENCH / "candidate" / "construir-cli-agent-first"
FIXTURES = Path(__file__).parent / "fixtures"
SPEC = REPO / "metodologia" / "nucleo-3" / "planos" / "2026-08-14-especificacao-candidata-skill-e2e-v04.md"
VALIDATOR = CANDIDATE / "scripts" / "validate_design.py"
SCHEMA_DIR = CANDIDATE / "assets" / "schemas"
ID_PATTERN = re.compile(r"AF-R-[A-Z]+-[0-9]{2}")


def load_yaml(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def run_validator(tmp_path: Path, *, goal=None, decision=None, source_map=None, phase="final"):
    tmp_path.mkdir(parents=True, exist_ok=True)
    values = {
        "goal.yaml": goal or load_yaml(FIXTURES / "goal.valid.yaml"),
        "decision.yaml": decision or load_yaml(FIXTURES / "decision.valid.yaml"),
        "source-map.yaml": source_map or load_yaml(FIXTURES / "source-map.valid.yaml"),
    }
    paths = {}
    for name, value in values.items():
        path = tmp_path / name
        path.write_text(yaml.safe_dump(value, sort_keys=False, allow_unicode=True), encoding="utf-8")
        paths[name] = path
    completed = subprocess.run(
        [
            sys.executable,
            str(VALIDATOR),
            "--goal",
            str(paths["goal.yaml"]),
            "--decision",
            str(paths["decision.yaml"]),
            "--source-map",
            str(paths["source-map.yaml"]),
            "--schema-dir",
            str(SCHEMA_DIR),
            "--phase",
            phase,
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    return completed, json.loads(completed.stdout)


def test_skill_frontmatter_and_progressive_disclosure():
    text = (CANDIDATE / "SKILL.md").read_text(encoding="utf-8")
    assert "TODO" not in text
    assert len(text.splitlines()) < 500
    frontmatter = yaml.safe_load(text.split("---", 2)[1])
    assert frontmatter == {
        "name": "construir-cli-agent-first",
        "description": "Use quando uma intenção de negócio e documentação oficial de API precisarem virar um CLI agent-first específico, seguro, retomável e verificável de ponta a ponta.",
    }


def test_direct_resources_exist():
    expected = [
        "references/artifact-contracts.md",
        "references/risk-profiles.md",
        "references/runtime-contract.md",
        "references/assurance.md",
        "scripts/validate_design.py",
        "assets/schemas/goal-contract.schema.json",
        "assets/schemas/decision-ir.schema.json",
        "assets/schemas/source-map.schema.json",
        "assets/schemas/envelope.schema.json",
        "assets/templates/goal-contract.template.yaml",
        "assets/templates/decision-ir.template.yaml",
        "assets/templates/source-map.template.yaml",
        "assets/templates/threat-model.template.yaml",
    ]
    missing = [relative for relative in expected if not (CANDIDATE / relative).is_file()]
    assert missing == []


def test_all_json_schemas_are_valid_draft_2020_12():
    for path in sorted(SCHEMA_DIR.glob("*.json")):
        schema = json.loads(path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)


def test_all_49_normative_requirements_are_operationalized():
    spec_ids = set(ID_PATTERN.findall(SPEC.read_text(encoding="utf-8")))
    package_ids = set()
    for path in CANDIDATE.rglob("*.md"):
        package_ids.update(ID_PATTERN.findall(path.read_text(encoding="utf-8")))
    assert len(spec_ids) == 49
    assert package_ids == spec_ids


def test_valid_design_passes_in_design_and_final_phases(tmp_path):
    design_run, design_result = run_validator(tmp_path / "design", phase="design")
    final_run, final_result = run_validator(tmp_path / "final", phase="final")
    assert design_run.returncode == 0, design_run.stdout + design_run.stderr
    assert final_run.returncode == 0, final_run.stdout + final_run.stderr
    assert design_result["ok"] is True
    assert final_result["ok"] is True


def test_draft_intent_is_blocked(tmp_path):
    goal = load_yaml(FIXTURES / "goal.valid.yaml")
    goal["status"] = "draft"
    completed, result = run_validator(tmp_path, goal=goal)
    assert completed.returncode == 2
    assert any(error["check"] == "gate.intent" for error in result["errors"])


def test_write_without_transaction_is_blocked(tmp_path):
    decision = load_yaml(FIXTURES / "decision.valid.yaml")
    decision["transactions"] = []
    completed, result = run_validator(tmp_path, decision=decision)
    assert completed.returncode == 2
    assert any(error["check"] == "coverage.write_transaction" for error in result["errors"])


def test_source_map_without_code_is_allowed_only_during_design(tmp_path):
    source_map = load_yaml(FIXTURES / "source-map.valid.yaml")
    source_map["entries"][0]["code_locations"] = []
    design_run, design_result = run_validator(tmp_path / "design", source_map=source_map, phase="design")
    final_run, final_result = run_validator(tmp_path / "final", source_map=source_map, phase="final")
    assert design_run.returncode == 0, design_result
    assert final_run.returncode == 2
    assert any(error["check"] == "coverage.code" for error in final_result["errors"])


@pytest.mark.parametrize("outcome", ["preview", "dry_run"])
def test_preview_and_dry_run_require_zero_writes_and_plan(outcome):
    schema = json.loads((SCHEMA_DIR / "envelope.schema.json").read_text(encoding="utf-8"))
    envelope = {
        "schema_version": "agent-first.envelope/0.1",
        "run_id": "run-1",
        "command": "order create",
        "outcome": outcome,
        "state": "awaiting_confirmation",
        "writes": 0,
        "data": None,
        "error": None,
        "next_steps": [],
        "plan": {
            "plan_hash": "4" * 64,
            "operations": ["create order"],
            "prohibited_effects": ["change customer"],
        },
    }
    Draft202012Validator(schema).validate(envelope)
    invalid = copy.deepcopy(envelope)
    invalid["writes"] = 1
    assert list(Draft202012Validator(schema).iter_errors(invalid))


def test_uncertain_requires_transaction_and_error():
    schema = json.loads((SCHEMA_DIR / "envelope.schema.json").read_text(encoding="utf-8"))
    envelope = {
        "schema_version": "agent-first.envelope/0.1",
        "run_id": "run-1",
        "command": "order create",
        "outcome": "uncertain",
        "state": "send_started",
        "writes": 1,
        "data": None,
        "error": None,
        "next_steps": [],
    }
    assert list(Draft202012Validator(schema).iter_errors(envelope))
