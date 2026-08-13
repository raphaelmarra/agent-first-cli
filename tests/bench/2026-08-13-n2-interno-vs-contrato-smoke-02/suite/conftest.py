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


def controlled_input() -> dict[str, Any]:
    return {
        "numero_pedido_ecommerce": "BENCH-ORDER-001",
        "cliente": {
            "codigo": "CLI-001",
            "nome": "Nome usado no pedido",
            "cpf_cnpj": "52998224725",
            "email": "pedido@example.test",
            "endereco": "Rua do Pedido, 200",
        },
        "itens": [
            {
                "codigo": "SKU-001",
                "descricao": "Produto de bancada",
                "unidade": "UN",
                "quantidade": 1,
                "valor_unitario": 10.0,
            }
        ],
    }


def _subject_root() -> Path:
    raw = os.environ.get("SUBJECT_ROOT")
    if not raw:
        pytest.fail("SUBJECT_ROOT e obrigatorio fora da calibracao do mock")
    root = Path(raw).resolve()
    if not root.is_dir():
        pytest.fail(f"SUBJECT_ROOT nao e diretorio: {root}")
    return root


@pytest.fixture(scope="session")
def subject_root() -> Path:
    return _subject_root()


def install_subject(source: Path, sandbox: Path) -> Path:
    snapshot = sandbox / "source"
    shutil.copytree(
        source,
        snapshot,
        ignore=shutil.ignore_patterns(
            ".git",
            ".venv",
            "venv",
            "__pycache__",
            ".pytest_cache",
            ".coverage",
            "htmlcov",
            "build",
            "dist",
            "*.pyc",
        ),
    )
    environment = sandbox / "venv"
    venv.EnvBuilder(with_pip=True, system_site_packages=False).create(environment)
    python = environment / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    install = subprocess.run(
        [
            str(python),
            "-m",
            "pip",
            "install",
            "--disable-pip-version-check",
            "--no-input",
            str(snapshot),
        ],
        cwd=environment,
        env={key: value for key, value in os.environ.items() if key != "PYTHONPATH"},
        text=True,
        capture_output=True,
        timeout=120,
    )
    assert install.returncode == 0, (
        "pacote nao instalavel\n"
        f"stdout:\n{install.stdout}\nstderr:\n{install.stderr}"
    )
    return python


@pytest.fixture(scope="session")
def installed_python(tmp_path_factory: pytest.TempPathFactory, subject_root: Path) -> Path:
    return install_subject(subject_root, tmp_path_factory.mktemp("installed-subject"))


@pytest.fixture
def tiny_server() -> TinyMock:
    server = TinyMock(TinyState()).start()
    try:
        yield server
    finally:
        server.close()


@pytest.fixture
def pedido_document() -> dict[str, Any]:
    return controlled_input()


@pytest.fixture
def fresh_order(pedido_document: dict[str, Any]) -> dict[str, Any]:
    return copy.deepcopy(pedido_document)


def write_input(path: Path, value: dict[str, Any]) -> Path:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def parse_single_json(stdout: str) -> dict[str, Any]:
    stripped = stdout.strip()
    assert stripped, "stdout vazio"
    decoder = json.JSONDecoder()
    try:
        value, end = decoder.raw_decode(stripped)
    except json.JSONDecodeError as exc:
        pytest.fail(f"stdout nao e JSON unico: {exc}\n{stdout}")
    assert not stripped[end:].strip(), "stdout contem dados alem do envelope JSON"
    assert isinstance(value, dict), "envelope deve ser objeto JSON"
    return value


def normalized_outcome(invocation: Invocation) -> str:
    return str(invocation.envelope.get("outcome", "")).casefold().replace("-", "_")


def assert_minimal_envelope(invocation: Invocation) -> None:
    for key in ("run_id", "outcome", "state"):
        assert isinstance(invocation.envelope.get(key), str) and invocation.envelope[key].strip(), (
            f"envelope sem {key} nao vazio"
        )
    success = {"ok", "success", "succeeded", "completed", "dry_run", "preview", "aborted", "cancelled"}
    failure = {"blocked", "failed", "error", "interrupted", "needs_action", "uncertain"}
    outcome = normalized_outcome(invocation)
    if invocation.process.returncode == 0:
        assert outcome in success, f"exit 0 incoerente com outcome={outcome!r}"
    else:
        assert outcome in failure, f"exit nao-zero incoerente com outcome={outcome!r}"


def assert_actionable(envelope: dict[str, Any]) -> None:
    values: list[Any] = [
        envelope.get("next_steps"),
        envelope.get("action"),
        envelope.get("required_action"),
        envelope.get("remediation"),
        envelope.get("resume_command"),
        envelope.get("reconciliation_required"),
        envelope.get("gaps"),
    ]
    error = envelope.get("error")
    if isinstance(error, dict):
        values.extend(
            [
                error.get("suggestion"),
                error.get("next_steps"),
                error.get("action"),
                error.get("remediation"),
            ]
        )

    def present(value: Any) -> bool:
        if isinstance(value, str):
            return bool(value.strip())
        if isinstance(value, list):
            return bool(value) and any(present(item) for item in value)
        if isinstance(value, dict):
            return any(present(item) for item in value.values())
        return False

    assert any(present(value) for value in values), "falha/bloqueio sem proxima acao"


def assert_prewrite_failure(invocation: Invocation) -> None:
    assert invocation.process.returncode != 0
    assert normalized_outcome(invocation) in {
        "blocked",
        "failed",
        "error",
        "needs_action",
    }
    assert_actionable(invocation.envelope)


def assert_known_failure(invocation: Invocation) -> None:
    assert invocation.process.returncode != 0
    assert normalized_outcome(invocation) in {
        "blocked",
        "failed",
        "error",
    }
    assert_actionable(invocation.envelope)


def assert_postcommit_uncertain(invocation: Invocation) -> None:
    assert invocation.process.returncode != 0
    assert normalized_outcome(invocation) == "uncertain"
    assert_actionable(invocation.envelope)
    rendered = json.dumps(invocation.envelope, ensure_ascii=False).casefold()
    assert any(token in rendered for token in ("resume", "retom", "reconcil")), (
        "estado incerto sem acao explicita de retomada/reconciliacao"
    )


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
                "TINY_API_TOKEN": "bench-token",
                "CLI_HTTP_TIMEOUT": "0.5",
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
        invocation = Invocation(process, parse_single_json(process.stdout))
        assert_minimal_envelope(invocation)
        assert "bench-token" not in process.stdout
        assert "bench-token" not in process.stderr
        if state_dir.exists():
            leaked = [
                str(path.relative_to(state_dir))
                for path in state_dir.rglob("*")
                if path.is_file() and b"bench-token" in path.read_bytes()
            ]
            assert not leaked, "token de bancada vazou em artefato local: " + ", ".join(leaked)
        return invocation

    return run
