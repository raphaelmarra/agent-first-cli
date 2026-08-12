"""Gate do emissor (N3-R-ENG-15/16, N3-R-ARQ-04/12) e propriedades do plano_hash
(N3-R-SES-06)."""
from __future__ import annotations

import io
import json
import sys

import pytest

from conftest import CLI_DIR, REPO

sys.path.insert(0, str(CLI_DIR))

from agentfirst.artifacts import load_envelope_schema
from agentfirst.emitter import Emissor
from agentfirst.engine import calc_plano_hash


@pytest.fixture()
def emissor():
    schema = load_envelope_schema(str(REPO / "metodologia/nucleo-2/formato/envelope.schema.json"))
    out, err = io.StringIO(), io.StringIO()
    return Emissor(schema, out=out, err=err), out, err


class TestGateEmissor:
    def test_mutante_barrado(self, emissor):
        """N3-R-ENG-15: envelope sem campo obrigatório NUNCA chega ao consumidor;
        a engine aborta com internal no stderr, stdout vazio."""
        em, out, err = emissor
        rc = em.emitir({"outcome": "previa"})  # sem plano/comandos → inválido
        assert rc == 1
        assert out.getvalue() == ""
        doc = json.loads(err.getvalue().strip().splitlines()[-1])
        assert doc["error"]["kind"] == "internal"

    def test_roteamento_canais(self, emissor):
        """N3-R-ENG-16: ok/previa/dry_run → stdout exit 0; erros → stderr com
        o exit code do kind (tabela lida do schema)."""
        em, out, err = emissor
        plano = {"pivots": [{"passo": "P1", "endpoint": "e", "resumo": "r"}],
                 "side_effects_neutralizados": [], "plano_hash": "x"}
        assert em.emitir({"outcome": "previa", "plano": plano,
                          "comandos": ["confirmar"]}) == 0
        assert em.emitir({"outcome": "dry_run", "plano": plano, "fronteira": "f"}) == 0
        assert em.emitir({"outcome": "ok", "dados": {}}) == 0
        rc = em.emitir({"error": {"kind": "usage", "message": "m"}})
        assert rc == 2
        rc = em.emitir({"outcome": "erro", "codigo": "a.B", "kind": "not_found",
                        "message": "m", "retryable": False})
        assert rc == 4
        # erro sai em UMA linha JSON na última linha do stderr
        for linha in err.getvalue().strip().splitlines():
            json.loads(linha)
        # retryable vem da tabela, nunca inferido
        assert em.retryable("timeout") is True
        assert em.retryable("conflict") is False

    def test_campo_desconhecido_em_ponto_fechado_e_invalido(self, emissor):
        """N3-R-ARQ-12: campo extra em warnings[] (additionalProperties:false)
        é inválido e barrado no gate."""
        em, out, err = emissor
        rc = em.emitir({"outcome": "ok", "dados": {},
                        "warnings": [{"codigo": "a.B", "detalhe": "d", "extra": 1}]})
        assert rc == 1
        assert out.getvalue() == ""


class TestPlanoHash:
    def test_determinismo_e_mutacao(self):
        """N3-R-SES-06: planos iguais → hashes iguais (ordem de chaves não
        importa); mutação de qualquer campo coberto → hash diferente."""
        base = {"pivots": [{"passo": "P8", "payload": {"a": 1, "b": 2}}],
                "matches": [], "inferidos": [], "side_effects_neutralizados": [],
                "lacunas_assumidas": [], "chave_idempotencia": "WF-0123456789abcdef"}
        h1 = calc_plano_hash(base)
        reordenado = {k: base[k] for k in reversed(list(base))}
        assert calc_plano_hash(reordenado) == h1
        mutado = json.loads(json.dumps(base))
        mutado["chave_idempotencia"] = "WF-aaaaaaaabbbbcccc"
        assert calc_plano_hash(mutado) != h1
        mutado2 = json.loads(json.dumps(base))
        mutado2["pivots"][0]["payload"]["a"] = 9
        assert calc_plano_hash(mutado2) != h1
