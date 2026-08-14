#!/usr/bin/env python3
"""Validate the build-time semantic artifacts of an agent-first CLI package."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

try:
    import yaml
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError as exc:  # pragma: no cover - exercised as an environment failure
    print(
        json.dumps(
            {
                "ok": False,
                "kind": "dependency_error",
                "message": str(exc),
                "install": "python -m pip install -r scripts/requirements.txt",
            },
            ensure_ascii=False,
        )
    )
    raise SystemExit(3) from exc


OUTCOMES = {"preview", "dry_run", "ok", "aborted", "blocked", "uncertain", "error"}
WRITE_ROLES = {"pivot", "sub_pivot"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--goal", required=True, type=Path)
    parser.add_argument("--decision", required=True, type=Path)
    parser.add_argument("--source-map", required=True, dest="source_map", type=Path)
    parser.add_argument("--schema-dir", required=True, type=Path)
    parser.add_argument("--phase", choices=("design", "final"), default="final")
    return parser.parse_args()


def load_yaml(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as stream:
        return yaml.safe_load(stream)


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as stream:
        return json.load(stream)


def schema_errors(instance: Any, schema: Any, label: str) -> list[dict[str, str]]:
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors: list[dict[str, str]] = []
    for error in sorted(
        validator.iter_errors(instance),
        key=lambda item: [str(part) for part in item.path],
    ):
        location = "/".join(str(part) for part in error.absolute_path) or "$"
        errors.append({"check": f"schema.{label}", "location": location, "message": error.message})
    return errors


def duplicate_values(values: list[str]) -> list[str]:
    seen: set[str] = set()
    duplicates: set[str] = set()
    for value in values:
        if value in seen:
            duplicates.add(value)
        seen.add(value)
    return sorted(duplicates)


def cross_errors(goal: dict[str, Any], decision: dict[str, Any], source_map: dict[str, Any], phase: str) -> list[dict[str, str]]:
    errors: list[dict[str, str]] = []

    def add(check: str, message: str, location: str = "$") -> None:
        errors.append({"check": check, "location": location, "message": message})

    task_ids = {goal.get("task_id"), decision.get("task_id"), source_map.get("task_id")}
    if len(task_ids) != 1:
        add("cross.task_id", f"task_id differs across artifacts: {sorted(str(v) for v in task_ids)}")

    if goal.get("status") != "approved":
        add("gate.intent", "goal contract must be approved before design validation", "status")

    clause_ids = [item.get("id") for item in goal.get("objective", {}).get("clauses", [])]
    if duplicates := duplicate_values([value for value in clause_ids if isinstance(value, str)]):
        add("cross.goal_ids", f"duplicate goal clause IDs: {duplicates}", "objective/clauses")

    declared_goal_refs = set(decision.get("goal_clause_refs", []))
    missing_goals = sorted(set(clause_ids) - declared_goal_refs)
    extra_goals = sorted(declared_goal_refs - set(clause_ids))
    if missing_goals:
        add("coverage.goal_forward", f"goal clauses absent from decision IR: {missing_goals}", "goal_clause_refs")
    if extra_goals:
        add("coverage.goal_backward", f"unknown goal clause refs in decision IR: {extra_goals}", "goal_clause_refs")

    operations = decision.get("operations", [])
    operation_ids = [item.get("id") for item in operations]
    if duplicates := duplicate_values([value for value in operation_ids if isinstance(value, str)]):
        add("cross.operation_ids", f"duplicate operation IDs: {duplicates}", "operations")
    operation_id_set = set(operation_ids)

    decision_items = decision.get("decisions", [])
    decision_ids = [item.get("id") for item in decision_items]
    if duplicates := duplicate_values([value for value in decision_ids if isinstance(value, str)]):
        add("cross.decision_ids", f"duplicate decision IDs: {duplicates}", "decisions")
    decision_id_set = set(decision_ids)

    for index, resolver in enumerate(decision.get("resolvers", [])):
        if resolver.get("operation_id") not in operation_id_set:
            add("cross.resolver_operation", f"unresolved operation_id: {resolver.get('operation_id')}", f"resolvers/{index}/operation_id")

    states = set(decision.get("workflow", {}).get("states", []))
    for index, transition in enumerate(decision.get("workflow", {}).get("transitions", [])):
        if transition.get("from") not in states or transition.get("to") not in states:
            add("cross.workflow_state", "transition references undeclared state", f"workflow/transitions/{index}")
        guard_id = transition.get("guard_decision_id")
        if guard_id not in decision_id_set:
            add("cross.workflow_guard", f"unresolved guard decision: {guard_id}", f"workflow/transitions/{index}/guard_decision_id")

    transactions = decision.get("transactions", [])
    transaction_operations = [item.get("operation_id") for item in transactions]
    if duplicates := duplicate_values([value for value in transaction_operations if isinstance(value, str)]):
        add("cross.transaction_operation", f"more than one transaction contract for operation: {duplicates}", "transactions")
    for index, transaction in enumerate(transactions):
        if transaction.get("operation_id") not in operation_id_set:
            add("cross.transaction_operation", f"unresolved operation_id: {transaction.get('operation_id')}", f"transactions/{index}/operation_id")

    write_operations = {item.get("id") for item in operations if item.get("role") in WRITE_ROLES}
    transaction_set = set(transaction_operations)
    if missing_transactions := sorted(write_operations - transaction_set):
        add("coverage.write_transaction", f"writes without transaction contract: {missing_transactions}", "transactions")
    if decision.get("risk_profile") != "read_only" and not write_operations:
        add("gate.risk_profile", "write-capable risk profile has no pivot or sub_pivot", "risk_profile")
    if decision.get("risk_profile") == "read_only" and (write_operations or transactions):
        add("gate.risk_profile", "read_only profile contains write operation or transaction", "risk_profile")

    if not {"ok", "blocked", "error"}.issubset(set(decision.get("outcomes", []))):
        add("coverage.outcomes", "outcomes must include ok, blocked and error", "outcomes")
    unknown_outcomes = sorted(set(decision.get("outcomes", [])) - OUTCOMES)
    if unknown_outcomes:
        add("cross.outcomes", f"unknown outcomes: {unknown_outcomes}", "outcomes")

    blocking_gaps = [item.get("id") for item in goal.get("gaps", []) + decision.get("gaps", []) if item.get("blocking")]
    if blocking_gaps:
        add("gate.blocking_gaps", f"blocking gaps remain: {blocking_gaps}")

    entries = source_map.get("entries", [])
    mapped_ids = [item.get("decision_id") for item in entries]
    if duplicates := duplicate_values([value for value in mapped_ids if isinstance(value, str)]):
        add("cross.source_map_ids", f"duplicate source-map decision entries: {duplicates}", "entries")
    missing_decisions = sorted(decision_id_set - set(mapped_ids))
    extra_decisions = sorted(set(mapped_ids) - decision_id_set)
    if missing_decisions:
        add("coverage.decision_forward", f"decisions absent from source map: {missing_decisions}", "entries")
    if extra_decisions:
        add("coverage.decision_backward", f"unknown decisions in source map: {extra_decisions}", "entries")

    for index, entry in enumerate(entries):
        invalid_goal_refs = sorted(set(entry.get("goal_clause_refs", [])) - set(clause_ids))
        if invalid_goal_refs:
            add("cross.source_map_goal", f"unknown goal refs: {invalid_goal_refs}", f"entries/{index}/goal_clause_refs")
        if phase == "final" and not entry.get("code_locations"):
            add("coverage.code", "final source-map entry needs at least one code location", f"entries/{index}/code_locations")

    return errors


def main() -> int:
    args = parse_args()
    artifact_paths = {"goal": args.goal, "decision": args.decision, "source_map": args.source_map}
    schema_paths = {
        "goal": args.schema_dir / "goal-contract.schema.json",
        "decision": args.schema_dir / "decision-ir.schema.json",
        "source_map": args.schema_dir / "source-map.schema.json",
    }

    try:
        artifacts = {name: load_yaml(path) for name, path in artifact_paths.items()}
        schemas = {name: load_json(path) for name, path in schema_paths.items()}
    except (OSError, ValueError, yaml.YAMLError, json.JSONDecodeError) as exc:
        print(json.dumps({"ok": False, "kind": "parse_error", "message": str(exc)}, ensure_ascii=False))
        return 2

    errors: list[dict[str, str]] = []
    for name in ("goal", "decision", "source_map"):
        errors.extend(schema_errors(artifacts[name], schemas[name], name))

    if not errors:
        errors.extend(cross_errors(artifacts["goal"], artifacts["decision"], artifacts["source_map"], args.phase))

    result = {
        "ok": not errors,
        "kind": "valid" if not errors else "validation_error",
        "phase": args.phase,
        "errors": errors,
        "counts": {
            "goal_clauses": len(artifacts.get("goal", {}).get("objective", {}).get("clauses", [])),
            "operations": len(artifacts.get("decision", {}).get("operations", [])),
            "decisions": len(artifacts.get("decision", {}).get("decisions", [])),
            "source_map_entries": len(artifacts.get("source_map", {}).get("entries", [])),
        },
    }
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0 if result["ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
