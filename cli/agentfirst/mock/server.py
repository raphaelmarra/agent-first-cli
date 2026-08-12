"""Mock de API dirigido pelo catálogo derivado do ODG/modelos (bloco 07 —
N3-R-MCK-01..06). Servidor HTTP local (nunca rede real) com:

- endpoints/características vindas do catálogo (dados) — comportamento fora do
  catalogado não existe (lacuna, nunca suposição);
- erros catalogados por condição (cod 2/6/20/30/31/32) no envelope da API;
- fixtures de estado em disco, estado fresco por run (recarga do disco);
- determinismo: ids sequenciais, timestamps do relógio do harness (config.now);
- injeção de falhas por cenário (faults.json: endpoint → [ações por ocorrência]);
- log de requests por run com credencial mascarada e rótulo read/write;
- dedup por numero_pedido_ecommerce (comportamento documentado: cod 30).

Sintaxe de faults.json (desenho próprio — L-N3-MCK-2):
  { "pedido.incluir.php": ["apply_then_drop", "ok"], "produtos.pesquisa.php": ["http_500","http_500","ok"] }
Ações: ok | http_500 | http_429:<segundos|http-date> | timeout | apply_then_drop
"""
from __future__ import annotations

import json
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Dict, List, Optional
from urllib.parse import urlparse

from ..ports import atomic_write_json

COLECOES = ("contatos", "produtos", "pedidos", "listas_precos", "vendedores",
            "estoques", "tabelas")


def _subset(s: str, *campos) -> bool:
    s = s.strip().lower()
    return any(s in str(c).strip().lower() for c in campos if c is not None)


class MockState:
    """Estado = coleções JSON em disco (N3-R-MCK-03); mutações gravam de volta
    no diretório de trabalho do run (nunca nas fixtures originais)."""

    def __init__(self, work_dir: str, token: str, agora: str = "2026-08-12T00:00:00"):
        self.dir = work_dir
        self._token = token
        self.agora = agora
        self.faults: Dict[str, List[str]] = {}
        self.contadores: Dict[str, int] = {}
        self._lock = threading.Lock()
        self.data: Dict[str, list] = {}
        for c in COLECOES:
            self.data[c] = self._load(c)
        self._recarregar_config()

    def _recarregar_config(self) -> None:
        fp = os.path.join(self.dir, "faults.json")
        if os.path.exists(fp):
            with open(fp, encoding="utf-8") as f:
                self.faults = json.load(f)
        cfg = os.path.join(self.dir, "mock-config.json")
        if os.path.exists(cfg):
            with open(cfg, encoding="utf-8") as f:
                c = json.load(f)
            self._token = c.get("token", self._token)
            self.agora = c.get("now", self.agora)

    @property
    def token(self) -> str:
        """Token relido do disco a cada acesso (cenário troca a credencial)."""
        cfg = os.path.join(self.dir, "mock-config.json")
        if os.path.exists(cfg):
            try:
                with open(cfg, encoding="utf-8") as f:
                    return json.load(f).get("token", self._token)
            except (OSError, ValueError):
                pass
        return self._token

    def _load(self, nome: str) -> list:
        p = os.path.join(self.dir, f"{nome}.json")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                return json.load(f)
        return []

    def recarregar(self) -> None:
        for c in COLECOES:
            self.data[c] = self._load(c)

    def salvar(self, nome: str) -> None:
        atomic_write_json(os.path.join(self.dir, f"{nome}.json"), self.data[nome])

    def proximo_id(self, nome: str) -> int:
        with self._lock:
            base = self.contadores.get(nome)
            if base is None:
                base = max([r.get("id", 900000) for r in self.data.get(nome, [])] or [900000])
            base += 1
            self.contadores[nome] = base
            return base

    def proximo_numero_pedido(self) -> int:
        with self._lock:
            n = self.contadores.get("pedido_numero")
            if n is None:
                n = max([r.get("numero", 4500) for r in self.data.get("pedidos", [])] or [4500])
            n += 1
            self.contadores["pedido_numero"] = n
            return n

    def log(self, entrada: dict) -> None:
        # credencial mascarada no momento do registro (N3-R-CFG-03)
        blob = json.dumps(entrada, ensure_ascii=False)
        if self.token:
            blob = blob.replace(self.token, "***")
        with self._lock:
            with open(os.path.join(self.dir, "requests.jsonl"), "a", encoding="utf-8") as f:
                f.write(blob + "\n")


class MockAPI:
    """Comportamento dos endpoints, dirigido pelo catálogo."""

    def __init__(self, catalogo: dict, state: MockState):
        self.cat = catalogo
        self.st = state
        self.por_path = {ep["path"]: (eid, ep) for eid, ep in catalogo["endpoints"].items()}

    # ---------------- erros da API ----------------
    def _erro(self, codigo: int, mensagem: str, status_proc: int = 2) -> dict:
        return {"retorno": {"status_processamento": status_proc, "status": "Erro",
                            "codigo_erro": codigo, "erros": [{"erro": mensagem}]}}

    def _ok(self, **campos) -> dict:
        return {"retorno": {"status_processamento": 3, "status": "OK", **campos}}

    def handle(self, path: str, form: Dict[str, str]) -> tuple:
        """Retorna (http_status, dict_resposta). O log da request acontece no
        handler HTTP (toda request, inclusive as com falha injetada)."""
        self.st.recarregar()  # estado = recarga do disco (N3-R-MCK-03)
        ep = self.por_path.get(path)
        if ep is None:
            return 404, {"erro": "endpoint fora do catálogo (ODG)"}
        eid, espec = ep
        if form.get(self.cat["auth"]["param"]) != self.st.token:
            return 200, self._erro(2, "token invalido", status_proc=1)
        metodo = getattr(self, "ep_" + eid.replace("tiny.v2.", "").replace(".", "_").replace("-", "_"), None)
        if metodo is None:
            return 404, {"erro": f"endpoint sem comportamento catalogado: {eid}"}
        return 200, metodo(form)

    # ---------------- leituras ----------------
    def _pesquisa(self, form, colecao: str, campos_busca, lista_nome: str,
                  item_nome: str, filtros_exatos=()) -> dict:
        pesquisa = form.get("pesquisa", "")
        encontrados = []
        for reg in self.st.data[colecao]:
            ok = True
            if pesquisa:
                ok = _subset(pesquisa, *[reg.get(c) for c in campos_busca])
            for campo, param in filtros_exatos:
                if form.get(param) and str(reg.get(campo)) != str(form[param]):
                    ok = False
            if ok and (pesquisa or any(form.get(p) for _, p in filtros_exatos)):
                encontrados.append(reg)
        if not encontrados:
            return self._erro(20, "A Consulta não retornou registros")
        return self._ok(**{lista_nome: [{item_nome: r} for r in encontrados],
                           "pagina": 1, "numero_paginas": 1})

    def ep_contatos_pesquisar(self, form):
        return self._pesquisa(form, "contatos", ("nome", "codigo"), "contatos", "contato",
                              (("cpf_cnpj", "cpf_cnpj"), ("id_vendedor", "idVendedor")))

    def ep_contatos_obter(self, form):
        return self._obter(form, "contatos", "contato", "Contato não localizado")

    def ep_produtos_pesquisar(self, form):
        encontrados = []
        pesquisa = form.get("pesquisa", "")
        for reg in self.st.data["produtos"]:
            ok = True
            if pesquisa:
                ok = _subset(pesquisa, reg.get("nome"), reg.get("codigo"))
            if form.get("gtin") and str(reg.get("gtin")) != str(form["gtin"]):
                ok = False
            if ok and (pesquisa or form.get("gtin")):
                encontrados.append(reg)
        if not encontrados:
            return self._erro(20, "A Consulta não retornou registros")
        return self._ok(produtos=[{"produto": r} for r in encontrados],
                        pagina=1, numero_paginas=1)

    def ep_produtos_obter(self, form):
        return self._obter(form, "produtos", "produto", "Produto não localizado")

    def ep_produtos_obter_estoque(self, form):
        pid = form.get("id")
        prod = next((p for p in self.st.data["produtos"] if str(p.get("id")) == str(pid)), None)
        if prod is None:
            return self._erro(32, "Produto não localizado")
        est = next((e for e in self.st.data["estoques"] if str(e.get("id")) == str(pid)), None)
        saldo = (est or {}).get("saldo", 0)
        return self._ok(produto={"id": prod["id"], "nome": prod.get("nome"),
                                 "codigo": prod.get("codigo"),
                                 "unidade": prod.get("unidade"), "saldo": saldo,
                                 "depositos": (est or {}).get("depositos", [])})

    def _obter(self, form, colecao: str, nome: str, msg_erro: str) -> dict:
        if not form.get("id"):
            return self._erro(31, "O parâmetro id é obrigatório")
        reg = next((r for r in self.st.data[colecao] if str(r.get("id")) == str(form["id"])), None)
        if reg is None:
            return self._erro(32, msg_erro)
        return self._ok(**{nome: reg})

    def ep_pedidos_obter(self, form):
        return self._obter(form, "pedidos", "pedido", "Pedido não localizado")

    def ep_pedidos_pesquisar(self, form):
        if not any(form.get(k) for k in ("numero", "cliente", "cpf_cnpj", "numeroEcommerce")):
            return self._erro(20, "A Consulta não retornou registros")
        encontrados = []
        for p in self.st.data["pedidos"]:
            ok = True
            if form.get("numeroEcommerce") and p.get("numero_ecommerce") != form["numeroEcommerce"]:
                ok = False
            if form.get("cliente") and not _subset(form["cliente"], p.get("nome")):
                ok = False
            if form.get("numero") and str(p.get("numero")) != str(form["numero"]):
                ok = False
            if ok:
                encontrados.append(p)
        if not encontrados:
            return self._erro(20, "A Consulta não retornou registros")  # presumido L-CP-3
        return self._ok(pedidos=[{"pedido": p} for p in encontrados],
                        pagina=1, numero_paginas=1)

    def ep_listas_precos_pesquisar(self, form):
        lista = self.st.data["listas_precos"]
        if form.get("pesquisa"):
            lista = [l for l in lista if _subset(form["pesquisa"], l.get("descricao"))]
        if not lista:
            return self._erro(20, "A Consulta não retornou registros")  # presumido L-CP-3
        return self._ok(listas=[{"lista": l} for l in lista], pagina=1, numero_paginas=1)

    def ep_vendedores_pesquisar(self, form):
        lista = self.st.data["vendedores"]
        if form.get("pesquisa"):
            lista = [v for v in lista if _subset(form["pesquisa"], v.get("nome"), v.get("codigo"))]
        if not lista:
            return self._erro(20, "A Consulta não retornou registros")  # presumido L-CP-3
        return self._ok(vendedores=[{"vendedor": v} for v in lista], pagina=1, numero_paginas=1)

    def ep_tabelas_formas_pagamento(self, form):
        tabelas = self.st.data["tabelas"]
        formas = next((t.get("formas_pagamento") for t in tabelas if "formas_pagamento" in t), [])
        return self._ok(formas_pagamento=formas)

    def ep_tabelas_pedido(self, form):
        tabelas = self.st.data["tabelas"]
        obj = next((t.get("pedido") for t in tabelas if "pedido" in t), {})
        return self._ok(tabelas=obj)

    # ---------------- escritas ----------------
    def ep_contatos_incluir(self, form):
        try:
            payload = json.loads(form.get("contato", "{}"))
        except json.JSONDecodeError:
            return self._erro(31, "payload inválido")
        registros = []
        for el in payload.get("contatos", []):
            c = el.get("contato", {})
            for obr in ("sequencia", "nome", "situacao"):
                if c.get(obr) in (None, ""):
                    # erro POR REGISTRO sob status global OK (parser 2 camadas)
                    registros.append({"registro": {"sequencia": c.get("sequencia"),
                                                   "status": "Erro", "codigo_erro": 6,
                                                   "erros": [{"erro": f"Campo obrigatório não informado: {obr}"}]}})
                    break
            else:
                novo = dict(c)
                novo["id"] = self.st.proximo_id("contatos")
                novo.setdefault("data_criacao", self.st.agora)
                self.st.data["contatos"].append(novo)
                registros.append({"registro": {"sequencia": c.get("sequencia"),
                                               "status": "OK", "id": novo["id"]}})
        self.st.salvar("contatos")
        return self._ok(registros=registros)

    def ep_pedidos_incluir(self, form):
        try:
            payload = json.loads(form.get("pedido", "{}"))
        except json.JSONDecodeError:
            return self._erro(31, "payload inválido")
        registros = []
        for el in payload.get("pedidos", []):
            p = el.get("pedido", {})
            erro = self._validar_pedido(p)
            if erro:
                cod, msg = erro
                registros.append({"registro": {"status": "Erro", "codigo_erro": cod,
                                               "erros": [{"erro": msg}]}})
                continue
            novo = dict(p)
            novo["id"] = self.st.proximo_id("pedidos")
            novo["numero"] = self.st.proximo_numero_pedido()
            novo.setdefault("data_pedido", self.st.agora[:10])
            novo["nome"] = (p.get("cliente") or {}).get("nome")
            # chave de idempotência normalizada (dedupe por numero_ecommerce)
            novo["numero_ecommerce"] = p.get("numero_pedido_ecommerce")
            novo["valor"] = round(sum(float((it.get("item") or {}).get("quantidade", 0))
                                      * float((it.get("item") or {}).get("valor_unitario", 0))
                                      for it in p.get("itens", [])), 2)
            self.st.data["pedidos"].append(novo)
            # side effect documentado: atualizar_cliente default "S"
            cli = p.get("cliente") or {}
            if cli.get("atualizar_cliente", "S") == "S" and cli.get("codigo"):
                existente = next((c for c in self.st.data["contatos"]
                                  if str(c.get("codigo")) == str(cli["codigo"])), None)
                if existente is not None:
                    existente.update({k: v for k, v in cli.items() if k != "atualizar_cliente"})
                    self.st.salvar("contatos")
            registros.append({"registro": {"status": "OK", "id": novo["id"],
                                           "numero": novo["numero"]}})
        self.st.salvar("pedidos")
        return self._ok(registros=registros)

    def _validar_pedido(self, p: dict):
        cli = p.get("cliente") or {}
        if not cli.get("nome"):
            return 31, "O campo cliente.nome é obrigatório"
        if not p.get("itens"):
            return 31, "O campo itens é obrigatório"
        for it in p["itens"]:
            item = it.get("item") or {}
            for obr in ("descricao", "unidade", "quantidade", "valor_unitario"):
                if item.get(obr) in (None, ""):
                    return 31, f"O campo item.{obr} é obrigatório"
        chave = p.get("numero_pedido_ecommerce")
        if chave and any(x.get("numero_ecommerce") == chave for x in self.st.data["pedidos"]):
            return 30, f"Pedido com número {chave} já existe"
        if cli.get("codigo"):
            existe = any(str(c.get("codigo")) == str(cli["codigo"])
                         for c in self.st.data["contatos"])
            if not existe:
                return 30, f"Cliente com código {cli['codigo']} não encontrado"
        for it in p.get("itens", []):
            item = it.get("item") or {}
            prod = next((x for x in self.st.data["produtos"]
                         if (item.get("id_produto") and str(x.get("id")) == str(item["id_produto"]))
                         or (item.get("codigo") and str(x.get("codigo")) == str(item["codigo"]))), None)
            if prod is not None:
                est = next((e for e in self.st.data["estoques"]
                            if str(e.get("id")) == str(prod["id"])), None)
                saldo = (est or {}).get("saldo", 0)
                if float(saldo) < float(item.get("quantidade", 0)):
                    return 30, f"Produto {prod.get('codigo')} sem estoque disponível"
        if p.get("id_vendedor"):
            if not any(str(v.get("id")) == str(p["id_vendedor"]) for v in self.st.data["vendedores"]):
                return 30, "O ID do vendedor informado deve existir no sistema"
        return None


def _parse_form(body: bytes) -> Dict[str, str]:
    from urllib.parse import parse_qsl
    return dict(parse_qsl(body.decode("utf-8"), keep_blank_values=True))


class _Handler(BaseHTTPRequestHandler):
    api: MockAPI = None  # injetado pela fábrica
    state: MockState = None

    def log_message(self, *a):  # silêncio
        pass

    def do_POST(self):
        path = urlparse(self.path).path.lstrip("/")
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length)
        form = _parse_form(body)
        # log de TODA request (inclusive com falha injetada) — N3-R-MCK-06
        ep = self.api.por_path.get(path)
        self.state.log({"path": path,
                        "endpoint": ep[0] if ep else None,
                        "mutates": bool(ep and ep[1].get("risk") == "write"),
                        "form": dict(form)})
        # injeção de falhas dirigida por cenário (N3-R-MCK-05)
        acao = self._proxima_falha(path)
        if acao and acao != "ok":
            if acao == "http_500":
                self._responder(500, {"erro": "falha injetada"})
                return
            if acao.startswith("http_429"):
                partes = acao.split(":", 1)
                headers = {"Retry-After": partes[1]} if len(partes) > 1 else {}
                self._responder(429, {"erro": "rate limit injetado"}, headers)
                return
            if acao == "timeout":
                try:
                    import time
                    time.sleep(30)  # resposta que nunca chega (timeout do cliente)
                finally:
                    return
            if acao == "apply_then_drop":
                # duplicata de efeito: aplica a escrita e perde a resposta
                self.api.handle(path, form)
                self.state.log({"injecao": "apply_then_drop", "endpoint_path": path})
                self.connection.shutdown(2)
                self.connection.close()
                return
        status, doc = self.api.handle(path, form)
        self._responder(status, doc)

    def _proxima_falha(self, path: str) -> Optional[str]:
        self.state._recarregar_config()  # cenário pode injetar falhas a quente
        fila = self.state.faults.get(path)
        if not fila:
            return None
        acao = fila.pop(0)
        if not fila:
            del self.state.faults[path]
        with open(os.path.join(self.state.dir, "faults.json"), "w", encoding="utf-8") as f:
            json.dump(self.state.faults, f)
        return acao

    def _responder(self, status: int, doc: dict, headers: Optional[dict] = None):
        payload = json.dumps(doc, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


def criar_servidor(catalogo: dict, work_dir: str, token: str, porta: int = 0):
    """Sobe o mock em thread. Retorna (server, base_url, state)."""
    state = MockState(work_dir, token)
    api = MockAPI(catalogo, state)

    class Handler(_Handler):
        pass

    Handler.api = api
    Handler.state = state
    srv = ThreadingHTTPServer(("127.0.0.1", porta), Handler)
    srv.daemon_threads = True
    porta_real = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    return srv, f"http://127.0.0.1:{porta_real}/", state
