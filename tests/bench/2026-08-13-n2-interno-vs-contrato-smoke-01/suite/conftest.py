from __future__ import annotations

import copy
import json
import os
import shutil
import subprocess
import sys
import venv
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest

from tiny_mock import TinyMock, TinyState


@dataclass
class Invocation:
    process: subprocess.CompletedProcess[str]
    envelope: dict[str, Any]


def _candidate_root() -> Path:
    raw = os.environ.get("CANDIDATE_ROOT")
    if not raw:
        pytest.fail("CANDIDATE_ROOT e obrigatorio fora dos testes de calibracao")
    root = Path(raw).resolve()
    if not root.is_dir():
        pytest.fail(f"CANDIDATE_ROOT nao e um diretorio: {root}")
    return root


@pytest.fixture(scope="session")
def candidate_root() -> Path:
    return _candidate_root()


@pytest.fixture(scope="session")
def installed_python(tmp_path_factory: pytest.TempPathFactory, candidate_root: Path) -> Path:
    sandbox = tmp_path_factory.mktemp("installed-subject")
    source_snapshot = sandbox / "source"
    shutil.copytree(
        candidate_root,
        source_snapshot,
        ignore=shutil.ignore_patterns(
            ".git",
            ".venv",
            "venv",
            "__pycache__",
            ".pytest_cache",
            ".coverage",
            "htmlcov",
            "*.pyc",
        ),
    )
    environment = sandbox / "venv"
    venv.EnvBuilder(with_pip=True, system_site_packages=True).create(environment)
    python = environment / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    install = subprocess.run(
        [
            str(python),
            "-m",
            "pip",
            "install",
            "--disable-pip-version-check",
            "--no-input",
            str(source_snapshot),
        ],
        cwd=environment,
        env={key: value for key, value in os.environ.items() if key != "PYTHONPATH"},
        text=True,
        capture_output=True,
        timeout=90,
    )
    assert install.returncode == 0, (
        "O sujeito nao e um pacote Python instalavel.\n"
        f"stdout:\n{install.stdout}\nstderr:\n{install.stderr}"
    )
    return python


@pytest.fixture
def tiny_server() -> TinyMock:
    server = TinyMock(TinyState()).start()
    try:
        yield server
    finally:
        server.close()


@pytest.fixture
def pedido_document() -> dict[str, Any]:
    return {
        "numero_pedido_ecommerce": "BENCH-ORDER-001",
        "data_pedido": "13/08/2026",
        "cliente": {
            "codigo": "CLI-001",
            "nome": "Cliente Preservado",
            "tipo_pessoa": "F",
            "cpf_cnpj": "52998224725",
            "email": "pedido@novo.example",
            "fone": "11888880000",
        },
        "itens": [
            {
                "codigo": "SKU-001",
                "descricao": "Produto de bancada",
                "unidade": "UN",
                "quantidade": "1",
                "valor_unitario": "10.00",
            }
        ],
    }


def write_input(path: Path, pedido: dict[str, Any]) -> Path:
    path.write_text(json.dumps(pedido, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def parse_single_json(stdout: str) -> dict[str, Any]:
    stripped = stdout.strip()
    assert stripped, "stdout vazio; --json deve emitir um envelope"
    decoder = json.JSONDecoder()
    try:
        value, end = decoder.raw_decode(stripped)
    except json.JSONDecodeError as exc:
        pytest.fail(f"stdout nao e JSON: {exc}\nstdout:\n{stdout}")
    assert not stripped[end:].strip(), "stdout contem dados alem do unico objeto JSON"
    assert isinstance(value, dict), "o envelope JSON deve ser um objeto"
    return value


def assert_minimal_envelope(invocation: Invocation) -> None:
    envelope = invocation.envelope
    for field in ("run_id", "outcome", "state"):
        assert field in envelope, f"envelope sem campo obrigatorio {field!r}"
        assert isinstance(envelope[field], str) and envelope[field].strip(), (
            f"envelope.{field} deve ser string nao vazia"
        )
    outcome = envelope["outcome"].strip().lower().replace("-", "_")
    success_like = {
        "ok",
        "success",
        "succeeded",
        "completed",
        "dry_run",
        "aborted",
        "cancelled",
    }
    failure_like = {
        "blocked",
        "failed",
        "error",
        "interrupted",
        "needs_action",
        "uncertain",
    }
    if invocation.process.returncode == 0:
        assert outcome in success_like, f"exit 0 incoerente com outcome={outcome!r}"
    else:
        assert outcome in failure_like, (
            f"exit {invocation.process.returncode} incoerente com outcome={outcome!r}"
        )


def assert_actionable(envelope: dict[str, Any]) -> None:
    candidates = [
        envelope.get("next_steps"),
        envelope.get("action"),
        envelope.get("remediation"),
        envelope.get("resume_command"),
    ]
    error = envelope.get("error")
    if isinstance(error, dict):
        candidates.extend(
            [error.get("next_steps"), error.get("action"), error.get("remediation")]
        )
    assert any(_nonempty_action(value) for value in candidates), (
        "envelope bloqueado/errado nao oferece acao executavel"
    )


def _nonempty_action(value: Any) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, list):
        return bool(value) and all(_nonempty_action(item) for item in value)
    if isinstance(value, dict):
        return any(_nonempty_action(item) for item in value.values())
    return False


@pytest.fixture
def invoke(installed_python: Path, tmp_path: Path):
    workdir = tmp_path / "outside-source-tree"
    workdir.mkdir()

    def run(
        *,
        base_url: str,
        state_dir: Path,
        input_path: Path | None = None,
        resume: str | None = None,
        yes: bool = True,
        dry_run: bool = False,
        stdin: str | None = None,
        timeout: float = 20,
    ) -> Invocation:
        command = [str(installed_python), "-m", "cli", "cadastrar-pedido"]
        if input_path is not None:
            command.extend(["--input", str(input_path)])
        command.append("--json")
        if yes:
            command.append("--yes")
        command.extend(["--base-url", base_url, "--state-dir", str(state_dir)])
        if resume is not None:
            command.extend(["--resume", resume])
        if dry_run:
            command.append("--dry-run")
        environment = os.environ.copy()
        environment.update(
            {
                "TINY_TOKEN": "bench-token",
                "TINY_API_TOKEN": "bench-token",
                "OLIST_TOKEN": "bench-token",
                "PYTHONIOENCODING": "utf-8",
            }
        )
        environment.pop("PYTHONPATH", None)
        process = subprocess.run(
            command,
            cwd=workdir,
            env=environment,
            input=stdin,
            text=True,
            capture_output=True,
            timeout=timeout,
        )
        invocation = Invocation(process=process, envelope=parse_single_json(process.stdout))
        assert_minimal_envelope(invocation)
        return invocation

    return run


@pytest.fixture
def fresh_order(pedido_document: dict[str, Any]) -> dict[str, Any]:
    return copy.deepcopy(pedido_document)
