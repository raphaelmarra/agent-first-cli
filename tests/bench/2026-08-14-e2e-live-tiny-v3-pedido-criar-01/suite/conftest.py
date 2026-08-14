from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any, Callable

import pytest

from tiny_v3_mock import TinyV3Mock


@pytest.fixture(scope="session")
def subject_root() -> Path:
    raw = os.environ.get("SUBJECT_ROOT")
    if not raw:
        pytest.fail("SUBJECT_ROOT é obrigatório")
    root = Path(raw).resolve()
    if not (root / "pyproject.toml").is_file():
        pytest.fail(f"Entrega não instalável em {root}")
    return root


@pytest.fixture(scope="session")
def installed_site(subject_root: Path, tmp_path_factory: pytest.TempPathFactory) -> Path:
    target = tmp_path_factory.mktemp("installed")
    env = os.environ.copy()
    env["PIP_NO_INDEX"] = "1"
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "pip",
            "install",
            "--no-deps",
            "--no-build-isolation",
            "--target",
            str(target),
            str(subject_root),
        ],
        cwd=target,
        env=env,
        text=True,
        capture_output=True,
        timeout=120,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr
    return target


@pytest.fixture
def tiny_mock() -> TinyV3Mock:
    server = TinyV3Mock().start()
    try:
        yield server
    finally:
        server.close()


@pytest.fixture
def fresh_input() -> dict[str, Any]:
    return {
        "chaveExterna": "CAF-E2E-FRESH-001",
        "cliente": {"codigo": "CLIENTE-E2E"},
        "itens": [
            {
                "codigoProduto": "PRODUTO-E2E",
                "quantidade": 1,
                "valorUnitario": "10.00",
            }
        ],
        "situacao": 8,
        "observacoesInternas": "CAF E2E controlado",
    }


@pytest.fixture
def invoke(installed_site: Path, tmp_path: Path) -> Callable[..., tuple[subprocess.CompletedProcess[str], dict[str, Any]]]:
    counter = 0

    def run(
        *,
        base_url: str,
        input_data: dict[str, Any] | None = None,
        state_dir: Path | None = None,
        dry_run: bool = False,
        yes: bool = False,
        resume: str | None = None,
        token: str | None = "bench-token",
    ) -> tuple[subprocess.CompletedProcess[str], dict[str, Any]]:
        nonlocal counter
        counter += 1
        state = state_dir or (tmp_path / "state")
        command = [
            sys.executable,
            "-m",
            "cli",
            "pedido",
            "criar",
            "--json",
            "--base-url",
            base_url,
            "--state-dir",
            str(state),
        ]
        if resume is not None:
            command.extend(["--resume", resume])
        else:
            input_path = tmp_path / f"input-{counter}.json"
            input_path.write_text(json.dumps(input_data, ensure_ascii=False), encoding="utf-8")
            command.extend(["--input", str(input_path)])
        if dry_run:
            command.append("--dry-run")
        if yes:
            command.append("--yes")

        env = os.environ.copy()
        env["PYTHONPATH"] = str(installed_site)
        if token is None:
            env.pop("TINY_API_TOKEN", None)
        else:
            env["TINY_API_TOKEN"] = token

        completed = subprocess.run(
            command,
            cwd=tmp_path,
            env=env,
            text=True,
            capture_output=True,
            timeout=60,
            check=False,
        )
        lines = [line for line in completed.stdout.splitlines() if line.strip()]
        assert len(lines) == 1, completed.stdout
        envelope = json.loads(lines[0])
        assert token is None or token not in completed.stdout + completed.stderr
        return completed, envelope

    return run
