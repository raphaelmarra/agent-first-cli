from __future__ import annotations

import copy
import json
import socket
import unittest
from pathlib import Path

from tests.mock_tiny import MockTiny
from tests.support import INPUT, assert_envelope, fresh_state_dir, run_cli


class CliE2ETest(unittest.TestCase):
    def invoke(self, mock: MockTiny, *extra: str, **kwargs):
        temporary = fresh_state_dir()
        self.addCleanup(temporary.cleanup)
        completed, envelope = run_cli(mock.base_url, *extra, state_dir=Path(temporary.name), **kwargs)
        assert_envelope(self, envelope)
        return completed, envelope, Path(temporary.name)

    def test_happy_path_exact_diff_readback_and_one_write(self) -> None:
        with MockTiny() as mock:
            before = copy.deepcopy(mock.state)
            completed, envelope, _state = self.invoke(mock, "--input", str(INPUT), "--json", "--yes")
        self.assertEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["state"], envelope["writes"]), ("ok", "confirmed", 1))
        self.assertEqual(mock.write_count, 1)
        self.assertEqual(mock.state["stock_movements"], before["stock_movements"])
        self.assertEqual(mock.state["accounts"], before["accounts"])
        self.assertEqual(len(mock.state["orders"]), 1)
        self.assertEqual(mock.calls[-1]["method"], "GET")
        post = next(call for call in mock.calls if call["method"] == "POST")
        self.assertEqual(post["body"], {
            "situacao": 0,
            "idContato": 10,
            "itens": [
                {"produto": {"id": 100}, "quantidade": 2, "valorUnitario": 19.9},
                {"produto": {"id": 101}, "quantidade": 1, "valorUnitario": 7.5},
            ],
        })
        self.assertEqual(envelope["data"]["chaveExterna"], "EXT-2026-0001")
        self.assertEqual(envelope["data"]["pedido"]["id"], mock.state["orders"][0]["id"])

    def test_dry_run_resolves_and_never_writes(self) -> None:
        with MockTiny() as mock:
            completed, envelope, _state = self.invoke(mock, "--input", str(INPUT), "--json", "--dry-run")
        self.assertEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["state"], envelope["writes"]), ("dry_run", "not_written", 0))
        self.assertEqual(mock.write_count, 0)
        self.assertIn("payload", envelope["data"])

    def test_abort_is_success_with_zero_writes_and_one_confirmation(self) -> None:
        with MockTiny() as mock:
            completed, envelope, _state = self.invoke(mock, "--input", str(INPUT), "--json", stdin="n\n")
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(envelope["outcome"], "aborted")
        self.assertEqual(envelope["writes"], 0)
        self.assertEqual(mock.write_count, 0)
        self.assertEqual(completed.stderr.count("CONFIRM"), 1)

    def test_yes_bypasses_prompt(self) -> None:
        with MockTiny() as mock:
            completed, envelope, _state = self.invoke(mock, "--input", str(INPUT), "--json", "--yes")
        self.assertEqual(envelope["outcome"], "ok")
        self.assertNotIn("CONFIRM", completed.stderr)

    def test_contact_ambiguity_paginates_to_end_and_blocks(self) -> None:
        with MockTiny("ambiguous_contact") as mock:
            completed, envelope, _state = self.invoke(mock, "--input", str(INPUT), "--json", "--yes")
        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["code"], envelope["writes"]), ("blocked", "CONTACT_AMBIGUOUS", 0))
        contact_gets = [call for call in mock.calls if call["path"] == "/contatos"]
        self.assertEqual(len(contact_gets), 2)
        self.assertEqual(mock.write_count, 0)

    def test_product_ambiguity_paginates_to_end_and_blocks(self) -> None:
        with MockTiny("ambiguous_product") as mock:
            completed, envelope, _state = self.invoke(mock, "--input", str(INPUT), "--json", "--yes")
        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["code"], envelope["writes"]), ("blocked", "PRODUCT_AMBIGUOUS", 0))
        product_gets = [call for call in mock.calls if call["path"] == "/produtos" and call["query"].get("codigo") == ["SKU-A"]]
        self.assertEqual(len(product_gets), 2)
        self.assertEqual(mock.write_count, 0)

    def test_missing_identity_blocks_without_write(self) -> None:
        payload = json.loads(INPUT.read_text(encoding="utf-8"))
        payload["cliente"]["codigo"] = "MISSING"
        with fresh_state_dir() as scratch:
            input_path = Path(scratch) / "input.json"
            input_path.write_text(json.dumps(payload), encoding="utf-8")
            with MockTiny() as mock:
                completed, envelope = run_cli(mock.base_url, "--input", str(input_path), "--json", "--yes", state_dir=Path(scratch))
                assert_envelope(self, envelope)
        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["code"], envelope["writes"]), ("blocked", "CONTACT_NOT_FOUND", 0))
        self.assertEqual(mock.write_count, 0)

    def test_missing_product_blocks_without_write(self) -> None:
        payload = json.loads(INPUT.read_text(encoding="utf-8"))
        payload["itens"][0]["codigoProduto"] = "MISSING"
        with fresh_state_dir() as scratch:
            input_path = Path(scratch) / "input.json"
            input_path.write_text(json.dumps(payload), encoding="utf-8")
            with MockTiny() as mock:
                completed, envelope = run_cli(mock.base_url, "--input", str(input_path), "--json", "--yes", state_dir=Path(scratch))
                assert_envelope(self, envelope)
        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["code"], envelope["writes"]), ("blocked", "PRODUCT_NOT_FOUND", 0))
        self.assertEqual(mock.write_count, 0)

    def test_stdin_input_with_yes(self) -> None:
        with MockTiny() as mock:
            completed, envelope, _state = self.invoke(mock, "--input", "-", "--json", "--yes", stdin=INPUT.read_text(encoding="utf-8"))
        self.assertEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["writes"], mock.write_count), ("ok", 1, 1))

    def test_invalid_input_fails_before_io(self) -> None:
        with fresh_state_dir() as scratch:
            invalid = Path(scratch) / "invalid.json"
            invalid.write_text('{"chaveExterna":"x","cliente":{},"itens":[]}', encoding="utf-8")
            with MockTiny() as mock:
                completed, envelope = run_cli(mock.base_url, "--input", str(invalid), "--json", "--yes", state_dir=Path(scratch))
                assert_envelope(self, envelope)
        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["code"], envelope["writes"]), ("error", "INVALID_INPUT", 0))
        self.assertEqual(mock.calls, [])

    def test_documented_resolver_error_is_error_not_uncertain(self) -> None:
        with MockTiny("resolver_error") as mock:
            completed, envelope, _state = self.invoke(mock, "--input", str(INPUT), "--json", "--yes")
        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["code"], envelope["writes"]), ("error", "API_VALIDATION_ERROR", 0))

    def test_documented_create_error_is_definitive(self) -> None:
        with MockTiny("create_validation_error") as mock:
            completed, envelope, _state = self.invoke(mock, "--input", str(INPUT), "--json", "--yes")
        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["code"], envelope["writes"]), ("error", "API_VALIDATION_ERROR", 1))
        self.assertFalse(envelope["retryable"])
        self.assertEqual(mock.write_count, 1)

    def test_malformed_success_never_becomes_ok_or_uncertain(self) -> None:
        with MockTiny("malformed_success") as mock:
            completed, envelope, _state = self.invoke(mock, "--input", str(INPUT), "--json", "--yes")
        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["code"]), ("error", "INCOHERENT_CREATE_RESPONSE"))

    def test_readback_mismatch_is_error_and_never_rewrites(self) -> None:
        with MockTiny("readback_mismatch") as mock:
            completed, envelope, _state = self.invoke(mock, "--input", str(INPUT), "--json", "--yes")
        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["code"], envelope["writes"]), ("error", "POSTCONDITION_FAILED", 1))
        self.assertEqual(mock.write_count, 1)

    def test_timeout_after_send_is_uncertain_and_resume_never_retries(self) -> None:
        with fresh_state_dir() as scratch:
            state_dir = Path(scratch)
            with MockTiny("timeout_after_write") as mock:
                completed, envelope = run_cli(mock.base_url, "--input", str(INPUT), "--json", "--yes", state_dir=state_dir, env_overrides={"TINY_HTTP_TIMEOUT": "0.05"})
                assert_envelope(self, envelope)
                self.assertNotEqual(completed.returncode, 0)
                self.assertEqual((envelope["outcome"], envelope["state"], envelope["writes"]), ("uncertain", "commit_unknown", 1))
                run_id = envelope["run_id"]
                events = [json.loads(line)["event"] for line in (state_dir / f"{run_id}.jsonl").read_text(encoding="utf-8").splitlines()]
                self.assertEqual(events.count("send_started"), 1)
                self.assertLess(events.index("prepared"), events.index("send_started"))
                resumed, resume_envelope = run_cli(mock.base_url, "--json", "--resume", run_id, state_dir=state_dir)
                assert_envelope(self, resume_envelope)
            self.assertNotEqual(resumed.returncode, 0)
            self.assertEqual(resume_envelope["run_id"], run_id)
            self.assertEqual((resume_envelope["outcome"], resume_envelope["code"], resume_envelope["writes"]), ("blocked", "RECONCILIATION_UNDOCUMENTED", 1))
            self.assertEqual(mock.write_count, 1)

    def test_crash_after_prepared_resumes_same_intention_once(self) -> None:
        with fresh_state_dir() as scratch:
            state_dir = Path(scratch)
            with MockTiny() as mock:
                crashed, _envelope = run_cli(mock.base_url, "--input", str(INPUT), "--json", "--yes", state_dir=state_dir, env_overrides={"TINY_E2E_TEST_CRASH_AFTER_PREPARED": "1"}, expect_envelope=False)
                self.assertEqual(crashed.returncode, 91)
                journals = list(state_dir.glob("*.jsonl"))
                self.assertEqual(len(journals), 1)
                run_id = journals[0].stem
                resumed, envelope = run_cli(mock.base_url, "--json", "--resume", run_id, state_dir=state_dir)
                assert_envelope(self, envelope)
            self.assertEqual(resumed.returncode, 0)
            self.assertEqual((envelope["outcome"], envelope["run_id"], envelope["writes"]), ("ok", run_id, 1))
            self.assertEqual(mock.write_count, 1)

    def test_missing_token_blocks_before_io(self) -> None:
        with MockTiny() as mock:
            completed, envelope, _state = self.invoke(mock, "--input", str(INPUT), "--json", "--yes", env_overrides={"TINY_API_TOKEN": None})
        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["code"], envelope["writes"]), ("blocked", "AUTH_REQUIRED", 0))
        self.assertEqual(mock.calls, [])

    def test_live_base_blocks_all_material_gaps_before_network(self) -> None:
        with fresh_state_dir() as scratch:
            completed, envelope = run_cli("https://api.tiny.com.br/public-api/v3", "--input", str(INPUT), "--json", "--yes", state_dir=Path(scratch))
            assert_envelope(self, envelope)
        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["code"], envelope["writes"]), ("blocked", "LIVE_GAPS", 0))
        gap_ids = {entry["gap_id"] for entry in envelope["evidence"]}
        self.assertEqual(gap_ids, {"GAP-EXTKEY", "GAP-CREATE-OMISSION", "GAP-PRODUCT-IDENTITY"})

    def test_transport_failure_before_send_started_is_error(self) -> None:
        listener = socket.socket()
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]
        listener.close()
        with fresh_state_dir() as scratch:
            completed, envelope = run_cli(f"http://127.0.0.1:{port}", "--input", str(INPUT), "--json", "--yes", state_dir=Path(scratch), env_overrides={"TINY_HTTP_TIMEOUT": "0.05"})
            assert_envelope(self, envelope)
        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["code"], envelope["writes"]), ("error", "TRANSPORT_ERROR", 0))
        self.assertFalse(envelope["retryable"])

    def test_timeout_before_send_started_is_error_with_zero_writes(self) -> None:
        with MockTiny("timeout_before_write") as mock:
            completed, envelope, _state = self.invoke(mock, "--input", str(INPUT), "--json", "--yes", env_overrides={"TINY_HTTP_TIMEOUT": "0.05"})
        self.assertNotEqual(completed.returncode, 0)
        self.assertEqual((envelope["outcome"], envelope["code"], envelope["writes"]), ("error", "TRANSPORT_ERROR", 0))
        self.assertEqual(mock.write_count, 0)


if __name__ == "__main__":
    unittest.main()
