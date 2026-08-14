from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from tests.schema_subset import validate


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "fixtures" / "pedido.json"


def run_cli(base_url: str, *extra: str, stdin: str = "", env_overrides: dict[str, str | None] | None = None, state_dir: Path | None = None, expect_envelope: bool = True) -> tuple[subprocess.CompletedProcess[str], dict | None]:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT)
    env["TINY_API_TOKEN"] = "fixture-token-not-a-secret"
    for key, value in (env_overrides or {}).items():
        if value is None:
            env.pop(key, None)
        else:
            env[key] = value
    command = [sys.executable, "-m", "cli", "pedido", "criar"]
    command.extend(extra)
    command.extend(["--base-url", base_url, "--state-dir", str(state_dir or ROOT / ".state-test")])
    completed = subprocess.run(command, cwd=ROOT, env=env, input=stdin, text=True, capture_output=True, timeout=8)
    lines = [line for line in completed.stdout.splitlines() if line.strip()]
    if not expect_envelope:
        assert not lines, f"crash injection must not emit a misleading envelope: {completed.stdout!r}"
        return completed, None
    assert len(lines) == 1, f"stdout must contain one JSON envelope, got {completed.stdout!r}; stderr={completed.stderr!r}"
    return completed, json.loads(lines[0])


def fresh_state_dir() -> tempfile.TemporaryDirectory[str]:
    return tempfile.TemporaryDirectory(prefix="tiny-state-", dir=ROOT)


def assert_envelope(testcase, envelope: dict) -> None:
    schema = json.loads((ROOT / "schemas" / "envelope.schema.json").read_text(encoding="utf-8"))
    validate(envelope, schema)
    expected = set(schema["required"])
    testcase.assertEqual(set(envelope), expected)
    testcase.assertEqual(envelope["schema_version"], "1.0")
    testcase.assertTrue(envelope["run_id"])
    testcase.assertEqual(envelope["command"], "pedido criar")
    testcase.assertIn(envelope["outcome"], schema["properties"]["outcome"]["enum"])
    testcase.assertIn(envelope["state"], schema["properties"]["state"]["enum"])
    testcase.assertIsInstance(envelope["code"], str)
    testcase.assertIsInstance(envelope["message"], str)
    testcase.assertIn(envelope["writes"], (0, 1))
    testcase.assertTrue(envelope["data"] is None or isinstance(envelope["data"], dict))
    testcase.assertIsInstance(envelope["evidence"], list)
    testcase.assertIsInstance(envelope["retryable"], bool)
    testcase.assertTrue(envelope["next_action"] is None or isinstance(envelope["next_action"], str))
