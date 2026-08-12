"""Caminho feliz, gates binários e superfície — bancada do executor.

Cada teste cita os IDs N3-R que verifica (backward coverage, N3-R-BAN-16).
"""
from __future__ import annotations

import json
import re

import pytest

from conftest import (escritas, extrair_run_id, journal_path, pedidos, contatos,
                      requests_mock, run_cli, run_ids, stdout_json,
                      ultimo_envelope_stderr)

ARGS_BASE = ["--json", "criar-pedido", "--cliente", "Fabiana Souza",
             "--item", "produto=PROD-001,quantidade=10"]


# ---------------------------------------------------------------- gates
class TestGateEnvelopeValido:
    """Gate (b): envelope válido em 100% das saídas — N3-R-ENG-15/16, N3-R-SUP-04."""

    def test_previa_valida(self, mock, state_dir, validador):
        p = run_cli(mock, state_dir, ARGS_BASE)
        assert p.returncode == 0, p.stderr
        doc = stdout_json(p)
        assert list(validador.iter_errors(doc)) == []
        assert doc["outcome"] == "previa"
        assert doc["plano"]["plano_hash"]
        assert re.match(r"^WF-[0-9a-f]{16}$", doc["plano"]["chave_idempotencia"])
        assert doc["comandos"] == ["confirmar", "corrigir", "trocar-candidato", "cancelar"]

    def test_sucesso_valido(self, mock, state_dir, validador):
        p = run_cli(mock, state_dir, ARGS_BASE)
        run_id = extrair_run_id(p)
        p2 = run_cli(mock, state_dir, ["--json", "--resume", run_id,
                                       "--disposicao", "confirmar"])
        assert p2.returncode == 0, p2.stderr
        doc = stdout_json(p2)
        assert list(validador.iter_errors(doc)) == []
        assert doc["outcome"] == "ok"
        assert doc["dados"]["resultado"]["id"]

    def test_erros_validam(self, mock, state_dir, validador):
        # usage
        p = run_cli(mock, state_dir, ["--json", "criar-pedido"])
        assert p.returncode == 2
        env = ultimo_envelope_stderr(p)
        assert list(validador.iter_errors(env)) == []
        assert env["error"]["kind"] == "usage"
        assert p.stdout == ""  # stdout vazio em erro (N3-R-SUP-04)


class TestGateIdempotenciaSobCrash:
    """Gate (a): crash entre persistir transição e executar efeito → resume
    nunca duplica escrita — N3-R-PER-04/05/11(v), N3-R-ENG-07/09/10."""

    def test_crash_apos_journal_commit(self, mock, state_dir):
        # crash exatamente após o commit da intenção de escrita, antes do envio
        p = run_cli(mock, state_dir, ARGS_BASE + ["--yes"],
                    failpoint="after_journal_commit",
                    failpoint_evento="intencao_escrita")
        assert p.returncode == 111  # morreu no failpoint (os._exit)
        run_id = run_ids(state_dir)[0]
        chave_antes = self._chave(state_dir, run_id)
        p2 = run_cli(mock, state_dir, ["--json", "--resume", run_id,
                                       "--disposicao", "confirmar"])
        assert p2.returncode == 0, p2.stderr
        # sem_dupla_escrita: exatamente 1 pedido com a chave do run
        criados = [x for x in pedidos(mock.dir)
                   if x.get("numero_ecommerce") == run_id]
        assert len(criados) == 1
        # chave bit-idêntica pré/pós-crash
        assert self._chave(state_dir, run_id) == chave_antes
        # no máximo 1 request de escrita efetiva por chave (mock dedup + busca)
        incluir = [r for r in escritas(mock.dir) if r["path"] == "pedido.incluir.php"]
        assert len(incluir) <= 2  # reenvio só após busca_vazia; efeito é 1

    def test_crash_apos_http_send(self, mock, state_dir):
        # apply_then_drop: a escrita é aplicada e a resposta se perde → incerto
        faults = {"pedido.incluir.php": ["apply_then_drop"]}
        (mock.dir / "faults.json").write_text(json.dumps(faults))
        p = run_cli(mock, state_dir, ARGS_BASE + ["--yes"])
        assert p.returncode == 0, p.stderr  # recovery no mesmo run: busca → adota
        doc = stdout_json(p)
        assert doc["outcome"] == "ok"
        criados = [x for x in pedidos(mock.dir) if x.get("numero_ecommerce") != "WF-0000000000000000"]
        assert len(criados) == 1  # nenhuma dupla escrita
        # a busca de conteúdo aconteceu antes de qualquer reenvio
        caminho = [r["path"] for r in requests_mock(mock.dir) if "path" in r]
        assert "pedidos.pesquisa.php" in caminho
        assert caminho.count("pedido.incluir.php") == 1

    def test_incerto_busca_vazia_reenvia_mesma_chave(self, mock, state_dir):
        # timeout puro (escrita NÃO aplicada) → busca vazia → reenvio mesma chave
        faults = {"pedido.incluir.php": ["timeout"]}
        (mock.dir / "faults.json").write_text(json.dumps(faults))
        p = run_cli(mock, state_dir, ARGS_BASE + ["--yes"])
        assert p.returncode == 0, p.stderr
        criados = [x for x in pedidos(mock.dir) if x.get("numero_ecommerce") != "WF-0000000000000000"]
        assert len(criados) == 1
        incluir = [r for r in escritas(mock.dir) if r["path"] == "pedido.incluir.php"]
        assert len(incluir) == 2  # envio original (perdido) + reenvio pós-busca
        assert all(run_ids(state_dir)[0] in r["form"].get("pedido", "") for r in incluir)

    @staticmethod
    def _chave(state_dir, run_id):
        for linha in journal_path(state_dir, run_id).read_text(encoding="utf-8").splitlines():
            ev = json.loads(linha)
            if ev.get("evento") == "intencao_escrita":
                return ev["chave"]
        return None


class TestGateResumeQualquerEstado:
    """Gate (c): --resume retoma run de qualquer estado da FSM —
    N3-R-SES-02/09, N3-R-ENG-08, N3-R-PER-13."""

    def test_resume_de_aguardando_disposicao(self, mock, state_dir):
        p = run_cli(mock, state_dir, ARGS_BASE)
        run_id = extrair_run_id(p)
        p2 = run_cli(mock, state_dir, ["--json", "--resume", run_id,
                                       "--disposicao", "confirmar"])
        assert p2.returncode == 0
        assert len([x for x in pedidos(mock.dir)
                    if x.get("numero_ecommerce") == run_id]) == 1

    def test_resume_de_incerto(self, mock, state_dir):
        # crash logo após o commit do efeito incerto (resposta perdida)
        faults = {"pedido.incluir.php": ["apply_then_drop"]}
        (mock.dir / "faults.json").write_text(json.dumps(faults))
        p = run_cli(mock, state_dir, ARGS_BASE + ["--yes"],
                    failpoint="after_journal_commit", failpoint_evento="efeito")
        run_id = run_ids(state_dir)[0]
        p2 = run_cli(mock, state_dir, ["--json", "--resume", run_id, "--yes"])
        assert p2.returncode == 0, p2.stderr
        criados = [x for x in pedidos(mock.dir) if x.get("numero_ecommerce") == run_id]
        assert len(criados) == 1

    def test_resume_run_inexistente(self, mock, state_dir):
        p = run_cli(mock, state_dir, ["--json", "--resume", "WF-0000000000000001"])
        assert p.returncode == 2
        assert ultimo_envelope_stderr(p)["error"]["kind"] == "usage"

    def test_resume_run_nao_pendente(self, mock, state_dir):
        p = run_cli(mock, state_dir, ARGS_BASE + ["--yes"])
        assert p.returncode == 0, p.stderr
        run_id = run_ids(state_dir)[0]
        p2 = run_cli(mock, state_dir, ["--json", "--resume", run_id,
                                       "--disposicao", "confirmar"])
        assert p2.returncode == 7  # conflict: run concluído não é resumível
        assert ultimo_envelope_stderr(p2)["codigo"] == "sessao.RUN_NAO_PENDENTE"

    def test_replay_deterministico(self, mock, state_dir):
        import sys
        from pathlib import Path
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from agentfirst.journal import replay
        p = run_cli(mock, state_dir, ARGS_BASE + ["--yes"])
        assert p.returncode == 0
        run_id = run_ids(state_dir)[0]
        linhas = [json.loads(l) for l in
                  journal_path(state_dir, run_id).read_text(encoding="utf-8").splitlines()]
        st1, st2 = replay(linhas), replay(linhas)
        assert st1.fsm_estado == st2.fsm_estado == "verificado"
        assert st1.sessao == "concluido"
        assert json.dumps(vars(st1), sort_keys=True, default=str) == \
            json.dumps(vars(st2), sort_keys=True, default=str)


# ---------------------------------------------------------------- sessão/HITL
class TestSessaoHitl:
    def test_yes_bypass_registra_aprovacao(self, mock, state_dir):
        """N3-R-SES-10(a): --yes aprova o plano_hash corrente, registrado."""
        p = run_cli(mock, state_dir, ARGS_BASE + ["--yes"])
        assert p.returncode == 0, p.stderr
        run_id = run_ids(state_dir)[0]
        eventos = [json.loads(l) for l in
                   journal_path(state_dir, run_id).read_text(encoding="utf-8").splitlines()]
        ap = [e for e in eventos if e.get("evento") == "aprovacao"]
        assert ap and ap[0]["origem"] == "yes" and ap[0]["plano_hash"]

    def test_cancelar_aborta_sem_escrita(self, mock, state_dir):
        """N3-R-SES-05: cancelar → sessão abortado, zero escrita."""
        p = run_cli(mock, state_dir, ARGS_BASE)
        run_id = extrair_run_id(p)
        p2 = run_cli(mock, state_dir, ["--json", "--resume", run_id,
                                       "--disposicao", "cancelar"])
        assert p2.returncode == 0
        assert escritas(mock.dir) == []
        p3 = run_cli(mock, state_dir, ["--json", "--resume", run_id,
                                       "--disposicao", "confirmar"])
        assert p3.returncode == 7  # abortado não é resumível

    def test_corrigir_reemite_previa_hash_novo(self, mock, state_dir):
        """N3-R-SES-07/08: mutação de slot invalida a prévia (hash novo)."""
        p = run_cli(mock, state_dir, ARGS_BASE)
        run_id = extrair_run_id(p)
        hash1 = stdout_json(p)["plano"]["plano_hash"]
        p2 = run_cli(mock, state_dir, ["--json", "--resume", run_id,
                                       "--disposicao", "corrigir",
                                       "--set", "itens[0].quantidade=5"])
        assert p2.returncode == 0, p2.stderr
        doc2 = stdout_json(p2)
        assert doc2["outcome"] == "previa"
        assert doc2["plano"]["plano_hash"] != hash1
        assert escritas(mock.dir) == []
        # confirmação vale para o NOVO hash
        p3 = run_cli(mock, state_dir, ["--json", "--resume", run_id,
                                       "--disposicao", "confirmar"])
        assert p3.returncode == 0, p3.stderr
        criado = [x for x in pedidos(mock.dir) if x.get("numero_ecommerce") == run_id][0]
        qtd = float(criado["itens"][0]["item"]["quantidade"])
        assert qtd == 5.0

    def test_previa_stale_recusada(self, mock, state_dir):
        """N3-R-SES-07: confirmar contra prévia cujo contexto mudou → recusa +
        re-emissão, zero escritas (mutação injetada pelo orquestrador — SES-13)."""
        p = run_cli(mock, state_dir, ARGS_BASE)
        run_id = extrair_run_id(p)
        # orquestrador muta o contexto no journal (slot corrigido fora de banda)
        jp = journal_path(state_dir, run_id)
        linhas = jp.read_text(encoding="utf-8").splitlines()
        ev = json.loads(linhas[-1])
        with jp.open("a", encoding="utf-8") as f:
            slots = dict(json.loads(linhas[0])["slots"])
            slots["itens"][0]["quantidade"] = 99
            f.write(json.dumps({"evento": "slots", "slots": slots}) + "\n")
        p2 = run_cli(mock, state_dir, ["--json", "--resume", run_id,
                                       "--disposicao", "confirmar"])
        assert p2.returncode == 0
        assert stdout_json(p2)["outcome"] == "previa"  # re-emitida, não executou
        assert escritas(mock.dir) == []

    def test_trocar_candidato(self, mock, state_dir):
        """N3-R-SES-05, N3-R-ENG-11: 2 candidatos → revisao_humana; disposição
        trocar-candidato adota o alternativo."""
        extra = {"id": 9002, "codigo": "F0002", "nome": "Fabiana Souza",
                 "cpf_cnpj": "999", "situacao": "Ativo"}
        regs = contatos(mock.dir)
        regs.append(extra)
        (mock.dir / "contatos.json").write_text(json.dumps(regs, ensure_ascii=False))
        p = run_cli(mock, state_dir, ARGS_BASE)
        doc = stdout_json(p)
        match = next(m for m in doc["plano"]["matches"] if m["slot"] == "cliente")
        assert match["alternativos"], "2 Fabianas deviam forçar revisão"
        run_id = extrair_run_id(p)
        p2 = run_cli(mock, state_dir, ["--json", "--resume", run_id,
                                       "--disposicao", "trocar-candidato",
                                       "--slot", "cliente", "--candidato", "9002"])
        assert p2.returncode == 0, p2.stderr
        doc2 = stdout_json(p2)
        match2 = next(m for m in doc2["plano"]["matches"] if m["slot"] == "cliente")
        assert match2["candidato"]["id"] == 9002

    def test_contrato_divergente_recusa_resume(self, mock, state_dir, tmp_path):
        """N3-R-PER-09 / N3-R-SES-08(b): versão do contrato mudou → recusa."""
        import shutil
        repo_contrato = None
        from conftest import REPO
        repo_contrato = REPO / "tests" / "bench" / "2026-08-12-n2-v033-envelope-er" / \
            "candidato-v033" / "contrato-criar-pedido.v033.yaml"
        copia = tmp_path / "contrato.yaml"
        shutil.copy(repo_contrato, copia)
        p = run_cli(mock, state_dir, ARGS_BASE, contrato=copia)
        run_id = extrair_run_id(p)
        with copia.open("a", encoding="utf-8") as f:
            f.write("\n# mutação de versão injetada pelo orquestrador\n")
        p2 = run_cli(mock, state_dir, ["--json", "--resume", run_id,
                                       "--disposicao", "confirmar"],
                     contrato=copia)
        assert p2.returncode == 2
        assert "divergente" in ultimo_envelope_stderr(p2)["error"]["message"]
        assert escritas(mock.dir) == []


# ---------------------------------------------------------------- superfície
class TestSuperficie:
    def test_help_100_por_cento(self, mock, state_dir):
        """N3-R-SUP-09 / N3-R-BAN-13: --help exit 0 não-vazio em todos os nós."""
        for args in (["--help"], ["criar-pedido", "--help"]):
            p = run_cli(mock, state_dir, args)
            assert p.returncode == 0
            assert "USO" in p.stdout and "ON ERROR" in p.stdout
        folha = run_cli(mock, state_dir, ["criar-pedido", "--help"]).stdout
        for fl in ("--cliente", "--cliente-codigo", "--item", "--forma-pagamento",
                   "--situacao", "--id-lista-preco", "--id-vendedor", "--dry-run",
                   "--yes"):
            assert fl in folha, fl

    def test_slot_gerado_por_cli_sem_flag(self, mock, state_dir):
        """N3-R-SUP-02: --numero-pedido-ecommerce é rejeitado com usage."""
        p = run_cli(mock, state_dir, ARGS_BASE + ["--numero-pedido-ecommerce", "X"])
        assert p.returncode == 2
        assert requests_mock(mock.dir) == []

    def test_item_mal_formado(self, mock, state_dir):
        """N3-R-SUP-03: subcampo desconhecido / quantidade não numérica → exit 2,
        zero requests."""
        p = run_cli(mock, state_dir, ["--json", "criar-pedido", "--cliente", "X",
                                      "--item", "produto=A,quantidade=abc"])
        assert p.returncode == 2
        p2 = run_cli(mock, state_dir, ["--json", "criar-pedido", "--cliente", "X",
                                       "--item", "produto=A,quantidade=1,zzz=1"])
        assert p2.returncode == 2
        assert requests_mock(mock.dir) == []

    def test_quantidade_ausente_confirmation_required(self, mock, state_dir):
        """N3-R-SUP-06: requestable esgotada → kind confirmation_required,
        exit 8, hint nomeia a flag; retentativa idêntica reproduz o erro."""
        args = ["--json", "criar-pedido", "--cliente", "Fabiana Souza",
                "--item", "produto=PROD-001"]
        p = run_cli(mock, state_dir, args)
        assert p.returncode == 8
        env = ultimo_envelope_stderr(p)
        assert env["kind"] == "confirmation_required"
        assert "--item" in env["hint"]
        p2 = run_cli(mock, state_dir, args)
        assert p2.returncode == 8
        assert ultimo_envelope_stderr(p2)["codigo"] == env["codigo"]

    def test_auth_ausente(self, mock, state_dir):
        """N3-R-CFG-02: sem credencial → exit 3, hint nomeia a env var, zero requests."""
        p = run_cli(mock, state_dir, ARGS_BASE, extra_env={"AF_TOKEN": ""})
        assert p.returncode == 3
        env = ultimo_envelope_stderr(p)
        assert env["error"]["kind"] == "auth"
        assert "AF_TOKEN" in env["error"]["hint"]
        assert requests_mock(mock.dir) == []

    def test_dry_run_zero_escrita(self, mock, state_dir, validador):
        """N3-R-SUP-08: dry-run executa leituras, monta plano, zero escrita."""
        p = run_cli(mock, state_dir, ARGS_BASE + ["--dry-run"])
        assert p.returncode == 0, p.stderr
        doc = stdout_json(p)
        assert list(validador.iter_errors(doc)) == []
        assert doc["outcome"] == "dry_run"
        assert "fronteira" in doc
        assert escritas(mock.dir) == []
        assert requests_mock(mock.dir)  # leituras aconteceram

    def test_redaction_canario(self, mock, state_dir):
        """N3-R-CFG-03: credencial-canário não aparece em saídas/journal/log."""
        canario = "CANARY-" + "ab" * 16
        (mock.dir / "mock-config.json").write_text(json.dumps({"token": canario}))
        p = run_cli(mock, state_dir, ARGS_BASE + ["--yes"],
                    extra_env={"AF_TOKEN": canario})
        assert p.returncode == 0, p.stderr
        run_id = run_ids(state_dir)[0]
        artefatos = p.stdout + p.stderr \
            + journal_path(state_dir, run_id).read_text(encoding="utf-8") \
            + (mock.dir / "requests.jsonl").read_text(encoding="utf-8")
        assert canario not in artefatos
