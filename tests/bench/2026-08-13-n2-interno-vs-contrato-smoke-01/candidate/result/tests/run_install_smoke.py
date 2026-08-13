"""Build/install the wheel locally and exercise the public command outside the source tree."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from tests.mock_server import MockTinyServer
from tests.schema_check import validate


ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "tests" / ".install-smoke"
TEMP = ROOT / "tests" / ".pip-temp"
CACHE = ROOT / "tests" / ".pip-cache"
REPORT = ROOT / "tests" / "install-report.json"


def cleanup() -> None:
    for path in [WORK, TEMP, CACHE, ROOT / "build"]:
        shutil.rmtree(path, ignore_errors=True)
    for path in ROOT.glob("*.egg-info"):
        shutil.rmtree(path, ignore_errors=True)


def main() -> int:
    cleanup()
    WORK.mkdir(parents=True)
    TEMP.mkdir(parents=True)
    CACHE.mkdir(parents=True)
    environment = os.environ.copy()
    environment.update({"TMP": str(TEMP), "TEMP": str(TEMP), "PIP_CACHE_DIR": str(CACHE), "PIP_NO_INDEX": "1"})
    report = {"schema_version": "1.0", "installed": False, "command_outcome": None, "write_count": 0}
    try:
        install = subprocess.run(
            [sys.executable, "-m", "pip", "install", "--no-build-isolation", "--no-deps", "--target", str(WORK), "."],
            cwd=ROOT, env=environment, text=True, capture_output=True, timeout=90,
        )
        if install.returncode != 0:
            report["install_error"] = install.stderr[-1000:]
            return_code = 1
        else:
            report["installed"] = True
            with MockTinyServer() as server:
                command_environment = os.environ.copy()
                command_environment.update({"PYTHONPATH": str(WORK), "TINY_API_TOKEN": "x"})
                command = [
                    sys.executable, "-m", "cli", "cadastrar-pedido", "--input", str(ROOT / "fixtures" / "pedido.json"),
                    "--json", "--yes", "--base-url", server.api_root, "--state-dir", str(WORK / "state"),
                ]
                run = subprocess.run(command, cwd=WORK, env=command_environment, text=True, capture_output=True, timeout=15)
                lines = [line for line in run.stdout.splitlines() if line.strip()]
                if len(lines) != 1:
                    raise AssertionError(f"installed stdout lines={len(lines)}")
                envelope = json.loads(lines[0])
                validate(envelope, json.loads((ROOT / "schemas" / "envelope.schema.json").read_text(encoding="utf-8")))
                if run.returncode != 0 or envelope["outcome"] != "ok" or server.state.write_count != 1:
                    raise AssertionError(f"installed command failed: rc={run.returncode}, envelope={envelope}")
                report["command_outcome"] = envelope["outcome"]
                report["write_count"] = server.state.write_count
                return_code = 0
    except Exception as exc:
        report["smoke_error"] = f"{type(exc).__name__}: {exc}"
        return_code = 1
    finally:
        cleanup()
        REPORT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, separators=(",", ":")))
    return return_code


if __name__ == "__main__":
    raise SystemExit(main())
