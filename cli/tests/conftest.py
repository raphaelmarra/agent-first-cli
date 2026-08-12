"""Fixtures da bancada do executor: mock dirigido pelo catálogo, estado fresco
por teste (recarga de fixtures em disco — N3-R-MCK-03) e runner do CLI em
subprocesso (necessário para crash real via os._exit — N3-R-PER-10).
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[2]
CLI_DIR = REPO / "cli"
PYTHON = REPO / ".venv" / "Scripts" / "python.exe"

TOKEN = "tok-bancada-123"

FIXTURES = {
    "contatos": [
        {"id": 9001, "codigo": "F0001", "nome": "Fabiana Souza",
         "cpf_cnpj": "123.456.789-00", "id_lista_preco": 3, "id_vendedor": 7,
         "situacao": "Ativo", "tipos_contato": [{"tipo": "Cliente"}]},
    ],
    "produtos": [
        {"id": 555, "codigo": "PROD-001", "nome": "Camiseta Azul", "preco": 19.9,
         "preco_promocional": 0, "unidade": "UN", "tipoVariacao": "N",
         "situacao": "A", "gtin": "7890001"},
    ],
    "estoques": [{"id": 555, "saldo": 100, "depositos": []}],
    "vendedores": [{"id": 7, "codigo": "V1", "nome": "Carlos Silva"}],
    "listas_precos": [{"id": 3, "descricao": "Varejo", "acrescimo_desconto": 0}],
    "tabelas": [{"formas_pagamento": [{"codigo": "dinheiro", "descricao": "Dinheiro"}]},
                {"pedido": {"situacoes": ["Em aberto", "Aprovado"]}}],
    "pedidos": [
        {"id": 90001, "numero": 4500, "numero_ecommerce": "WF-0000000000000000",
         "nome": "Fabiana Souza", "valor": 59.9, "forma_pagamento": "dinheiro",
         "situacao": "Atendido"},
    ],
}


@pytest.fixture()
def mock_dir(tmp_path):
    """Diretório de trabalho do mock com fixtures frescas (nunca muta o original)."""
    d = tmp_path / "mock"
    d.mkdir()
    for nome, regs in FIXTURES.items():
        (d / f"{nome}.json").write_text(json.dumps(regs, ensure_ascii=False), encoding="utf-8")
    (d / "mock-config.json").write_text(json.dumps({"token": TOKEN, "now": "2026-08-12T00:00:00"}))
    return d


@pytest.fixture()
def mock(mock_dir):
    """Sobe o mock em thread (localhost; nunca rede real)."""
    sys.path.insert(0, str(CLI_DIR))
    from agentfirst.artifacts import load_catalogo
    from agentfirst.mock.server import criar_servidor
    catalogo = load_catalogo(str(CLI_DIR / "agentfirst" / "catalog" / "tiny-v2.catalog.yaml"))
    srv, base_url, state = criar_servidor(catalogo.raw, str(mock_dir), TOKEN)
    yield type("M", (), {"base_url": base_url, "state": state, "dir": mock_dir})()
    srv.shutdown()


@pytest.fixture()
def state_dir(tmp_path):
    d = tmp_path / "state"
    d.mkdir()
    return d


def run_cli(mock, state_dir, args, extra_env=None, failpoint=None, stdin_data=None,
            contrato=None, failpoint_evento=None):
    """Executa o CLI em subprocesso (pipes → não-interativo por detecção)."""
    env = dict(os.environ)
    env["PYTHONPATH"] = str(CLI_DIR)
    env["AF_TOKEN"] = TOKEN
    env["AF_BASE_URL"] = mock.base_url
    env["AF_STATE_DIR"] = str(state_dir)
    env["AF_TIMEOUT_READ"] = "0.5"
    env["AF_TIMEOUT_CONNECT"] = "0.5"
    env["AF_TIMEOUT_TOTAL"] = "5"
    env.pop("CI", None)
    if failpoint:
        env["AFC_FAILPOINT"] = failpoint
    if failpoint_evento:
        env["AFC_FAILPOINT_EVENTO"] = failpoint_evento
    if extra_env:
        env.update(extra_env)
    cmd = [str(PYTHON), "-m", "agentfirst"]
    if contrato:
        cmd += ["--contrato", str(contrato)]
    cmd += args
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", env=env,
                          stdin=subprocess.DEVNULL if stdin_data is None else None,
                          input=stdin_data, timeout=60)


def ultimo_envelope_stderr(proc):
    linhas = [l for l in proc.stderr.strip().splitlines() if l.strip()]
    return json.loads(linhas[-1]) if linhas else None


def stdout_json(proc):
    return json.loads(proc.stdout)


def requests_mock(mock_dir):
    p = Path(mock_dir) / "requests.jsonl"
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def escritas(mock_dir):
    return [r for r in requests_mock(mock_dir) if r.get("mutates")]


def journal_path(state_dir, run_id):
    return Path(state_dir) / "runs" / f"{run_id}.jsonl"


def run_ids(state_dir):
    d = Path(state_dir) / "runs"
    return sorted(p.name[:-6] for p in d.glob("*.jsonl")) if d.exists() else []


def pedidos(mock_dir):
    return json.loads((Path(mock_dir) / "pedidos.json").read_text(encoding="utf-8"))


def contatos(mock_dir):
    return json.loads((Path(mock_dir) / "contatos.json").read_text(encoding="utf-8"))


def extrair_run_id(proc):
    if proc.stdout.strip():
        doc = json.loads(proc.stdout)
        plano = doc.get("plano") or {}
        return plano.get("chave_idempotencia")
    return None


@pytest.fixture()
def contrato_v033():
    return REPO / "tests" / "bench" / "2026-08-12-n2-v033-envelope-er" / \
        "candidato-v033" / "contrato-criar-pedido.v033.yaml"


@pytest.fixture()
def schema():
    return json.loads((REPO / "metodologia" / "nucleo-2" / "formato" /
                       "envelope.schema.json").read_text(encoding="utf-8"))


@pytest.fixture()
def validador(schema):
    import jsonschema
    return jsonschema.Draft202012Validator(schema)
