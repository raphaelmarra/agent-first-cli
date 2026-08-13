"""Run targeted safety/domain mutants in isolated package copies."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WORK_ROOT = ROOT / "tests" / ".mutation-work"
REPORT = ROOT / "tests" / "mutation-report.json"

MUTANTS = [
    ("customer_neutralization", "cli/tiny_order.py", '"atualizar_cliente": "N"', '"atualizar_cliente": "S"', "tests.test_cli.CliE2ETests.test_happy_path"),
    ("commission_neutralization", "cli/tiny_order.py", '"aliquota_comissao": 0', '"aliquota_comissao": 5', "tests.test_cli.CliE2ETests.test_happy_path"),
    ("open_status", "cli/tiny_order.py", '"situacao": "aberto",', '"situacao": "aprovado",', "tests.test_cli.CliE2ETests.test_happy_path"),
    ("single_confirmation", "cli/tiny_order.py", "if not args.yes and not confirm(preview, intent_hash):", "if False:", "tests.test_cli.CliE2ETests.test_abort_has_one_confirmation_and_zero_writes"),
    ("pagination", "cli/tiny_order.py", "if page >= pages:", "if True:", "tests.test_cli.CliE2ETests.test_happy_path"),
    ("write_ahead", "cli/tiny_order.py", 'journal.append({"kind": "send_started", "intent_hash": prepared["intent_hash"]})', 'journal.append({"kind": "send_started_removed", "intent_hash": prepared["intent_hash"]})', "tests.test_cli.CliE2ETests.test_write_ahead_precedes_success_record"),
    ("reconciliation", "cli/tiny_order.py", "if sent:", "if False and sent:", "tests.test_cli.CliE2ETests.test_timeout_after_commit_is_uncertain_then_resume_reconciles_without_duplicate"),
    ("postcondition", "cli/tiny_order.py", "if problems:", "if False and problems:", "tests.test_cli.CliE2ETests.test_postcondition_mismatch_is_error_and_never_retries"),
    ("loaded_product_price_precondition", "cli/tiny_order.py", '_decimal(snapshot.get("preco")) == _decimal(item["valor_unitario"])', "True", "tests.test_cli.CliE2ETests.test_product_registered_data_mismatch_blocks_before_write"),
]


def main() -> int:
    if WORK_ROOT.exists():
        shutil.rmtree(WORK_ROOT)
    WORK_ROOT.mkdir()
    results = []
    try:
        for name, relative, old, new, test in MUTANTS:
            destination = WORK_ROOT / name
            shutil.copytree(ROOT, destination, ignore=shutil.ignore_patterns(".mutation-work", "__pycache__", "*.pyc", "mutation-report.json"))
            target = destination / relative
            content = target.read_text(encoding="utf-8")
            occurrences = content.count(old)
            if occurrences != 1:
                results.append({"mutant": name, "killed": False, "reason": f"replacement occurrences={occurrences}"})
                continue
            target.write_text(content.replace(old, new, 1), encoding="utf-8")
            run = subprocess.run([sys.executable, "-m", "unittest", test], cwd=destination, text=True, capture_output=True, timeout=30)
            results.append({"mutant": name, "killed": run.returncode != 0, "test": test, "returncode": run.returncode})
    finally:
        shutil.rmtree(WORK_ROOT, ignore_errors=True)
    report = {"schema_version": "1.0", "mutants": results, "killed": sum(1 for row in results if row["killed"]), "total": len(results)}
    REPORT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, separators=(",", ":")))
    return 0 if report["killed"] == report["total"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
