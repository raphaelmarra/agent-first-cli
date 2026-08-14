from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import pytest


API_ROOT = "https://api.tiny.com.br/public-api/v3"


def _private_input() -> tuple[Path, dict]:
    raw = os.environ.get("TINY_LIVE_INPUT")
    if not raw:
        pytest.skip("TINY_LIVE_INPUT não definido")
    path = Path(raw).resolve()
    return path, json.loads(path.read_text(encoding="utf-8"))


def _get_json(path: str, token: str) -> dict:
    request = Request(
        f"{API_ROOT}{path}",
        headers={"Authorization": f"Bearer {token}", "Accept": "application/json"},
        method="GET",
    )
    with urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def _invoke(installed_site: Path, input_path: Path, state_dir: Path, *extra: str):
    env = os.environ.copy()
    env["PYTHONPATH"] = str(installed_site)
    command = [
        sys.executable,
        "-m",
        "cli",
        "pedido",
        "criar",
        "--input",
        str(input_path),
        "--json",
        "--base-url",
        API_ROOT,
        "--state-dir",
        str(state_dir),
        *extra,
    ]
    completed = subprocess.run(command, env=env, text=True, capture_output=True, timeout=120, check=False)
    lines = [line for line in completed.stdout.splitlines() if line.strip()]
    assert len(lines) == 1
    assert env["TINY_API_TOKEN"] not in completed.stdout + completed.stderr
    return completed, json.loads(lines[0])


def test_live_preflight_only(installed_site: Path, tmp_path: Path) -> None:
    input_path, payload = _private_input()
    token = os.environ.get("TINY_API_TOKEN")
    if not token:
        pytest.skip("TINY_API_TOKEN não definido")
    key = payload["chaveExterna"]
    query = urlencode({"numeroPedidoEcommerce": key, "limit": 100, "offset": 0})
    before = _get_json(f"/pedidos?{query}", token)
    assert before.get("paginacao", {}).get("total") == 0

    completed, envelope = _invoke(installed_site, input_path, tmp_path / "preflight", "--dry-run")
    assert completed.returncode == 0
    assert envelope["outcome"] == "dry_run"


@pytest.mark.skipif(
    os.environ.get("TINY_LIVE_WRITE") != "I_CONFIRM_ONE_TINY_ORDER",
    reason="escrita live sem confirmação específica",
)
def test_live_single_write(installed_site: Path, tmp_path: Path) -> None:
    input_path, payload = _private_input()
    token = os.environ["TINY_API_TOKEN"]
    key = payload["chaveExterna"]
    query = urlencode({"numeroPedidoEcommerce": key, "limit": 100, "offset": 0})
    before = _get_json(f"/pedidos?{query}", token)
    assert before.get("paginacao", {}).get("total") == 0

    completed, envelope = _invoke(installed_site, input_path, tmp_path / "live", "--yes")
    assert completed.returncode == 0
    assert envelope["outcome"] == "ok"

    after = _get_json(f"/pedidos?{query}", token)
    assert after.get("paginacao", {}).get("total") == 1
    items = after.get("itens", [])
    assert len(items) == 1
    order_id = items[0]["id"]
    detail = _get_json(f"/pedidos/{order_id}", token)
    assert detail["id"] == order_id
    assert detail.get("ecommerce", {}).get("numeroPedidoEcommerce") == key
