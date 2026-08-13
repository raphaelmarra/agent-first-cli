from __future__ import annotations

import copy
import json
import os
import shutil
import subprocess
import sys
import unittest
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

from tests.mock_server import MockTinyServer
from tests.schema_check import validate


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures" / "pedido.json"
ENVELOPE_SCHEMA = json.loads((ROOT / "schemas" / "envelope.schema.json").read_text(encoding="utf-8"))


class WorkDir:
    def __init__(self, label: str):
        self.path = ROOT / "tests" / f".work-{label}-{uuid.uuid4().hex}"

    def __enter__(self):
        self.path.mkdir(parents=True)
        return self.path

    def __exit__(self, *_exc):
        shutil.rmtree(self.path, ignore_errors=True)


def run_cli(base_url: str, state_dir: Path, *, yes: bool = True, dry_run: bool = False,
            resume: str | None = None, stdin: str | None = None, input_path: Path | None = FIXTURE,
            extra_env: dict[str, str] | None = None) -> tuple[subprocess.CompletedProcess[str], dict]:
    command = [sys.executable, "-m", "cli", "cadastrar-pedido", "--json", "--base-url", base_url, "--state-dir", str(state_dir)]
    if resume:
        command += ["--resume", resume]
    elif input_path is not None:
        command += ["--input", str(input_path)]
    if yes:
        command.append("--yes")
    if dry_run:
        command.append("--dry-run")
    env = os.environ.copy()
    env["TINY_API_TOKEN"] = "x"
    env["PYTHONPATH"] = str(ROOT)
    if extra_env:
        env.update(extra_env)
    result = subprocess.run(command, cwd=ROOT, env=env, input=stdin, text=True, capture_output=True, timeout=12)
    lines = [line for line in result.stdout.splitlines() if line.strip()]
    if len(lines) != 1:
        raise AssertionError(f"stdout must contain one JSON line; got {result.stdout!r}; stderr={result.stderr!r}")
    envelope = json.loads(lines[0])
    validate(envelope, ENVELOPE_SCHEMA)
    if '"token":"x"' in result.stdout or '"token":"x"' in result.stderr:
        raise AssertionError("secret leaked to process output")
    return result, envelope


class CliE2ETests(unittest.TestCase):
    maxDiff = None

    def test_happy_path(self):
        with MockTinyServer() as server, WorkDir("happy") as work:
            before = server.state.snapshot()
            result, envelope = run_cli(server.api_root, work)
            after = server.state.snapshot()
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(envelope["outcome"], "ok")
            self.assertEqual(result.stderr.count('"intent_preview"'), 1)
            self.assertEqual(envelope["data"]["id"], 9001)
            self.assertEqual(after["write_count"], 1)
            self.assertEqual(after["contacts"], before["contacts"])
            self.assertEqual(after["products"], before["products"])
            self.assertEqual(after["stock_launches"], before["stock_launches"])
            self.assertEqual(after["account_launches"], before["account_launches"])
            self.assertEqual(len(after["orders"]), 1)
            written = json.loads(next(call["form"]["pedido"] for call in server.state.calls if call["path"].endswith("pedido.incluir.php")))
            expected = json.loads((ROOT / "fixtures" / "expected-write.json").read_text(encoding="utf-8"))
            self.assertEqual(written, expected)
            contact_pages = [call["form"]["pagina"] for call in server.state.calls if call["path"].endswith("contatos.pesquisa.php")]
            product_pages = [call["form"]["pagina"] for call in server.state.calls if call["path"].endswith("produtos.pesquisa.php")]
            self.assertEqual(contact_pages, ["1", "2"])
            self.assertEqual(product_pages, ["1", "2"])
            all_files = "".join(path.read_text(encoding="utf-8") for path in work.rglob("*") if path.is_file())
            self.assertNotIn('"token":"x"', all_files)

    def test_write_ahead_precedes_success_record(self):
        with MockTinyServer() as server, WorkDir("write-ahead") as work:
            result, envelope = run_cli(server.api_root, work)
            self.assertEqual(result.returncode, 0)
            events_path = next(work.glob("*/events.jsonl"))
            kinds = [json.loads(line)["kind"] for line in events_path.read_text(encoding="utf-8").splitlines()]
            self.assertEqual(kinds, ["prepared", "send_started", "response_received", "completed"])

    def test_mock_control_proves_omitted_customer_neutralization_is_dangerous(self):
        with MockTinyServer() as server:
            existing = next(row for row in server.state.contacts if row["id"] == 11)
            existing.update({"nome": "Valor distinguivel", "email": "before@example.test", "endereco": "Antes, 1"})
            payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
            payload["situacao"] = "aberto"
            payload["itens"] = [{"item": item} for item in payload["itens"]]
            data = urllib.parse.urlencode({"token": "x", "formato": "JSON", "pedido": json.dumps({"pedido": payload})}).encode()
            with urllib.request.urlopen(server.api_root + "/pedido.incluir.php", data=data, timeout=2) as response:
                self.assertEqual(response.status, 200)
            changed = next(row for row in server.state.contacts if row["id"] == 11)
            self.assertEqual(changed["nome"], "Nome usado no pedido")
            self.assertEqual(changed["email"], "pedido@example.test")

    def test_customer_registered_data_mismatch_blocks_before_write(self):
        with MockTinyServer() as server, WorkDir("customer-data-mismatch") as work:
            next(row for row in server.state.contacts if row["id"] == 11)["email"] = "registered@example.test"
            result, envelope = run_cli(server.api_root, work)
            self.assertEqual(result.returncode, 3)
            self.assertEqual(envelope["gaps"][0]["id"], "CUSTOMER_DATA_MISMATCH")
            self.assertEqual(server.state.write_count, 0)

    def test_product_registered_data_mismatch_blocks_before_write(self):
        with MockTinyServer() as server, WorkDir("product-data-mismatch") as work:
            next(row for row in server.state.products if row["id"] == 21)["preco"] = "9.00"
            result, envelope = run_cli(server.api_root, work)
            self.assertEqual(result.returncode, 3)
            self.assertEqual(envelope["gaps"][0]["id"], "PRODUCT_DATA_MISMATCH")
            self.assertEqual(server.state.write_count, 0)

    def test_dry_run_has_zero_writes(self):
        with MockTinyServer() as server, WorkDir("dry") as work:
            result, envelope = run_cli(server.api_root, work, dry_run=True)
            self.assertEqual(result.returncode, 0)
            self.assertEqual(envelope["outcome"], "dry_run")
            self.assertEqual(envelope["writes"], 0)
            self.assertEqual(server.state.write_count, 0)
            self.assertFalse(any(call["path"].endswith("pedido.incluir.php") for call in server.state.calls))

    def test_abort_has_one_confirmation_and_zero_writes(self):
        with MockTinyServer() as server, WorkDir("abort") as work:
            result, envelope = run_cli(server.api_root, work, yes=False, stdin="n\n")
            self.assertEqual(result.returncode, 2)
            self.assertEqual(envelope["outcome"], "aborted")
            self.assertEqual(result.stderr.count("Confirm write [y/N]:"), 1)
            self.assertEqual(server.state.write_count, 0)

    def test_interactive_yes_confirms_exactly_once_immediately_before_write(self):
        with MockTinyServer() as server, WorkDir("confirm") as work:
            result, envelope = run_cli(server.api_root, work, yes=False, stdin="y\n")
            self.assertEqual(result.returncode, 0)
            self.assertEqual(envelope["outcome"], "ok")
            self.assertEqual(result.stderr.count("Confirm write [y/N]:"), 1)
            include_index = next(i for i, call in enumerate(server.state.calls) if call["path"].endswith("pedido.incluir.php"))
            self.assertTrue(all(not call["path"].endswith("pedido.incluir.php") for call in server.state.calls[:include_index]))
            self.assertEqual(server.state.write_count, 1)

    def test_customer_empty_blocks_before_write(self):
        with MockTinyServer() as server, WorkDir("customer-empty") as work:
            server.state.contacts = [server.state.contacts[0]]
            result, envelope = run_cli(server.api_root, work)
            self.assertEqual(result.returncode, 3)
            self.assertEqual(envelope["outcome"], "blocked")
            self.assertEqual(envelope["gaps"][0]["id"], "CUSTOMER_NOT_FOUND")
            self.assertEqual(server.state.write_count, 0)

    def test_customer_ambiguous_blocks_before_write(self):
        with MockTinyServer() as server, WorkDir("customer-ambiguous") as work:
            duplicate = copy.deepcopy(server.state.contacts[1])
            duplicate["id"] = 12
            server.state.contacts.append(duplicate)
            result, envelope = run_cli(server.api_root, work)
            self.assertEqual(result.returncode, 3)
            self.assertEqual(envelope["outcome"], "blocked")
            self.assertEqual(envelope["gaps"][0]["id"], "CUSTOMER_AMBIGUOUS")
            self.assertEqual(server.state.write_count, 0)

    def test_product_empty_and_ambiguous_block_before_write(self):
        with MockTinyServer() as server, WorkDir("product-empty") as work:
            server.state.products = [server.state.products[0]]
            _, envelope = run_cli(server.api_root, work)
            self.assertEqual(envelope["gaps"][0]["id"], "PRODUCT_NOT_FOUND")
            self.assertEqual(server.state.write_count, 0)
        with MockTinyServer() as server, WorkDir("product-ambiguous") as work:
            duplicate = copy.deepcopy(server.state.products[1])
            duplicate["id"] = 22
            server.state.products.append(duplicate)
            _, envelope = run_cli(server.api_root, work)
            self.assertEqual(envelope["gaps"][0]["id"], "PRODUCT_AMBIGUOUS")
            self.assertEqual(server.state.write_count, 0)

    def test_resolver_api_error_is_structured(self):
        with MockTinyServer() as server, WorkDir("resolver-error") as work:
            server.state.mode = "contacts_error"
            result, envelope = run_cli(server.api_root, work)
            self.assertEqual(result.returncode, 4)
            self.assertEqual(envelope["outcome"], "error")
            self.assertEqual(envelope["error"]["channel"], "api")
            self.assertEqual(envelope["error"]["code"], "TINY_6")
            self.assertTrue(envelope["error"]["retryable"])
            self.assertEqual(server.state.write_count, 0)

    def test_existing_order_blocks_duplicate(self):
        with MockTinyServer() as server, WorkDir("duplicate") as work:
            server.state.orders.append({
                "id": 8000, "numero": 8000, "numero_ecommerce": "BENCH-ORDER-001", "situacao": "aberto",
                "total_pedido": "10.00", "cliente": {"nome": "Existing"}, "itens": []
            })
            result, envelope = run_cli(server.api_root, work)
            self.assertEqual(result.returncode, 3)
            self.assertEqual(envelope["gaps"][0]["id"], "ORDER_ALREADY_EXISTS")
            self.assertEqual(server.state.write_count, 0)

    def test_input_validation_and_missing_token_happen_before_io(self):
        with MockTinyServer() as server, WorkDir("input") as work:
            bad = work / "bad.json"
            bad.write_text("{}", encoding="utf-8")
            result, envelope = run_cli(server.api_root, work / "state", input_path=bad)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(envelope["error"]["channel"], "input")
            self.assertEqual(server.state.calls, [])
            env = os.environ.copy()
            env.pop("TINY_API_TOKEN", None)
            env["PYTHONPATH"] = str(ROOT)
            command = [sys.executable, "-m", "cli", "cadastrar-pedido", "--input", str(FIXTURE), "--json", "--yes", "--base-url", server.api_root, "--state-dir", str(work / "state2")]
            missing = subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True, timeout=5)
            missing_envelope = json.loads(missing.stdout)
            validate(missing_envelope, ENVELOPE_SCHEMA)
            self.assertEqual(missing_envelope["error"]["code"], "MISSING_TOKEN")
            self.assertEqual(server.state.calls, [])

    def test_timeout_before_send_has_zero_writes_and_prepared_resume_can_send(self):
        with MockTinyServer() as server, WorkDir("timeout-before") as work:
            result, envelope = run_cli(server.api_root, work, extra_env={"CLI_TEST_FAULT": "timeout_before_send"})
            self.assertEqual(result.returncode, 4)
            self.assertEqual(envelope["outcome"], "error")
            self.assertEqual(envelope["error"]["code"], "TIMEOUT_BEFORE_SEND")
            self.assertEqual(server.state.write_count, 0)
            resumed, output = run_cli(server.api_root, work, resume=envelope["run_id"])
            self.assertEqual(resumed.returncode, 0)
            self.assertEqual(output["outcome"], "ok")
            self.assertEqual(server.state.write_count, 1)

    def test_exclusive_lock_blocks_concurrent_resume(self):
        from cli.journal import RunJournal

        with MockTinyServer() as server, WorkDir("exclusive-lock") as work:
            _, prepared = run_cli(server.api_root, work, extra_env={"CLI_TEST_FAULT": "timeout_before_send"})
            with RunJournal(str(work), prepared["run_id"]):
                result, envelope = run_cli(server.api_root, work, resume=prepared["run_id"])
                self.assertEqual(result.returncode, 3)
                self.assertEqual(envelope["gaps"][0]["id"], "RUN_LOCKED")
                self.assertEqual(server.state.write_count, 0)
            resumed, envelope = run_cli(server.api_root, work, resume=prepared["run_id"])
            self.assertEqual(resumed.returncode, 0)
            self.assertEqual(envelope["outcome"], "ok")
            self.assertEqual(server.state.write_count, 1)

    def test_timeout_after_commit_is_uncertain_then_resume_reconciles_without_duplicate(self):
        with MockTinyServer() as server, WorkDir("timeout-after") as work:
            server.state.mode = "timeout_after_commit"
            result, envelope = run_cli(server.api_root, work, extra_env={"CLI_HTTP_TIMEOUT": "0.15"})
            self.assertEqual(result.returncode, 5)
            self.assertEqual(envelope["outcome"], "uncertain")
            self.assertEqual(server.state.write_count, 1)
            server.state.mode = "normal"
            resumed, output = run_cli(server.api_root, work, resume=envelope["run_id"])
            self.assertEqual(resumed.returncode, 0)
            self.assertEqual(output["outcome"], "ok")
            self.assertTrue(output["data"]["reconciled"])
            self.assertEqual(server.state.write_count, 1)

    def test_crash_after_response_resumes_without_duplicate(self):
        with MockTinyServer() as server, WorkDir("crash") as work:
            result, envelope = run_cli(server.api_root, work, extra_env={"CLI_TEST_FAULT": "crash_after_response"})
            self.assertEqual(result.returncode, 86)
            self.assertEqual(envelope["outcome"], "uncertain")
            self.assertEqual(server.state.write_count, 1)
            resumed, output = run_cli(server.api_root, work, resume=envelope["run_id"])
            self.assertEqual(resumed.returncode, 0)
            self.assertEqual(output["outcome"], "ok")
            self.assertEqual(server.state.write_count, 1)

    def test_hard_crash_after_prepared_reclaims_stale_lock_and_resumes_once(self):
        with MockTinyServer() as server, WorkDir("hard-crash-prepared") as work:
            command = [sys.executable, "-m", "cli", "cadastrar-pedido", "--input", str(FIXTURE), "--json", "--yes",
                       "--base-url", server.api_root, "--state-dir", str(work)]
            env = os.environ.copy()
            env.update({"TINY_API_TOKEN": "x", "PYTHONPATH": str(ROOT), "CLI_TEST_FAULT": "crash_after_prepared"})
            crashed = subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True, timeout=8)
            self.assertEqual(crashed.returncode, 87)
            self.assertEqual(crashed.stdout, "")
            run_dirs = [path for path in work.iterdir() if path.is_dir()]
            self.assertEqual(len(run_dirs), 1)
            self.assertTrue((run_dirs[0] / ".lock").exists())
            self.assertEqual(server.state.write_count, 0)
            resumed, envelope = run_cli(server.api_root, work, resume=run_dirs[0].name)
            self.assertEqual(resumed.returncode, 0)
            self.assertEqual(envelope["outcome"], "ok")
            self.assertEqual(server.state.write_count, 1)
            self.assertTrue((run_dirs[0] / ".lock").exists())

    def test_resume_fingerprint_mismatch_blocks_before_io(self):
        with MockTinyServer() as server, WorkDir("fingerprint") as work:
            server.state.mode = "timeout_after_commit"
            _, envelope = run_cli(server.api_root, work, extra_env={"CLI_HTTP_TIMEOUT": "0.15"})
            call_count = len(server.state.calls)
            server.state.mode = "normal"
            result, output = run_cli(server.api_root + "-different", work, resume=envelope["run_id"])
            self.assertEqual(result.returncode, 3)
            self.assertEqual(output["gaps"][0]["id"], "RESUME_FINGERPRINT_MISMATCH")
            self.assertEqual(len(server.state.calls), call_count)
            self.assertEqual(server.state.write_count, 1)

    def test_postcondition_mismatch_is_error_and_never_retries(self):
        with MockTinyServer() as server, WorkDir("postcondition") as work:
            server.state.mode = "malformed_readback"
            result, envelope = run_cli(server.api_root, work)
            self.assertEqual(result.returncode, 6)
            self.assertEqual(envelope["error"]["channel"], "postcondition")
            self.assertEqual(envelope["error"]["code"], "POSTCONDITION_MISMATCH")
            self.assertEqual(server.state.write_count, 1)

    def test_documented_error_classification(self):
        from cli.tiny_order import classify_api_error

        all_codes = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 20, 21, 22, 23, 30, 31, 32, 33, 34, 35, 99]
        for code in all_codes:
            detail = classify_api_error(code, "documented error")
            self.assertEqual(detail["code"], f"TINY_{code}")
            self.assertIn("retryable", detail)
            self.assertTrue(detail["suggestion"])
        for code in [6, 11, 35, 99]:
            self.assertTrue(classify_api_error(code, "x")["retryable"])
        for code in [1, 2, 3, 4, 5, 7, 8, 9, 10, 20, 21, 22, 23, 30, 31, 32, 33, 34]:
            self.assertFalse(classify_api_error(code, "x")["retryable"])

    def test_official_live_host_blocks_every_material_gap_before_io(self):
        with WorkDir("live-gap") as work:
            result, envelope = run_cli("https://api.tiny.com.br/api2", work)
            self.assertEqual(result.returncode, 3)
            self.assertEqual(envelope["outcome"], "blocked")
            self.assertEqual({gap["id"] for gap in envelope["gaps"]}, {
                "G-IDEMPOTENCY", "G-ORDER-ECOMMERCE-UNIQUENESS", "G-INCLUDE-ATOMICITY",
            })
            self.assertEqual(envelope["writes"], 0)
            self.assertEqual(list(work.iterdir()), [])

    def test_non_loopback_proxy_cannot_bypass_live_gap_block(self):
        with WorkDir("live-proxy-gap") as work:
            result, envelope = run_cli("https://proxy.example.test/tiny/api2", work)
            self.assertEqual(result.returncode, 3)
            self.assertEqual(envelope["outcome"], "blocked")
            self.assertEqual(envelope["writes"], 0)
            self.assertEqual(list(work.iterdir()), [])

    def test_stdin_input_is_supported(self):
        with MockTinyServer() as server, WorkDir("stdin") as work:
            result, envelope = run_cli(server.api_root, work, input_path=Path("-"), stdin=FIXTURE.read_text(encoding="utf-8"))
            self.assertEqual(result.returncode, 0)
            self.assertEqual(envelope["outcome"], "ok")
            self.assertEqual(server.state.write_count, 1)


if __name__ == "__main__":
    unittest.main()
