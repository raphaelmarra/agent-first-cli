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

from cli.contract import load_contract
from cli.engine import AgentFirstEngine
from cli.envelope import validate_envelope
from cli.transport import TransportFailure, UrllibTransport
from tests.mock_api import TinyMock, load_state


ROOT = Path(__file__).resolve().parents[1]
CONTRACT_PATH = ROOT / "contracts" / "agent-first.yaml"
ENVELOPE_SCHEMA = ROOT / "contracts" / "envelope.schema.json"
INPUT_PATH = ROOT / "fixtures" / "pedido.json"
ERROR_PATH = ROOT / "fixtures" / "api-error-validation.json"
TEST_STATE_ROOT = ROOT / ".test-state"


class SimulatedCrash(RuntimeError):
    pass


class FailBeforeTransport:
    def send(self, *_: object, **__: object):
        raise TransportFailure("timeout_before_send", "simulated pre-send timeout")


class FailAfterPivotTransport:
    def __init__(self, delegate: UrllibTransport, pivot_path: str):
        self.delegate = delegate
        self.pivot_path = pivot_path
        self.failed = False

    def send(self, base_url: str, invocation: dict, form: dict, timeout: float):
        response = self.delegate.send(base_url, invocation, form, timeout)
        if invocation["path"] == self.pivot_path and not self.failed:
            self.failed = True
            raise TransportFailure("timeout_after_send", "simulated response loss")
        return response


class CliTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.contract = load_contract(CONTRACT_PATH)
        cls.envelope_schema = json.loads(ENVELOPE_SCHEMA.read_text(encoding="utf-8"))
        cls.input_data = json.loads(INPUT_PATH.read_text(encoding="utf-8"))

    def setUp(self) -> None:
        TEST_STATE_ROOT.mkdir(exist_ok=True)
        self.state_dir = TEST_STATE_ROOT / uuid.uuid4().hex
        self.state_dir.mkdir()

    def tearDown(self) -> None:
        if self.state_dir.exists():
            shutil.rmtree(self.state_dir)

    def engine(self, *, contract: dict | None = None, transport: object | None = None, token: str | None = "mock-token") -> AgentFirstEngine:
        env = {} if token is None else {"TINY_API_TOKEN": token}
        return AgentFirstEngine(
            copy.deepcopy(contract if contract is not None else self.contract),
            self.envelope_schema,
            transport=transport or UrllibTransport(),
            environment=env,
        )

    def assertEnvelope(self, envelope: dict) -> None:  # noqa: N802 - unittest convention
        validate_envelope(envelope, self.envelope_schema)

    def test_happy_path_changes_only_order_and_sends_neutralization(self) -> None:
        with TinyMock() as mock:
            before = mock.snapshot()
            envelope = self.engine().run(
                input_data=self.input_data,
                base_url=mock.base_url,
                state_dir=self.state_dir,
                yes=True,
            )
            after = mock.snapshot()
        self.assertEnvelope(envelope)
        self.assertEqual(envelope["outcome"], "ok")
        self.assertEqual(after["writes"]["order_include"], 1)
        self.assertEqual(after["writes"]["contact_update"], 0)
        self.assertEqual(after["writes"]["contact_create"], 0)
        self.assertEqual(after["contacts"], before["contacts"])
        self.assertEqual(after["stock"], before["stock"])
        self.assertEqual(after["receivables"], before["receivables"])
        include = next(request for request in mock.requests if request["path"].endswith("incluir.php"))
        sent = json.loads(include["form"]["pedido"])
        self.assertEqual(sent["pedido"]["cliente"]["atualizar_cliente"], "N")
        self.assertNotIn("mock-token", json.dumps(envelope))
        journal_text = (self.state_dir / f"{envelope['run_id']}.jsonl").read_text(encoding="utf-8")
        self.assertNotIn("mock-token", journal_text)
        events = [json.loads(line)["event"] for line in journal_text.splitlines()]
        self.assertLess(events.index("write_ahead"), events.index("pivot_attempt"))

    def test_control_omission_reproduces_documented_customer_update(self) -> None:
        document = {"pedido": copy.deepcopy(self.input_data)}
        document["pedido"]["itens"] = [{"item": item} for item in document["pedido"]["itens"]]
        with TinyMock() as mock:
            body = urllib.parse.urlencode(
                {"token": "mock-token", "formato": "JSON", "pedido": json.dumps(document)}
            ).encode()
            with urllib.request.urlopen(
                urllib.request.Request(mock.base_url + "/pedido.incluir.php", data=body), timeout=2
            ) as response:
                payload = json.loads(response.read())
            after = mock.snapshot()
        self.assertEqual(payload["retorno"]["status"], "OK")
        self.assertEqual(after["writes"]["contact_update"], 1)
        self.assertEqual(after["contacts"][0]["nome"], self.input_data["cliente"]["nome"])

    def test_persisted_mutant_detects_removed_neutralization(self) -> None:
        mutated = copy.deepcopy(self.contract)
        binding = next(
            row for row in mutated["runtime_types"]["bindings"] if row["id"] == "b-neutralize-customer-update"
        )
        binding["literal"] = "S"
        with TinyMock() as mock:
            envelope = self.engine(contract=mutated).run(
                input_data=self.input_data,
                base_url=mock.base_url,
                state_dir=self.state_dir,
                yes=True,
            )
            after = mock.snapshot()
        self.assertEnvelope(envelope)
        self.assertEqual(envelope["outcome"], "error")
        self.assertEqual(envelope["error"]["code"], "SAFETY_PRECONDITION_FAILED")
        self.assertEqual(after["writes"]["order_include"], 0)

    def test_translation_validation_changes_behavior_from_contract_only(self) -> None:
        mutated = copy.deepcopy(self.contract)
        predicate = next(
            row for row in mutated["runtime_types"]["predicates"] if row["id"] == "predicate-address-max"
        )
        predicate["right_literal"] = 5
        with TinyMock() as mock:
            envelope = self.engine(contract=mutated).run(
                input_data=self.input_data,
                base_url=mock.base_url,
                state_dir=self.state_dir,
                yes=True,
            )
            state = mock.snapshot()
        self.assertEnvelope(envelope)
        self.assertEqual(envelope["error"]["code"], "INPUT_CONSTRAINT")
        self.assertEqual(state["writes"]["order_include"], 0)

    def test_resolver_follows_pagination_to_last_page(self) -> None:
        state = load_state()
        near_match = copy.deepcopy(state["contacts"][0])
        near_match["id"] = 100
        near_match["codigo"] = state["contacts"][0]["codigo"] + "-NEAR"
        state["contacts"].insert(0, near_match)
        with TinyMock(state, page_size=1) as mock:
            envelope = self.engine().run(
                input_data=self.input_data,
                base_url=mock.base_url,
                state_dir=self.state_dir,
                yes=True,
            )
            searches = [request for request in mock.requests if request["path"].endswith("pesquisa.php")]
        self.assertEnvelope(envelope)
        self.assertEqual(envelope["outcome"], "ok")
        contact_search_path = next(
            operation["invocation"]["path"]
            for operation in self.contract["api_model"]["operations"]
            if operation["id"] == self.contract["task"]["operation_refs"][0]
        )
        contact_searches = [row for row in searches if row["path"] == contact_search_path]
        self.assertEqual([row["form"]["pagina"] for row in contact_searches], ["1", "2", "1", "2"])

    def test_duplicate_external_number_is_blocked_before_pivot(self) -> None:
        state = load_state()
        state["orders"].append(
            {
                "id": 8000,
                "numero": 6000,
                "numero_ecommerce": self.input_data["numero_pedido_ecommerce"],
                "cliente": copy.deepcopy(state["contacts"][0]),
                "itens": [{"item": copy.deepcopy(self.input_data["itens"][0])}],
            }
        )
        with TinyMock(state) as mock:
            envelope = self.engine().run(
                input_data=self.input_data,
                base_url=mock.base_url,
                state_dir=self.state_dir,
                yes=True,
            )
            final_state = mock.snapshot()
        self.assertEnvelope(envelope)
        self.assertEqual(envelope["outcome"], "blocked")
        self.assertEqual(envelope["gaps"], ["ORDER_ALREADY_EXISTS"])
        self.assertEqual(final_state["writes"]["order_include"], 0)

    def test_dry_run_and_abort_have_zero_writes(self) -> None:
        with TinyMock() as mock:
            dry = self.engine().run(
                input_data=self.input_data,
                base_url=mock.base_url,
                state_dir=self.state_dir / "dry",
                yes=True,
                dry_run=True,
            )
            preview = self.engine().run(
                input_data=self.input_data,
                base_url=mock.base_url,
                state_dir=self.state_dir / "preview",
                yes=False,
            )
            state = mock.snapshot()
        self.assertEnvelope(dry)
        self.assertEnvelope(preview)
        self.assertEqual(dry["outcome"], "dry_run")
        self.assertEqual(preview["outcome"], "preview")
        self.assertEqual(state["writes"]["order_include"], 0)

    def test_resolver_empty_blocks_implicit_contact_creation(self) -> None:
        input_data = copy.deepcopy(self.input_data)
        input_data["cliente"]["codigo"] = "MISSING"
        input_data["cliente"]["cpf_cnpj"] = "11111111111"
        with TinyMock() as mock:
            envelope = self.engine().run(
                input_data=input_data,
                base_url=mock.base_url,
                state_dir=self.state_dir,
                yes=True,
            )
            state = mock.snapshot()
        self.assertEnvelope(envelope)
        self.assertEqual(envelope["outcome"], "blocked")
        self.assertEqual(state["writes"]["order_include"], 0)
        self.assertEqual(state["writes"]["contact_create"], 0)

    def test_resolver_ambiguous_is_structured_and_zero_write(self) -> None:
        state = load_state()
        duplicate = copy.deepcopy(state["contacts"][0])
        duplicate["id"] = 102
        state["contacts"].append(duplicate)
        with TinyMock(state) as mock:
            envelope = self.engine().run(
                input_data=self.input_data,
                base_url=mock.base_url,
                state_dir=self.state_dir,
                yes=True,
            )
            final_state = mock.snapshot()
        self.assertEnvelope(envelope)
        self.assertEqual(envelope["outcome"], "error")
        self.assertEqual(envelope["error"]["code"], "CONTACT_AMBIGUOUS")
        self.assertEqual(final_state["writes"]["order_include"], 0)

    def test_documented_api_error_is_structured(self) -> None:
        with TinyMock() as mock:
            mock.forced_include_response = json.loads(ERROR_PATH.read_text(encoding="utf-8"))
            envelope = self.engine().run(
                input_data=self.input_data,
                base_url=mock.base_url,
                state_dir=self.state_dir,
                yes=True,
            )
        self.assertEnvelope(envelope)
        self.assertEqual(envelope["outcome"], "error")
        self.assertEqual(envelope["error"]["code"], "TINY_API_ERROR")
        self.assertFalse(envelope["error"]["retryable"])
        self.assertEqual(envelope["error"]["received"], 31)

    def test_timeout_before_send_is_retryable_and_zero_write(self) -> None:
        envelope = self.engine(transport=FailBeforeTransport()).run(
            input_data=self.input_data,
            base_url="http://127.0.0.1:1",
            state_dir=self.state_dir,
            yes=True,
        )
        self.assertEnvelope(envelope)
        self.assertEqual(envelope["outcome"], "error")
        self.assertEqual(envelope["error"]["code"], "TIMEOUT_BEFORE_SEND")
        self.assertTrue(envelope["error"]["retryable"])
        self.assertEqual(envelope["writes"], 0)

    def test_timeout_after_send_becomes_uncertain_then_resume_reconciles_without_duplicate(self) -> None:
        pivot_path = next(
            op["invocation"]["path"]
            for op in self.contract["api_model"]["operations"]
            if op["id"] == self.contract["task"]["pivot_ref"]
        )
        with TinyMock() as mock:
            first = self.engine(
                transport=FailAfterPivotTransport(UrllibTransport(), pivot_path)
            ).run(
                input_data=self.input_data,
                base_url=mock.base_url,
                state_dir=self.state_dir,
                yes=True,
            )
            resumed = self.engine().run(
                input_data=None,
                base_url=mock.base_url,
                state_dir=self.state_dir,
                yes=True,
                resume=first["run_id"],
            )
            state = mock.snapshot()
        self.assertEnvelope(first)
        self.assertEnvelope(resumed)
        self.assertEqual(first["state"], "incerto")
        self.assertEqual(resumed["outcome"], "ok")
        self.assertEqual(state["writes"]["order_include"], 1)

    def test_crash_after_write_ahead_resumes_with_exactly_one_write(self) -> None:
        def crash(_: dict) -> None:
            raise SimulatedCrash("after write ahead")

        with TinyMock() as mock:
            engine = self.engine()
            with self.assertRaises(SimulatedCrash):
                engine.run(
                    input_data=self.input_data,
                    base_url=mock.base_url,
                    state_dir=self.state_dir,
                    yes=True,
                    hooks={"after_write_ahead": crash},
                )
            self.assertEqual(mock.snapshot()["writes"]["order_include"], 0)
            journals = list(self.state_dir.glob("*.jsonl"))
            self.assertEqual(len(journals), 1)
            resumed = self.engine().run(
                input_data=None,
                base_url=mock.base_url,
                state_dir=self.state_dir,
                yes=True,
                resume=journals[0].stem,
            )
            state = mock.snapshot()
        self.assertEnvelope(resumed)
        self.assertEqual(resumed["outcome"], "ok")
        self.assertEqual(state["writes"]["order_include"], 1)

    def test_missing_live_credential_blocks_before_any_call(self) -> None:
        envelope = self.engine(token=None).run(
            input_data=self.input_data,
            base_url="https://api.invalid.example",
            state_dir=self.state_dir,
            yes=True,
        )
        self.assertEnvelope(envelope)
        self.assertEqual(envelope["outcome"], "blocked")
        self.assertEqual(envelope["writes"], 0)

    def test_official_live_base_is_blocked_by_material_matching_gap(self) -> None:
        envelope = self.engine().run(
            input_data=self.input_data,
            base_url=self.contract["api_model"]["base_url"],
            state_dir=self.state_dir,
            yes=True,
        )
        self.assertEnvelope(envelope)
        self.assertEqual(envelope["outcome"], "blocked")
        self.assertEqual(envelope["gaps"], ["gap-customer-match-semantics"])
        self.assertEqual(envelope["writes"], 0)

    def test_public_module_interface(self) -> None:
        with TinyMock() as mock:
            environment = dict(os.environ)
            environment["TINY_API_TOKEN"] = "mock-token"
            process = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "cli",
                    "cadastrar-pedido",
                    "--input",
                    str(INPUT_PATH),
                    "--json",
                    "--yes",
                    "--base-url",
                    mock.base_url,
                    "--state-dir",
                    str(self.state_dir),
                ],
                cwd=ROOT,
                env=environment,
                capture_output=True,
                text=True,
                timeout=10,
            )
        self.assertEqual(process.stderr, "")
        self.assertEqual(process.returncode, 0, process.stdout)
        envelope = json.loads(process.stdout)
        self.assertEnvelope(envelope)
        self.assertEqual(envelope["outcome"], "ok")

    def test_public_resume_interface_reconciles_without_second_write(self) -> None:
        pivot_path = next(
            operation["invocation"]["path"]
            for operation in self.contract["api_model"]["operations"]
            if operation["id"] == self.contract["task"]["pivot_ref"]
        )
        with TinyMock() as mock:
            first = self.engine(
                transport=FailAfterPivotTransport(UrllibTransport(), pivot_path)
            ).run(
                input_data=self.input_data,
                base_url=mock.base_url,
                state_dir=self.state_dir,
                yes=True,
            )
            environment = dict(os.environ)
            environment["TINY_API_TOKEN"] = "mock-token"
            process = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "cli",
                    "cadastrar-pedido",
                    "--json",
                    "--yes",
                    "--base-url",
                    mock.base_url,
                    "--state-dir",
                    str(self.state_dir),
                    "--resume",
                    first["run_id"],
                ],
                cwd=ROOT,
                env=environment,
                capture_output=True,
                text=True,
                timeout=10,
            )
            final_state = mock.snapshot()
        self.assertEqual(process.stderr, "")
        self.assertEqual(process.returncode, 0, process.stdout)
        envelope = json.loads(process.stdout)
        self.assertEnvelope(envelope)
        self.assertEqual(envelope["outcome"], "ok")
        self.assertEqual(final_state["writes"]["order_include"], 1)


if __name__ == "__main__":
    unittest.main()
