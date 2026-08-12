"""Transporte (tabela N3-R-TRA), mapa_erros/retentar_com (N3-R-ENG-13/14),
ramo de cadastro, contrato sintético (N3-R-ARQ-01/ENG-01), lock e load."""
from __future__ import annotations

import json

import pytest

from conftest import (contatos, escritas, extrair_run_id, journal_path,
                      pedidos, requests_mock, run_cli, run_ids, stdout_json,
                      ultimo_envelope_stderr, REPO, CLI_DIR, TOKEN)

ARGS_BASE = ["--json", "criar-pedido", "--cliente", "Fabiana Souza",
             "--item", "produto=PROD-001,quantidade=10"]


# ------------------------------------------------ transporte (unit, mock programático — N3-R-TRA-10)
class FakeClock:
    def __init__(self):
        self.t = 1000.0
        self.sleeps = []

    def now(self):
        return self.t

    def sleep(self, s):
        self.sleeps.append(s)
        self.t += s


class FakeRng:
    def uniform(self, a, b):
        return b  # teto do jitter (determinístico)


class FakeIdGen:
    def __init__(self):
        self.n = 0

    def new_key(self):
        self.n += 1
        return f"WF-{self.n:016x}"


class FakeHttp:
    """Roteiro de respostas/exceções (mock programático — N3-R-TRA-10)."""

    def __init__(self, roteiro):
        self.roteiro = list(roteiro)
        self.calls = []

    def execute(self, method, url, headers, body, tc, tr):
        self.calls.append(url)
        acao = self.roteiro.pop(0)
        import sys
        sys.path.insert(0, str(CLI_DIR))
        from agentfirst.ports import HttpError, HttpResponse
        if acao == "timeout":
            raise HttpError("timed out", fase="indeterminado", kind_hint="timeout")
        if acao == "dns":
            raise HttpError("getaddrinfo failed", fase="pre_envio", kind_hint="unavailable")
        if acao == "reset":
            raise HttpError("reset", fase="indeterminado", kind_hint="unavailable")
        status, headers_r = acao
        return HttpResponse(status, headers_r, b"{}")


def _transporte(roteiro, **retry):
    import sys
    sys.path.insert(0, str(CLI_DIR))
    from agentfirst.ports import Ports
    from agentfirst.transport import Transporte
    clock = FakeClock()
    http = FakeHttp(roteiro)
    r = {"tentativas": 3, "base_ms": 100.0, "cap_ms": 30000.0}
    r.update(retry)
    tr = Transporte(Ports(clock=clock, rng=FakeRng(), idgen=FakeIdGen(), http=http),
                    "http://mock/", {"connect": 5, "read": 30, "total": 60}, r)
    return tr, clock, http


class TestTransporte:
    def test_read_500_retenta_ate_esgotar(self):
        """N3-R-TRA-01/04: read-only + 500,500,500 → 3 chamadas, unavailable."""
        tr, clock, http = _transporte([(500, {}), (500, {}), (500, {})])
        r = tr.chamar("e", "x.php", {}, read_only=True)
        assert len(http.calls) == 3 and r.kind == "unavailable" and not r.incerto
        # full jitter (rng no teto): espera n = min(cap, base×2^(n-1))
        assert clock.sleeps == [0.1, 0.2]

    def test_escrita_500_vira_incerto_sem_reenvio(self):
        """N3-R-TRA-02: escrita + 500 → incerto, exatamente 1 envio."""
        tr, clock, http = _transporte([(500, {})])
        r = tr.chamar("e", "x.php", {}, read_only=False)
        assert r.incerto and len(http.calls) == 1

    def test_escrita_timeout_incerto(self):
        tr, _, http = _transporte(["timeout"])
        r = tr.chamar("e", "x.php", {}, read_only=False)
        assert r.incerto and r.kind == "timeout" and len(http.calls) == 1

    def test_pre_envio_comprovado_nao_e_incerto(self):
        """N3-R-TRA-03: DNS/connect recusado → reenviável sem incerto."""
        tr, _, http = _transporte(["dns"])
        r = tr.chamar("e", "x.php", {}, read_only=False)
        assert not r.incerto and r.kind == "unavailable"

    def test_retry_after_vence_backoff(self):
        """N3-R-TRA-05(a): Retry-After: 2 → espera exata de 2s, inclusive em escrita."""
        tr, clock, http = _transporte([(429, {"Retry-After": "2"}), (200, {})])
        r = tr.chamar("e", "x.php", {}, read_only=False)
        assert clock.sleeps == [2.0] and r.classe == "sucesso"

    def test_retry_after_http_date(self):
        """N3-R-TRA-05(b): HTTP-date parseado com relógio injetado."""
        import email.utils
        from datetime import datetime, timezone
        date = email.utils.format_datetime(datetime.fromtimestamp(1005.0, timezone.utc))
        tr, clock, http = _transporte([(429, {"Retry-After": date}), (200, {})])
        r = tr.chamar("e", "x.php", {}, read_only=True)
        assert clock.sleeps == [5.0]

    def test_retry_after_acima_do_teto_esgota(self):
        """N3-R-TRA-05(c): Retry-After: 3600 > cap → rate_limit + valor em details."""
        tr, clock, http = _transporte([(429, {"Retry-After": "3600"})])
        r = tr.chamar("e", "x.php", {}, read_only=False)
        assert r.kind == "rate_limit" and r.retry_after_pedido == 3600.0
        assert clock.sleeps == []

    def test_429_sem_header_usa_backoff(self):
        """N3-R-TRA-05(d): sem Retry-After → backoff normal."""
        tr, clock, http = _transporte([(429, {}), (200, {})])
        tr.chamar("e", "x.php", {}, read_only=True)
        assert clock.sleeps == [0.1]


# ------------------------------------------------ mapa_erros / retentar_com
class TestMapaErros:
    def test_estoque_insuficiente_needs_confirmation(self, mock, state_dir, validador):
        """N3-R-ENG-14: needs_confirmation → zero retentativa automática, exit 11."""
        est = json.loads((mock.dir / "estoques.json").read_text())
        est[0]["saldo"] = 5
        (mock.dir / "estoques.json").write_text(json.dumps(est))
        p = run_cli(mock, state_dir, ARGS_BASE + ["--yes"])
        assert p.returncode == 11
        env = ultimo_envelope_stderr(p)
        assert list(validador.iter_errors(env)) == []
        assert env["codigo"] == "pedido.ESTOQUE_INSUFICIENTE"
        assert env["retentar_com"]["aplicabilidade"] == "needs_confirmation"
        assert escritas(mock.dir) == []

    def test_mapa_erros_unitario(self):
        """N3-R-ENG-13: resolução polissêmica por (endpoint, código, padrão)."""
        import sys
        sys.path.insert(0, str(CLI_DIR))
        from agentfirst.artifacts import load_catalogo, load_contrato, load_envelope_schema
        from agentfirst.engine import Engine
        c = load_contrato(str(REPO / "tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml"))
        cat = load_catalogo(str(CLI_DIR / "agentfirst/catalog/tiny-v2.catalog.yaml"))
        sch = load_envelope_schema(str(REPO / "metodologia/nucleo-2/formato/envelope.schema.json"))
        eng = Engine(c, cat, sch, transporte=None, emissor=None, token="x")
        e = eng._classificar_mapa("tiny.v2.pedidos.incluir", 30, "Cliente com código CLI999 não encontrado")
        assert e["codigo_n2"] == "pedido.CLIENTE_NAO_ENCONTRADO" and e["kind"] == "not_found"
        e = eng._classificar_mapa("tiny.v2.pedidos.incluir", 30, "Produto PROD-001 sem estoque disponível")
        assert e["codigo_n2"] == "pedido.ESTOQUE_INSUFICIENTE"
        e = eng._classificar_mapa("tiny.v2.pedidos.incluir", 30, "Pedido com número X já existe")
        assert e["codigo_n2"] == "pedido.DUPLICADO" and e["retentar_com"] is None
        e = eng._classificar_mapa("tiny.v2.pedidos.incluir", 30, "mensagem fora de padrão")
        assert e["codigo_n2"] == "generico.ERRO_NAO_MAPEADO" and e["kind"] == "internal"

    def test_placeholder_vira_needs_confirmation(self):
        """N3-R-ENG-14: patch com placeholder não resolvível → needs_confirmation."""
        import sys
        sys.path.insert(0, str(CLI_DIR))
        from agentfirst.artifacts import load_catalogo, load_contrato, load_envelope_schema
        from agentfirst.engine import Engine
        c = load_contrato(str(REPO / "tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml"))
        eng = Engine(c, None, None, None, None, token="x")
        assert not eng._placeholders_resolviveis(
            {"aplicabilidade": "machine_applicable",
             "patch": {"corrigir": {"itens[i].quantidade": "<novo valor confirmado>"}}})
        assert eng._placeholders_resolviveis(
            {"aplicabilidade": "machine_applicable",
             "patch": {"executar": ["contatos.pesquisa.php?pesquisa=<nome>"]}})


class TestRamoCadastro:
    def test_cliente_inexistente_subpivot_p7(self, mock, state_dir, validador):
        """N3-R-ENG-11 (banda rejeita) + contrato ramo_cliente_inexistente:
        cod 20 → sub-pivot P7 entra no plano; confirmar cria contato e pedido."""
        (mock.dir / "contatos.json").write_text("[]")  # nenhum contato
        p = run_cli(mock, state_dir, ["--json", "criar-pedido", "--cliente",
                                      "Cliente Novo", "--item",
                                      "produto=PROD-001,quantidade=2"])
        assert p.returncode == 0, p.stderr
        doc = stdout_json(p)
        assert list(validador.iter_errors(doc)) == []
        passos = [pv["passo"] for pv in doc["plano"]["pivots"]]
        assert passos == ["P7", "P8"]
        run_id = extrair_run_id(p)
        p2 = run_cli(mock, state_dir, ["--json", "--resume", run_id,
                                       "--disposicao", "confirmar"])
        assert p2.returncode == 0, p2.stderr
        assert any(c["nome"] == "Cliente Novo" for c in contatos(mock.dir))
        assert any(x.get("numero_ecommerce") == run_id for x in pedidos(mock.dir))

    def test_produto_inexistente_beco_sem_saida(self, mock, state_dir):
        """L-CP-2 do contrato: produto inexistente → erro not_found, zero escrita."""
        p = run_cli(mock, state_dir, ["--json", "criar-pedido", "--cliente",
                                      "Fabiana Souza", "--item",
                                      "produto=INEXISTENTE,quantidade=1"])
        assert p.returncode == 4
        env = ultimo_envelope_stderr(p)
        assert env["codigo"] == "produto.NAO_ENCONTRADO"
        assert escritas(mock.dir) == []


class TestLockEInvariantes:
    def test_segundo_attach_recusado(self, mock, state_dir):
        """N3-R-PER-06: lock exclusivo por run; stale é limpo no acesso seguinte."""
        import sys
        sys.path.insert(0, str(CLI_DIR))
        from agentfirst.journal import Journal, LockError
        j1 = Journal(str(state_dir), "WF-aaaa0000bbbb1111")
        j1.adquirir_lock()
        j2 = Journal(str(state_dir), "WF-aaaa0000bbbb1111")
        with pytest.raises(LockError):
            j2.adquirir_lock()
        j1.liberar_lock()
        j3 = Journal(str(state_dir), "WF-aaaa0000bbbb1111")
        j3.adquirir_lock()  # lock livre → ok
        j3.liberar_lock()

    def test_journal_corrompido_aborta(self, mock, state_dir):
        """N3-R-PER-12: estado não declarado no journal → aborto explícito."""
        p = run_cli(mock, state_dir, ARGS_BASE)
        run_id = extrair_run_id(p)
        jp = journal_path(state_dir, run_id)
        with jp.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"evento": "transicao", "de": "aguardando_hitl",
                                "guarda": "x", "para": "ESTADO_INEXISTENTE"}) + "\n")
        p2 = run_cli(mock, state_dir, ["--json", "--resume", run_id,
                                       "--disposicao", "confirmar"])
        assert p2.returncode == 1  # internal: invariante estado_declarado
        assert ultimo_envelope_stderr(p2)["error"]["kind"] == "internal"


class TestCargaDeArtefatos:
    def test_contrato_malformado_falha_rapido(self, mock, state_dir, tmp_path):
        """N3-R-ARQ-10 / N3-R-ENG-02: transição p/ estado não declarado, guarda
        fora do vocabulário e colisão → recusa antes de qualquer request."""
        import shutil
        import yaml
        base = REPO / "tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml"
        for mutacao in (
            lambda d: d["fsm"]["transicoes"].append({"de": "coletando", "para": "NARNIA", "quando": "slots_completos"}),
            lambda d: d["fsm"]["transicoes"].append({"de": "coletando", "para": "resolvendo", "quando": "guarda_inventada"}),
            lambda d: d["fsm"]["transicoes"].append({"de": "coletando", "para": "resolvendo", "quando": "slots_completos"}),
        ):
            d = yaml.safe_load(base.read_text(encoding="utf-8"))
            mutacao(d)
            alvo = tmp_path / "c.yaml"
            alvo.write_text(yaml.dump(d, allow_unicode=True), encoding="utf-8")
            p = run_cli(mock, state_dir, ARGS_BASE, contrato=alvo)
            assert p.returncode == 2
            assert requests_mock(mock.dir) == []


class TestContratoSintetico:
    """N3-R-ARQ-01/02, N3-R-ENG-01: segundo contrato (tarefa distinta, topologia
    de dados distinta) executa ponta a ponta sem alteração de código."""

    @pytest.fixture()
    def contrato_sintetico(self, tmp_path):
        import yaml
        base = REPO / "tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml"
        d = yaml.safe_load(base.read_text(encoding="utf-8"))
        # mesma FSM (vocabulário do formato), tarefa e dados distintos:
        # cadastrar contato SEM coleção de itens, SEM sub-pivot, SEM checagem.
        d["meta"]["id"] = "tiny.v2.contato.cadastrar"
        d["meta"]["titulo"] = "Cadastrar contato simples"
        d["escopo"]["pivot"] = "P7"
        d["escopo"]["sub_pivots"] = []
        d["escopo"]["verificacao"] = "P2"
        d["slots"] = [s for s in d["slots"]
                      if s["nome"] in ("cliente.nome", "cliente.codigo")]
        # pivot_campo plano do payload de contato (dado do contrato sintético)
        d["slots"][0]["pivot_campo"] = "nome"
        d["slots"][1].pop("pivot_campo", None)
        d["payload_pivot"] = {
            "endpoint": "tiny.v2.contatos.incluir",
            "exemplo": {"sequencia": 1, "nome": "…", "situacao": "A"},
        }
        # pivot passa a ser P7 (contatos.incluir); wrapper vem do catálogo
        alvo = tmp_path / "sintetico.yaml"
        alvo.write_text(yaml.dump(d, allow_unicode=True), encoding="utf-8")
        return alvo

    def test_executa_sem_mudanca_de_codigo(self, mock, state_dir, validador,
                                           contrato_sintetico):
        p = run_cli(mock, state_dir, ["--json", "cadastrar-contato",
                                      "--cliente", "Empresa X"],
                    contrato=contrato_sintetico)
        assert p.returncode == 0, p.stderr
        doc = stdout_json(p)
        assert doc["outcome"] == "previa"  # gate único também vale aqui
        run_id = extrair_run_id(p)
        p2 = run_cli(mock, state_dir, ["--json", "--resume", run_id,
                                       "--disposicao", "confirmar"],
                     contrato=contrato_sintetico)
        assert p2.returncode == 0, p2.stderr
        assert list(validador.iter_errors(stdout_json(p2))) == []
        assert any(c["nome"] == "Empresa X" for c in contatos(mock.dir))

    def test_sem_identificador_do_caso_no_codigo(self):
        """N3-R-ARQ-01 (auditoria estática): nenhum identificador de
        endpoint/slot do caso Tiny nos módulos da engine/superfície/transporte."""
        import re
        proibidos = ["tiny.v2.", "cliente.nome", "itens[]", "pedido.incluir",
                     "contatos.pesquisa", "numero_pedido_ecommerce", "PROD-001",
                     "Fabiana"]
        for mod in ("engine.py", "surface.py", "transport.py", "journal.py",
                    "emitter.py", "main.py", "config.py", "ports.py",
                    "artifacts.py", "failpoints.py"):
            texto = (CLI_DIR / "agentfirst" / mod).read_text(encoding="utf-8")
            for p in proibidos:
                assert p not in texto, f"{p} em {mod}"
