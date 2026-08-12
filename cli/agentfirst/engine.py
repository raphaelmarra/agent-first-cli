"""Engine: controlador FSM + planner + scorer ER + executor retentar_com
(bloco 06 — N3-R-ENG-xx), dirigida pelos artefatos (contrato N2 + catálogo +
envelope.schema). Nenhum identificador de endpoint/slot do caso concreto é
constante aqui (N3-R-ARQ-01/13): estados, transições, guardas, passos,
mapa_erros, gates, idempotência, payload do pivot e o próprio plano de
resolução derivam da ESTRUTURA dos dados (papéis de slot, roles do catálogo).

Vocabulário estrutural usado pela engine (genérico, não é identificador de caso):
- slot raiz: primeiro slot escalar `informable` obrigatório com `resolucao`
  (é o slot de match principal — no contrato de referência, o cliente);
- coleção: grupo de slots `<prefixo>[].*` (no contrato de referência, itens);
- cadastro: 2º endpoint de `resolucao` de um slot de match (leitura por id);
- herança: slot inferível não preenchido absorve o campo homônimo do cadastro;
- checagem derivável: slot `derivavel` com `resolucao` e `regra_falha` no
  formato "campo < slot" (mini-expressão parseada do contrato — decisão D-EXEC,
  a tipagem é pendência de formato do N2, L-N3-ENG-1/2);
- sugestão por histórico: slot inferível cujo 1º endpoint de resolucao exige id
  e cujo domínio tem endpoint de pesquisa no catálogo (último registro do raiz);
- ramo de cadastro: chave `ramo_*` de entity_resolution com payload_minimo;
- seleção de preço e budget concreto (2) — decisões D-EXEC (L-N3-ENG-5).
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional

from .artifacts import Catalogo, Contrato, EnvelopeSchema
from .emitter import Emissor
from .failpoints import failpoint
from .journal import EstadoRun, Journal, chave_escrita
from .transport import ResultadoTransporte, Transporte

BUDGET_CORRECAO = 2  # L-N3-ENG-5: faixa "2–3" do contrato → valor inicial 2 (bancada)


class ErroNegocioAPI(Exception):
    def __init__(self, endpoint: str, codigo_api, mensagem: str):
        super().__init__(mensagem)
        self.endpoint = endpoint
        self.codigo_api = codigo_api
        self.mensagem = mensagem


class FalhaProtocolo(Exception):
    def __init__(self, resultado: ResultadoTransporte):
        self.resultado = resultado


class EscritaIncerta(Exception):
    """Escrita sem resposta definitiva → a engine traduz no evento da FSM."""


class AbortarRun(Exception):
    """Emissão já feita pelo emissor; carrega o exit code."""
    def __init__(self, exit_code: int):
        self.exit_code = exit_code


@dataclass
class CandidatoER:
    dados: dict
    banda: str                     # auto_aceita | revisao_humana
    evidencias_concordantes: List[str] = field(default_factory=list)
    alternativos: List[dict] = field(default_factory=list)


class _Omit:
    pass


_OMIT = _Omit()


def _norm(nome: str) -> str:
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", nome).lower().replace("-", "_")


def canonico(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def calc_plano_hash(plano: dict) -> str:
    """SHA-256 do plano serializado canonicamente, sem o próprio campo
    (N3-R-SES-06; quem calcula é o runtime, nunca o modelo)."""
    base = {k: v for k, v in plano.items() if k != "plano_hash"}
    return hashlib.sha256(canonico(base).encode("utf-8")).hexdigest()


def extrair_lista(retorno: dict, lista_path: str) -> List[dict]:
    """'contatos[].contato' → [ {..}, ... ]"""
    colecao, item = lista_path.split("[].")
    return [el[item] for el in retorno.get(colecao) or [] if isinstance(el, dict) and item in el]


class Engine:
    def __init__(self, contrato: Contrato, catalogo: Catalogo,
                 schema: EnvelopeSchema, transporte: Transporte,
                 emissor: Emissor, token: str):
        self.c = contrato
        self.cat = catalogo
        self.schema = schema
        self.tr = transporte
        self.em = emissor
        self.token = token
        self.j: Optional[Journal] = None
        self.st: Optional[EstadoRun] = None

    # ---------------- vocabulário estrutural do contrato ----------------
    def slots_spec(self) -> List[dict]:
        return self.c.raw.get("slots") or []

    def slot_spec(self, nome: str) -> Optional[dict]:
        for s in self.slots_spec():
            if s.get("nome") == nome:
                return s
        return None

    def slot_raiz(self) -> Optional[dict]:
        for s in self.slots_spec():
            if s.get("classe") == "informable" and s.get("obrigatorio_no_pivot") \
                    and "[]" not in s.get("nome", "") and s.get("resolucao"):
                return s
        return None

    def colecao_prefixo(self) -> Optional[str]:
        for s in self.slots_spec():
            nome = s.get("nome", "")
            if "[]" in nome:
                return nome.split("[]")[0]
        return None

    def slot_match_colecao(self) -> Optional[dict]:
        """Slot de match da coleção: informable obrigatório com resolucao."""
        prefixo = self.colecao_prefixo()
        if not prefixo:
            return None
        for s in self.slots_spec():
            if s.get("nome", "").startswith(prefixo + "[]") \
                    and s.get("classe") == "informable" and s.get("resolucao"):
                return s
        return None

    def slot_checagem_derivavel(self) -> Optional[dict]:
        for s in self.slots_spec():
            if s.get("classe") == "derivavel" and s.get("resolucao") \
                    and s.get("regra_falha"):
                return s
        return None

    def passo(self, pid: str) -> dict:
        for p in self.c.raw["passos"]:
            if p.get("id") == pid:
                return p
        raise KeyError(pid)

    def endpoint_do_passo(self, pid: str) -> str:
        ch = self.passo(pid)["chamada"]
        return ch if isinstance(ch, str) else ch[0]

    @property
    def pivot_id(self) -> str:
        return self.c.raw["escopo"]["pivot"]

    def sub_pivot_id(self) -> Optional[str]:
        subs = (self.c.raw.get("escopo") or {}).get("sub_pivots") or []
        return subs[0]["id"] if subs else None

    def _endpoint_resolucao(self, slot_nome: str, idx: int) -> Optional[str]:
        s = self.slot_spec(slot_nome)
        res = (s or {}).get("resolucao") or []
        return self._endpoint_ref(res[idx]["endpoint"]) if idx < len(res) else None

    def _endpoint_ref(self, ref: str) -> str:
        """Resolve referência de endpoint do contrato ao id do catálogo,
        tolerando '_' ↔ '-' no segmento final (divergência de grafia entre
        contrato e modelos — registrada como L-EXEC)."""
        if ref in self.cat.endpoints:
            return ref
        candidatos = {ref.replace("-", "_"), ref.replace("_", "-")}
        for eid in self.cat.endpoints:
            if eid in candidatos:
                return eid
        for eid, ep in self.cat.endpoints.items():
            if ep["path"] == ref or str(ref).endswith(ep["path"]):
                return eid
        raise AbortarRun(self.em.erro_protocolo(
            "internal", f"endpoint fora do catálogo: {ref}"))

    # ---------------- invariantes + FSM ----------------
    def _transitar(self, guarda: str) -> None:
        """Assertions ligadas em produção (N3-R-ENG-03/18, N3-R-PER-12)."""
        fsm = self.c.raw["fsm"]
        estados = set(fsm["estados"].keys())
        de = self.st.fsm_estado
        if de not in estados:
            raise AbortarRun(self.em.erro_protocolo(
                "internal", f"invariante estado_declarado violada: {de}"))
        aresta = next((t for t in fsm["transicoes"]
                       if t["de"] == de and t["quando"] == guarda), None)
        if aresta is None:
            raise AbortarRun(self.em.erro_protocolo(
                "internal", f"transição não declarada: ({de}, {guarda}) — erro de programação"))
        self.j.append({"evento": "transicao", "de": de, "guarda": guarda,
                       "para": aresta["para"]})
        self.st.fsm_estado = aresta["para"]
        self.st.transicoes.append((de, guarda, aresta["para"]))

    def _sessao(self, estado: str) -> None:
        self.j.append({"evento": "sessao", "estado": estado})
        self.st.sessao = estado

    def _gravar_slots(self) -> None:
        self.j.append({"evento": "slots", "slots": dict(self.st.slots)})

    # ---------------- camada de API (parser de 2 camadas) ----------------
    def chamar_api(self, endpoint_id: str, params: Dict[str, str],
                   read_only: bool) -> dict:
        ep = self.cat.endpoints[endpoint_id]
        todos = {self.cat.raw["auth"]["param"]: self.token, "formato": "json"}
        todos.update({k: str(v) for k, v in params.items() if v is not None and v != ""})
        r = self.tr.chamar(endpoint_id, ep["path"], todos, read_only)
        if r.classe == "sucesso":
            return self._parse_negocio(endpoint_id, r)
        if r.incerto:
            raise EscritaIncerta()
        raise FalhaProtocolo(r)

    def _parse_negocio(self, endpoint_id: str, r: ResultadoTransporte) -> dict:
        ep = self.cat.endpoints[endpoint_id]
        env = self.cat.envelope
        try:
            doc = json.loads(r.corpo.decode("utf-8"))
            raiz = doc[env["root"]]
        except (ValueError, UnicodeDecodeError, KeyError, TypeError):
            raise FalhaProtocolo(ResultadoTransporte(classe="definitiva", kind="parse",
                                                     status=r.status))
        if raiz.get(env["status_field"]) != env["status_ok"]:
            cod = raiz.get(env["codigo_field"], 0)
            msgs = [e.get("erro", "") for e in raiz.get(env["erros_field"], []) if isinstance(e, dict)]
            raise ErroNegocioAPI(endpoint_id, cod, "; ".join(m for m in msgs if m) or f"erro {cod}")
        resp = ep.get("response") or {}
        if resp.get("erro_por_registro"):
            colecao, item = resp["registros"].split("[].")
            for el in raiz.get(colecao) or []:
                reg = el.get(item, {})
                st = reg.get(env["status_field"])
                if st is not None and st != env["status_ok"]:
                    cod = reg.get(env["codigo_field"], 0)
                    msgs = [e.get("erro", "") for e in reg.get(env["erros_field"], []) if isinstance(e, dict)]
                    raise ErroNegocioAPI(endpoint_id, cod, "; ".join(m for m in msgs if m) or f"erro {cod}")
        return raiz

    # ---------------- binding genérico por role do catálogo ----------------
    def _bind(self, endpoint_id: str, *, query=None, resolvido_id=None) -> Dict[str, str]:
        ep = self.cat.endpoints[endpoint_id]
        params: Dict[str, str] = {}
        for nome, spec in (ep.get("params") or {}).items():
            role = spec.get("role")
            if role == "query" and query is not None:
                params[nome] = str(query)
            elif role == "id" and resolvido_id is not None:
                params[nome] = str(resolvido_id)
            elif role == "slot_ref":
                val = self.st.slots.get(spec.get("slot"))
                if val is not None:
                    params[nome] = str(val)
            elif role == "chave_run":
                params[nome] = self.st.run_id
            elif role == "blocking_key":
                # blocking-key: valor de slot homônimo (ex.: cpf_cnpj), se houver
                for snome, sval in self.st.slots.items():
                    if isinstance(sval, str) and snome.endswith("." + _norm(nome)) and sval:
                        params[nome] = sval
        return params

    def _ler_com_cache(self, passo_id: str, endpoint_id: str,
                       params: Dict[str, str]) -> dict:
        """Leitura confirmada no journal é reusada no resume ('ações não
        reexecutam'); ausente → invocation recomeça (N3-R-ENG-08)."""
        chave = f"{passo_id}:{canonico(params)}"
        if chave in self.st.resultados:
            return self.st.resultados[chave]
        raiz = self.chamar_api(endpoint_id, params, read_only=True)
        self.j.append({"evento": "resultado", "passo": chave, "resultado": raiz})
        self.st.resultados[chave] = raiz
        return raiz

    # ---------------- scorer ER (N3-R-ENG-11/12): default conservador ------
    def _match_exato(self, cand: dict, query: str) -> bool:
        q = str(query).strip().lower()
        return any(cand.get(f) is not None and str(cand[f]).strip().lower() == q
                   for f in ("codigo", "cpf_cnpj", "gtin"))

    def _score(self, candidatos: List[dict], query: str) -> Optional[CandidatoER]:
        """auto SÓ com match exato de blocking-key única (1 candidato, zero
        alternativos); veto de Excluido; zero → None (rejeita)."""
        if not candidatos:
            return None
        exatos = [c for c in candidatos if self._match_exato(c, query)]
        if len(candidatos) == 1 and len(exatos) == 1:
            cand = exatos[0]
            if str(cand.get("situacao", "")).lower() in ("excluido", "e"):
                return CandidatoER(cand, "revisao_humana",
                                   ["match exato; veto: registro Excluido (nunca auto)"])
            return CandidatoER(cand, "auto_aceita", ["match exato de blocking-key única"])
        top = exatos[0] if exatos else candidatos[0]
        ev = ["match exato (pós-filtro)"] if exatos else ["match parcial — sem blocking-key"]
        return CandidatoER(top, "revisao_humana", ev,
                           [c for c in candidatos if c is not top])

    # ---------------- payload do pivot (dados do contrato) ----------------
    def _montar_payload_pivot(self, itens_resolvidos: List[dict]) -> dict:
        exemplo = (self.c.raw.get("payload_pivot") or {}).get("exemplo") or {}
        mapa: Dict[str, object] = {}
        for s in self.slots_spec():
            campo = s.get("pivot_campo")
            if campo and self.st.slots.get(s["nome"]) is not None:
                mapa[campo] = self.st.slots[s["nome"]]
        item_slot = self.slot_match_colecao()
        item_nome = item_slot["nome"].split("[].")[1] if item_slot else None
        chave_qtd = next((s["pivot_campo"] for s in self.slots_spec()
                          if s.get("nome", "").endswith("quantidade") and s.get("pivot_campo")), None)
        chave_vu = next((pc for s in self.slots_spec() for pc in [s.get("pivot_campo")]
                         if pc and "valor" in pc), None)

        def total() -> float:
            t = 0.0
            for it in itens_resolvidos:
                q = it.get(chave_qtd) or 0
                v = it.get(chave_vu) or 0
                t += float(q) * float(v)
            return round(t, 2)

        def walk(t, path: str, item: Optional[dict]):
            if isinstance(t, dict):
                out = {}
                for k, v in t.items():
                    p = f"{path}.{k}" if path else k
                    if isinstance(v, list) and v and isinstance(v[0], dict):
                        chave_lista = next(iter(v[0].keys()), "")
                        if chave_lista and self._eh_lista_de_itens(k, v[0][chave_lista], itens_resolvidos):
                            out[k] = [walk(v[0], "", it) for it in itens_resolvidos]
                            continue
                        if chave_lista and self._eh_lista_de_parcelas(k, v[0][chave_lista]):
                            tot = total()
                            out[k] = [walk(v[0], "", {"_total": tot})]
                            continue
                    fv = walk(v, p, item)
                    if fv is not _OMIT:
                        out[k] = fv
                return out
            if isinstance(t, list):
                return [walk(x, path, item) for x in t]
            if isinstance(t, str) and "WF-<16 hex>" in t:
                return t.replace("WF-<16 hex>", self.st.run_id)
            if t == "…" or t == 0:
                if item is not None:
                    if "_total" in item and path and path.split(".")[-1] == "valor":
                        return item["_total"]
                    if path in item:
                        return item[path]
                if path in mapa:
                    return mapa[path]
                return _OMIT
            return t

        return walk(exemplo, "", None)

    def _eh_lista_de_itens(self, nome: str, skeleton: dict, itens: List[dict]) -> bool:
        prefixo = self.colecao_prefixo()
        if not prefixo:
            return False
        # a lista de itens é aquela cujas folhas casam pivot_campos de slots da coleção
        campos = set()
        for s in self.slots_spec():
            if s.get("nome", "").startswith(prefixo + "[]"):
                for pc in ([s.get("pivot_campo")] if s.get("pivot_campo") else []):
                    campos.add(pc.split(".")[-1])
                for pc in (s.get("pivot_campos") or []):
                    campos.add(pc.split(".")[-1])
        return bool(campos & set(skeleton.keys()))

    def _eh_lista_de_parcelas(self, nome: str, skeleton: dict) -> bool:
        return "valor" in skeleton and not self._eh_lista_de_itens(nome, skeleton, [])

    # ==================================================================
    # Ciclo de vida do run
    # ==================================================================
    def iniciar(self, journal: Journal, slots: Dict[str, object],
                yes: bool = False, dry_run: bool = False) -> int:
        self.j = journal
        self.j.append({"evento": "abertura", "run_id": journal.run_id,
                       "contrato": self.c.identidade, "slots": slots,
                       "fsm_estado": "coletando", "sessao": "em_andamento"})
        self.st = self.j.estado()
        return self._loop(yes=yes, dry_run=dry_run)

    def retomar(self, journal: Journal, disposicao: Optional[dict],
                yes: bool, dry_run: bool) -> int:
        self.j = journal
        self.st = self.j.estado()
        if self.st.sessao not in ("em_andamento", "aguardando_disposicao"):
            raise AbortarRun(self.em.erro_negocio(
                "sessao.RUN_NAO_PENDENTE", "conflict",
                f"run {journal.run_id} está em estado '{self.st.sessao}' — não resumível",
                retentar_com=None))
        # identidade do contrato conferida no resume (N3-R-PER-09)
        reg = self.st.contrato or {}
        atual = self.c.identidade
        if reg.get("sha256") != atual["sha256"] or reg.get("id") != atual["id"]:
            raise AbortarRun(self.em.erro_protocolo(
                "usage", "resume recusado: contrato divergente do registrado no journal",
                details={"registrado": reg, "atual": atual}))
        # invariantes locais na reidratação (N3-R-PER-12): estado declarado e
        # toda transição registrada corresponde a uma aresta declarada
        fsm = self.c.raw["fsm"]
        estados = set(fsm["estados"].keys())
        if self.st.fsm_estado not in estados:
            raise AbortarRun(self.em.erro_protocolo(
                "internal",
                f"journal corrompido: estado não declarado na FSM: {self.st.fsm_estado}"))
        arestas = {(t["de"], t["quando"], t["para"]) for t in fsm["transicoes"]}
        for de, guarda, para in self.st.transicoes:
            if (de, guarda, para) not in arestas:
                raise AbortarRun(self.em.erro_protocolo(
                    "internal",
                    f"journal corrompido: transição sem aresta declarada: ({de}, {guarda}, {para})"))
        return self._loop(disposicao=disposicao, yes=yes, dry_run=dry_run)

    _codigo_saida: int = 0

    def _loop(self, disposicao: Optional[dict] = None, yes: bool = False,
              dry_run: bool = False) -> int:
        st = self.st
        try:
            if st.fsm_estado == "coletando":
                self._fase_coleta()
            if st.fsm_estado == "resolvendo":
                self._fase_resolucao()
                self._montar_plano(registrar=True)
                if dry_run:
                    return self._emitir_dry_run()
                self._transitar("slots_completos")  # resolvendo → aguardando_hitl
                if not yes:
                    self._sessao("aguardando_disposicao")
                    self.j.append({"evento": "encerramento", "estado": "aguardando_disposicao"})
                    return self.em.emitir(self._envelope_previa())
                # --yes conta como aprovação do plano_hash corrente (N3-R-SES-10-2)
                self.j.append({"evento": "aprovacao", "plano_hash": st.plano_hash,
                               "origem": "yes"})
                st.aprovado_hash = st.plano_hash
                self._transitar("humano_confirmou")  # → executando
            if st.fsm_estado == "aguardando_hitl":
                self._processar_disposicao(disposicao, yes)
                if st.fsm_estado == "aguardando_hitl" or st.sessao == "abortado":
                    return self._codigo_saida
                if st.fsm_estado == "resolvendo":
                    self._fase_resolucao()
                    self._montar_plano(registrar=True)
                    self._transitar("slots_completos")
                    self._sessao("aguardando_disposicao")
                    self.j.append({"evento": "encerramento", "estado": "aguardando_disposicao"})
                    return self.em.emitir(self._envelope_previa())
            if st.fsm_estado == "executando":
                self._fase_execucao()
            if st.fsm_estado == "incerto":
                self._fase_incerto()
            if st.fsm_estado == "verificado":
                return self._fase_verificacao()
            return self._codigo_saida
        except AbortarRun as e:
            return e.exit_code

    # ---------------- coletando ----------------
    def _fase_coleta(self) -> None:
        faltantes_info, faltantes_req = [], []
        for s in self.slots_spec():
            nome = s.get("nome", "")
            if "[]" in nome or not s.get("obrigatorio_no_pivot"):
                continue
            if s.get("classe") == "informable" and self.st.slots.get(nome) in (None, ""):
                faltantes_info.append(nome)
        prefixo = self.colecao_prefixo()
        if prefixo:
            itens = self.st.slots.get(prefixo) or []
            obrigatorios_item = any(
                s.get("obrigatorio_no_pivot") for s in self.slots_spec()
                if s.get("nome", "").startswith(prefixo + "[]"))
            if obrigatorios_item and not itens:
                faltantes_info.append(prefixo)
            for i, it in enumerate(itens):
                for s in self.slots_spec():
                    nome = s.get("nome", "")
                    if not nome.startswith(prefixo + "[]"):
                        continue
                    sub = nome.split("[].")[1]
                    if s.get("classe") == "requestable" and it.get(sub) in (None, ""):
                        faltantes_req.append(f"{prefixo}[{i}].{sub}")
        if faltantes_info:
            raise AbortarRun(self.em.erro_protocolo(
                "usage", f"slots obrigatórios ausentes: {', '.join(faltantes_info)}",
                hint="preencha as flags correspondentes (ver --help)"))
        if faltantes_req:
            flag = self._flag_colecao()
            raise AbortarRun(self.em.erro_negocio(
                "coleta.SLOT_REQUESTABLE_PENDENTE", "confirmation_required",
                f"slot(s) requestable sem valor e sem canal de pergunta: {', '.join(faltantes_req)}",
                hint=f"informe via flag: {flag} ... <subcampo>=<valor>", retentar_com=None))
        self._transitar("slots_completos")  # coletando → resolvendo

    def _flag_colecao(self) -> str:
        prefixo = self.colecao_prefixo() or "itens"
        if prefixo.endswith("ns"):
            return "--" + prefixo[:-2] + "m"
        return "--" + (prefixo[:-1] if prefixo.endswith("s") else prefixo)

    # ---------------- resolvendo ----------------
    def _fase_resolucao(self) -> None:
        try:
            self._resolver_raiz()
            self._resolver_colecao()
            self._resolver_inferidos()
        except ErroNegocioAPI as e:
            self._erro_de_negocio(endpoint=e.endpoint, codigo_api=e.codigo_api,
                                  mensagem=e.mensagem)
        except FalhaProtocolo as f:
            self._falha_protocolo(f.resultado)

    def _resolver_raiz(self) -> None:
        raiz = self.slot_raiz()
        if raiz is None:
            return
        nome = raiz["nome"]
        er = self.st.resultados.setdefault("_er", {})
        if nome in er:
            return
        query = self.st.slots.get(nome)
        ep_pesq = self._endpoint_resolucao(nome, 0)
        try:
            raiz_resp = self._ler_com_cache("R0", ep_pesq, self._bind(ep_pesq, query=query))
            candidatos = extrair_lista(raiz_resp, self.cat.endpoints[ep_pesq]["response"]["lista"])
        except ErroNegocioAPI as e:
            if str(e.codigo_api) != "20":
                raise
            candidatos = []  # vazio-significativo (cod 20 documentado)
        # blocking-key informada (ex.: código) participa do match exato
        bk = next((self.st.slots.get(s["nome"]) for s in self.slots_spec()
                   if s.get("nome", "").startswith(nome.split(".")[0] + ".")
                   and s["nome"] != nome and self.st.slots.get(s["nome"])), None)
        alvo = self._score(candidatos, bk or query)
        if alvo is None:
            # vazio-significativo → ramo de cadastro novo (sub-pivot do contrato)
            er[nome] = {"banda": "rejeita", "candidato": None, "alternativos": [],
                        "evidencias_concordantes": []}
            if self.sub_pivot_id():
                self.st.slots["_cadastro_novo"] = True
                self._gravar_slots()
            return
        er[nome] = {"banda": alvo.banda, "candidato": alvo.dados,
                    "alternativos": alvo.alternativos,
                    "evidencias_concordantes": alvo.evidencias_concordantes}
        ep_cad = self._endpoint_resolucao(nome, 1)
        if ep_cad:
            cad = self._ler_com_cache("R1", ep_cad,
                                      self._bind(ep_cad, resolvido_id=alvo.dados.get("id")))
            objeto = cad.get(self.cat.endpoints[ep_cad]["response"]["objeto"]) or {}
            er[nome]["cadastro"] = objeto
            self._herdar_do_cadastro(objeto)

    def _herdar_do_cadastro(self, cadastro: dict) -> None:
        for s in self.slots_spec():
            nome = s.get("nome", "")
            if s.get("classe") != "inferivel" or "[]" in nome:
                continue
            if self.st.slots.get(nome) is not None:
                continue
            if nome in cadastro and cadastro[nome] not in (None, ""):
                self.st.slots[nome] = cadastro[nome]
                self._registrar_inferido(nome, cadastro[nome],
                                         f"herdado do cadastro ({nome})")

    def _resolver_colecao(self) -> None:
        prefixo = self.colecao_prefixo()
        slot_match = self.slot_match_colecao()
        if not prefixo or not slot_match:
            return
        sub_nome = slot_match["nome"].split("[].")[1]
        er = self.st.resultados.setdefault("_er", {})
        itens_er = er.setdefault(prefixo, {})
        for i, item in enumerate(self.st.slots.get(prefixo) or []):
            chave = str(i)
            if chave in itens_er:
                continue
            query = item.get(sub_nome)
            ep_pesq = self._endpoint_resolucao(slot_match["nome"], 0)
            try:
                raiz_resp = self._ler_com_cache(f"C0[{i}]", ep_pesq,
                                                self._bind(ep_pesq, query=query))
                candidatos = extrair_lista(raiz_resp, self.cat.endpoints[ep_pesq]["response"]["lista"])
            except ErroNegocioAPI as e:
                if str(e.codigo_api) != "20":
                    raise
                candidatos = []  # vazio-significativo
            alvo = self._score(candidatos, query)
            if alvo is None:
                dominio = sub_nome.lower()
                raise AbortarRun(self.em.erro_negocio(
                    f"{dominio}.NAO_ENCONTRADO", "not_found",
                    f"{sub_nome} '{query}' não encontrado e não há inclusão no escopo (L-CP-2)",
                    hint="cadastre o registro manualmente no ERP e retente",
                    campo=f"{prefixo}[{i}].{sub_nome}", recebido=str(query),
                    retentar_com=None))
            dados = dict(alvo.dados)
            if dados.get("tipoVariacao") == "P":
                dados, alvo = self._resolver_variacao(dados, query, i, slot_match)
            cadastro = {}
            ep_cad = self._endpoint_resolucao(slot_match["nome"], 1)
            if ep_cad:
                raiz_o = self._ler_com_cache(f"C1[{i}]", ep_cad,
                                             self._bind(ep_cad, resolvido_id=dados.get("id")))
                cadastro = raiz_o.get(self.cat.endpoints[ep_cad]["response"]["objeto"]) or {}
            itens_er[chave] = {"banda": alvo.banda, "candidato": dados,
                               "alternativos": alvo.alternativos,
                               "evidencias_concordantes": alvo.evidencias_concordantes,
                               "cadastro": cadastro}

    def _resolver_variacao(self, pai: dict, query: str, i: int, slot_match: dict):
        """tipoVariacao=P exige match na VARIAÇÃO, nunca no pai (N3-R-ENG-12)."""
        ep_cad = self._endpoint_resolucao(slot_match["nome"], 1)
        raiz_o = self._ler_com_cache(f"C1[{i}].pai", ep_cad,
                                     self._bind(ep_cad, resolvido_id=pai.get("id")))
        obj = raiz_o.get(self.cat.endpoints[ep_cad]["response"]["objeto"]) or {}
        variacoes = [v.get("variacao", v) for v in obj.get("variacoes") or []]
        exatas = [v for v in variacoes
                  if str(v.get("codigo", "")).strip().lower() == str(query).strip().lower()]
        if len(exatas) == 1:
            dados = dict(pai)
            dados.update(exatas[0])
            dados["tipoVariacao"] = "V"
            return dados, CandidatoER(dados, "auto_aceita",
                                      ["match exato na variação (tipoVariacao=P → nunca no pai)"])
        return pai, CandidatoER(pai, "revisao_humana",
                                ["tipoVariacao=P exige match na variação; nenhuma exata"],
                                variacoes)

    def _resolver_inferidos(self) -> None:
        prefixo = self.colecao_prefixo()
        er = self.st.resultados.get("_er", {})
        itens = self.st.slots.get(prefixo) if prefixo else None
        if prefixo and itens:
            for i, item in enumerate(itens):
                entry = (er.get(prefixo) or {}).get(str(i))
                if not entry:
                    continue
                cand, cadastro = entry["candidato"], entry.get("cadastro") or {}
                self._inferir_item(i, item, cand, cadastro, prefixo)
                self._checagem_derivavel(item, cand, i)
        # slots inferíveis escalares ainda vagos: sugestão por histórico
        for s in self.slots_spec():
            nome = s.get("nome", "")
            if s.get("classe") != "inferivel" or "[]" in nome:
                continue
            if self.st.slots.get(nome) not in (None, ""):
                continue
            if s.get("decisao") == "omitir":
                continue
            self._sugerir_por_historico(s)

    def _inferir_item(self, i: int, item: dict, cand: dict, cadastro: dict,
                      prefixo: str) -> None:
        for s in self.slots_spec():
            nome = s.get("nome", "")
            if not nome.startswith(prefixo + "[]") or s.get("classe") != "inferivel":
                continue
            sub = nome.split("[].")[1]
            if item.get(sub) not in (None, ""):
                continue
            valor, prov = self._inferir_subcampo(sub, cand, cadastro)
            if valor is not None:
                item[sub] = valor
                ref_lacuna = f" [{s['lacuna']} — inferido]" if s.get("lacuna") else ""
                self._registrar_inferido(f"{prefixo}[{i}].{sub}", valor, prov + ref_lacuna)

    def _inferir_subcampo(self, sub: str, cand: dict, cadastro: dict):
        """Convenções do contrato (D-EXEC): campo homônimo do cadastro;
        'descricao' ← campo nome; preço ← preco_promocional se != 0 senão preco (D-3)."""
        if sub in cadastro and cadastro[sub] not in (None, ""):
            return cadastro[sub], f"cadastro ({sub})"
        if sub == "descricao" and cadastro.get("nome"):
            return cadastro["nome"], "cadastro (nome)"
        if "valor" in sub or "preco" in sub:
            prom = float(cadastro.get("preco_promocional") or cand.get("preco_promocional") or 0)
            base = cadastro.get("preco", cand.get("preco"))
            valor = prom if prom != 0 else base
            if valor is not None:
                return valor, "sugerido da pesquisa de preços (promocional se != 0, senão base — D-3)"
        return None, None

    def _checagem_derivavel(self, item: dict, cand: dict, i: int) -> None:
        """Slot derivavel com regra_falha 'campo < subcampo' (mini-expressão do
        contrato — D-EXEC): ex. saldo < quantidade → erro needs_confirmation."""
        s = self.slot_checagem_derivavel()
        if s is None:
            return
        m = re.search(r"(\w+)\s*<\s*(\w+)", s.get("regra_falha", ""))
        if not m:
            return
        campo_resp, campo_item = m.group(1), m.group(2)
        ep = self._endpoint_ref(s["resolucao"][0]["endpoint"])
        if ep not in self.cat.endpoints or cand.get("id") is None:
            return
        raiz_resp = self._ler_com_cache(f"D[{i}]", ep, self._bind(ep, resolvido_id=cand["id"]))
        obj = raiz_resp.get(self.cat.endpoints[ep]["response"]["objeto"]) or {}
        saldo = obj.get(campo_resp)
        if saldo is None:
            return
        if float(saldo) < float(item.get(campo_item, 0)):
            entrada = self._entrada_mapa_por_campo(item, i)
            self._erro_de_negocio(entrada=entrada, mensagem=(
                f"{campo_resp} insuficiente: {saldo} < {item.get(campo_item)}"))

    def _entrada_mapa_por_campo(self, item: dict, i: int) -> dict:
        prefixo = self.colecao_prefixo() or ""
        for e in self.c.raw.get("mapa_erros") or []:
            if str(e.get("campo", "")).startswith(prefixo + "[]"):
                return e
        return {"codigo_n2": "generico.ERRO_NAO_MAPEADO", "kind": "internal",
                "retentar_com": None}

    def _sugerir_por_historico(self, slot: dict) -> None:
        """Slot inferível cujo 1º endpoint de resolucao exige id: busca o
        registro mais recente do raiz no domínio e herda o campo homônimo."""
        raiz = self.slot_raiz()
        res = slot.get("resolucao") or []
        if not raiz or not res:
            return
        ep_obter = res[0]["endpoint"]
        if ep_obter not in self.cat.endpoints:
            return
        dominio = ep_obter.split(".")[2] if ep_obter.count(".") >= 3 else ""
        ep_pesq = next((eid for eid, ep in self.cat.endpoints.items()
                        if eid.split(".")[2] == dominio and ep.get("forma") == "pesquisa"
                        and any(p.get("role") == "query" for p in (ep.get("params") or {}).values())),
                       None)
        if not ep_pesq:
            return
        query = self.st.slots.get(raiz["nome"])
        try:
            raiz_resp = self._ler_com_cache(f"H0.{slot['nome']}", ep_pesq,
                                            self._bind(ep_pesq, query=query))
        except (ErroNegocioAPI, FalhaProtocolo):
            return
        registros = extrair_lista(raiz_resp, self.cat.endpoints[ep_pesq]["response"]["lista"])
        if not registros:
            return
        try:
            raiz_o = self._ler_com_cache(f"H1.{slot['nome']}", ep_obter,
                                         self._bind(ep_obter, resolvido_id=registros[0].get("id")))
        except (ErroNegocioAPI, FalhaProtocolo):
            return
        obj = raiz_o.get(self.cat.endpoints[ep_obter]["response"]["objeto"]) or {}
        valor = obj.get(slot["nome"])
        if valor not in (None, ""):
            self.st.slots[slot["nome"]] = valor
            lac = "/".join(slot.get("lacunas") or []) or slot.get("lacuna", "")
            self._registrar_inferido(slot["nome"], valor,
                                     f"sugerido do último registro do raiz [{lac} — vocab não confirmado]")

    def _registrar_inferido(self, campo: str, valor, proveniencia: str) -> None:
        inf = self.st.resultados.setdefault("_inferidos", [])
        if not any(e["campo"] == campo for e in inf):
            inf.append({"campo": campo, "valor": valor, "proveniencia": proveniencia})

    # ---------------- plano / prévia ----------------
    def _montar_plano(self, registrar: bool = True) -> None:
        st = self.st
        er = st.resultados.get("_er", {})
        prefixo = self.colecao_prefixo()
        raiz = self.slot_raiz()
        itens_resolvidos = []
        if prefixo:
            for i, item in enumerate(st.slots.get(prefixo) or []):
                entry = (er.get(prefixo) or {}).get(str(i), {})
                cand = entry.get("candidato") or {}
                resolv = {}
                for s in self.slots_spec():
                    nome = s.get("nome", "")
                    if not nome.startswith(prefixo + "[]"):
                        continue
                    sub = nome.split("[].")[1]
                    for pc in (s.get("pivot_campos") or ([s["pivot_campo"]] if s.get("pivot_campo") else [])):
                        folha = pc.split(".")[-1]
                        if folha.startswith("id_"):
                            resolv[pc] = cand.get("id")
                        elif folha == "codigo":
                            resolv[pc] = cand.get("codigo")
                        else:
                            resolv[pc] = item.get(sub)
                itens_resolvidos.append(resolv)
        pivots = []
        if st.slots.get("_cadastro_novo") and self.sub_pivot_id():
            pivots.append({"passo": self.sub_pivot_id(),
                           "endpoint": self.endpoint_do_passo(self.sub_pivot_id()),
                           "resumo": f"Cadastra '{st.slots.get(raiz['nome'])}' (inexistente — ramo de cadastro)",
                           "payload": self._payload_sub_pivot()})
        payload_pivot = self._montar_payload_pivot(itens_resolvidos)
        raiz_er = er.get(raiz["nome"]) if raiz else None
        if raiz_er and raiz_er.get("candidato"):
            chave_obj = next(iter(payload_pivot.keys()), None)
            # atualiza o bloco do objeto do raiz no payload com o match
            for k, v in payload_pivot.items():
                if isinstance(v, dict) and "nome" in v:
                    v["nome"] = raiz_er["candidato"].get("nome", v.get("nome"))
                    if raiz_er["candidato"].get("codigo"):
                        v["codigo"] = raiz_er["candidato"]["codigo"]
        pivots.append({"passo": self.pivot_id,
                       "endpoint": self.endpoint_do_passo(self.pivot_id),
                       "resumo": self._resumo_pivot(payload_pivot, itens_resolvidos),
                       "payload": payload_pivot})
        matches = []
        if raiz and raiz_er:
            matches.append({"slot": raiz["nome"].split(".")[0],
                            "candidato": raiz_er.get("candidato")
                            or {"nome": st.slots.get(raiz["nome"]), "cadastro_novo": True},
                            "evidencias_concordantes": raiz_er.get("evidencias_concordantes", []),
                            "evidencias_discordantes": [],
                            "alternativos": raiz_er.get("alternativos", [])})
        if prefixo:
            sub_match = (self.slot_match_colecao() or {}).get("nome", "x[].y").split("[].")[1]
            for i, entry in (er.get(prefixo) or {}).items():
                matches.append({"slot": f"{prefixo}[{i}].{sub_match}",
                                "candidato": entry.get("candidato"),
                                "evidencias_concordantes": entry.get("evidencias_concordantes", []),
                                "evidencias_discordantes": [],
                                "alternativos": entry.get("alternativos", [])})
        side_effects = [f"{se['campo']} neutralizado ({se['motivo']})"
                        for se in (self.passo(self.pivot_id).get("side_effects_neutralizados") or [])]
        lacunas = list(st.resultados.get("_lacunas", []))
        for s in self.slots_spec():
            if s.get("decisao") == "omitir" and st.slots.get(s["nome"]) in (None, ""):
                lacunas.append(f"{s['nome']} omitida (default do ERP indocumentado — {s.get('lacuna', 'lacuna')})")
        plano = {"pivots": pivots, "matches": matches,
                 "inferidos": st.resultados.get("_inferidos", []),
                 "side_effects_neutralizados": side_effects,
                 "lacunas_assumidas": lacunas,
                 "chave_idempotencia": st.run_id}
        plano["plano_hash"] = calc_plano_hash(plano)
        st.plano = plano
        st.plano_hash = plano["plano_hash"]
        if registrar:
            self._gravar_slots()  # slots inferidos/sugeridos entram no journal
            self.j.append({"evento": "contexto", "dados": {
                k: st.resultados.get(k) for k in ("_er", "_inferidos", "_lacunas")}})
            self.j.append({"evento": "previa", "plano": plano, "plano_hash": plano["plano_hash"]})

    def _payload_sub_pivot(self) -> dict:
        """Payload mínimo do ramo de cadastro (dado: entity_resolution.ramo_*)."""
        er_spec = self.c.raw.get("entity_resolution") or {}
        ramo = next((v for k, v in er_spec.items() if k.startswith("ramo_")), {})
        raiz = self.slot_raiz()
        payload = {}
        for k, v in (ramo.get("payload_minimo") or {}).items():
            payload[k] = self.st.slots.get(raiz["nome"]) if v == "…" and raiz else v
        for m in ramo.get("campos_marcados") or []:
            lac = self.st.resultados.setdefault("_lacunas", [])
            texto = f"{m['campo']} — {m['motivo']}"
            if texto not in lac:
                lac.append(texto)
        return payload

    def _resumo_pivot(self, payload: dict, itens: List[dict]) -> str:
        raiz = self.slot_raiz()
        rotulo = "?"
        if raiz:
            bloco = next((v for v in payload.values() if isinstance(v, dict) and "nome" in v), {})
            rotulo = bloco.get("nome", "?")
        partes = []
        for it in itens:
            q = next((v for k, v in it.items() if k.endswith("quantidade")), "?")
            cod = next((v for k, v in it.items() if k.endswith("codigo")), "?")
            partes.append(f"{q}x {cod}")
        return f"Cria {self.pivot_id} para {rotulo}: {', '.join(partes)}; chave {self.st.run_id}"

    def _envelope_previa(self) -> dict:
        return {"outcome": "previa", "plano": self.st.plano,
                "comandos": ["confirmar", "corrigir", "trocar-candidato", "cancelar"],
                "expira_em": "qualquer mudança de slot/contexto invalida a prévia — mecanismo executável: plano_hash"}

    def _emitir_dry_run(self) -> int:
        self.j.append({"evento": "encerramento", "estado": "concluido"})
        pid = self.pivot_id
        return self.em.emitir({"outcome": "dry_run", "plano": self.st.plano,
                               "fronteira": f"parou antes de {pid} ({self.endpoint_do_passo(pid)}); nenhuma escrita enviada"})

    # ---------------- disposição HITL ----------------
    def _processar_disposicao(self, disposicao: Optional[dict], yes: bool) -> None:
        st = self.st
        if yes:
            self.j.append({"evento": "aprovacao", "plano_hash": st.plano_hash, "origem": "yes"})
            st.aprovado_hash = st.plano_hash
            self._transitar("humano_confirmou")
            self._codigo_saida = 0
            return
        if disposicao is None:
            self._codigo_saida = self.em.emitir(self._envelope_previa())  # freeze contínuo
            return
        tipo = disposicao.get("tipo")
        if tipo == "cancelar":
            self._sessao("abortado")
            self.j.append({"evento": "encerramento", "estado": "abortado",
                           "motivo": disposicao.get("motivo")})
            self._codigo_saida = self.em.emitir(
                {"outcome": "ok", "dados": {"run_id": st.run_id, "status": "abortado"}})
            return
        if tipo == "confirmar":
            hash_emitido = self._hash_previa_emitida()
            self._montar_plano(registrar=False)  # recalcula do contexto corrente
            if st.plano_hash != hash_emitido:
                # prévia stale: recusa a aprovação e re-emite (N3-R-SES-07)
                self.j.append({"evento": "previa", "plano": st.plano,
                               "plano_hash": st.plano_hash, "motivo": "stale_reemitida"})
                self._codigo_saida = self.em.emitir(self._envelope_previa())
                return
            self.j.append({"evento": "aprovacao", "plano_hash": st.plano_hash,
                           "origem": "disposicao"})
            st.aprovado_hash = st.plano_hash
            self._transitar("humano_confirmou")  # → executando
            self._codigo_saida = 0
            return
        if tipo == "corrigir":
            self._aplicar_correcao(disposicao["campo"], disposicao["valor"])
            self._transitar("humano_rejeitou")  # → resolvendo
            self._codigo_saida = 0
            return
        if tipo == "trocar-candidato":
            self._aplicar_troca_candidato(disposicao["slot"], disposicao["candidato"])
            self._transitar("humano_rejeitou")
            self._codigo_saida = 0
            return
        raise AbortarRun(self.em.erro_protocolo(
            "usage", f"disposição fora do enum: {tipo}",
            hint="confirmar | corrigir | trocar-candidato | cancelar"))

    def _hash_previa_emitida(self) -> Optional[str]:
        for ev in reversed(self.j.linhas()):
            if ev.get("evento") == "previa" and "motivo" not in ev:
                return ev.get("plano_hash")
        return None

    def _aplicar_correcao(self, campo: str, valor) -> None:
        slots = self.st.slots
        prefixo = self.colecao_prefixo()
        m = prefixo and re.match(rf"^{re.escape(prefixo)}\[(\d+)\]\.(\w+)$", campo)
        if m:
            i, sub = int(m.group(1)), m.group(2)
            itens = slots.get(prefixo) or []
            if i >= len(itens):
                raise AbortarRun(self.em.erro_protocolo("usage", f"campo inexistente: {campo}"))
            espec = self.slot_spec(f"{prefixo}[].{sub}")
            if espec is None:
                raise AbortarRun(self.em.erro_protocolo("usage", f"campo inexistente: {campo}"))
            if espec.get("classe") in ("requestable", "informable"):
                try:
                    valor = float(valor)
                except (TypeError, ValueError):
                    pass
            itens[i][sub] = valor
        else:
            if self.slot_spec(campo) is None:
                raise AbortarRun(self.em.erro_protocolo("usage", f"campo inexistente: {campo}"))
            slots[campo] = valor
        # mutação de slot invalida a prévia: zera contexto derivado (N3-R-SES-08)
        for k in ("_er", "_inferidos", "_lacunas"):
            self.st.resultados.pop(k, None)
        self.j.append({"evento": "contexto", "dados": {k: {} for k in ("_er", "_inferidos", "_lacunas")}})
        self._gravar_slots()

    def _aplicar_troca_candidato(self, slot: str, candidato) -> None:
        er = self.st.resultados.get("_er", {})
        raiz = self.slot_raiz()
        alvo = None
        if raiz and slot in (raiz["nome"], raiz["nome"].split(".")[0]):
            alvo = er.get(raiz["nome"])
        else:
            prefixo = self.colecao_prefixo()
            m = prefixo and re.match(rf"^{re.escape(prefixo)}\[(\d+)\]\.(\w+)$", slot)
            if m:
                alvo = (er.get(prefixo) or {}).get(m.group(1))
        if alvo is None:
            raise AbortarRun(self.em.erro_protocolo("usage", f"slot sem match para troca: {slot}"))
        escolhido = next((a for a in alvo.get("alternativos") or []
                          if str(a.get("id")) == str(candidato)
                          or str(a.get("codigo")) == str(candidato)), None)
        if escolhido is None:
            raise AbortarRun(self.em.erro_protocolo(
                "usage", f"candidato não está entre os alternativos: {candidato}"))
        alvo["candidato"] = escolhido
        alvo["alternativos"] = []
        alvo["evidencias_concordantes"] = ["candidato escolhido por disposição humana (trocar-candidato)"]
        self.j.append({"evento": "contexto", "dados": {"_er": er}})

    # ---------------- executando ----------------
    def _fase_execucao(self) -> None:
        for pv in self.st.plano["pivots"]:
            if self.st.fsm_estado != "executando":
                return  # passou a incerto — recovery é a fase seguinte do loop
            self._executar_escrita(pv)
        if self.st.fsm_estado == "executando":
            self._transitar("escrita_confirmada")  # executando → verificado

    def _executar_escrita(self, pivot: dict) -> None:
        passo = pivot["passo"]
        chave = chave_escrita(self.st.run_id, passo)
        reg = self.st.escritas.get(chave)
        if reg and reg.get("status") == "confirmado":
            return  # ação confirmada nunca reexecuta (N3-R-ENG-08/09)
        if reg and reg.get("status") in ("pendente", "incerto"):
            self._recuperar_escrita(pivot, chave)
            return
        payload = pivot.get("payload") or {}
        # write-ahead: intenção persistida ANTES do efeito (N3-R-PER-04)
        self.j.append({"evento": "intencao_escrita", "passo": passo, "chave": chave,
                       "endpoint": pivot["endpoint"], "payload": payload})
        self.st.escritas[chave] = {"status": "pendente", "passo": passo, "payload": payload}
        self._enviar_escrita(pivot, chave, payload)

    def _enviar_escrita(self, pivot: dict, chave: str, payload: dict) -> None:
        ep = self.cat.endpoints[pivot["endpoint"]]
        envelope_api = json.dumps(
            {ep["wrapper_lista"]: [{ep["wrapper_item"]: payload}]}, ensure_ascii=False)
        try:
            raiz = self.chamar_api(pivot["endpoint"], {ep["payload_param"]: envelope_api},
                                   read_only=False)
            failpoint("after_http_send")  # enviado, resultado ainda não persistido
        except EscritaIncerta:
            self.j.append({"evento": "efeito", "chave": chave, "passo": pivot["passo"],
                           "status": "incerto"})
            self.st.escritas[chave]["status"] = "incerto"
            self._transitar("timeout_sem_resposta")  # executando → incerto
            return
        except ErroNegocioAPI as e:
            self._erro_de_negocio(endpoint=e.endpoint, codigo_api=e.codigo_api,
                                  mensagem=e.mensagem, pivot=pivot, chave=chave,
                                  payload=payload)
            return
        except FalhaProtocolo as f:
            self._falha_protocolo(f.resultado)
        resp = ep["response"]
        colecao, item = resp["registros"].split("[].")
        registros = [el[item] for el in raiz.get(colecao) or []]
        reg0 = registros[0] if registros else {}
        resposta = {"id": reg0.get(resp.get("id_field", "id"))}
        for extra in resp.get("campos_extra") or []:
            if reg0.get(extra) is not None:
                resposta[extra] = reg0[extra]
        self.j.append({"evento": "efeito", "chave": chave, "passo": pivot["passo"],
                       "status": "confirmado", "resposta": resposta})
        self.st.escritas[chave].update({"status": "confirmado", "resposta": resposta})

    # ---------------- incerto / busca de conteúdo ----------------
    def _recuperacao(self, passo: str) -> Optional[dict]:
        for r in self.c.raw.get("recuperacao_incerto") or []:
            alvo = r.get("pivot")
            alvos = alvo if isinstance(alvo, list) else [alvo]
            if any(str(a).split()[0].strip() == passo for a in alvos):
                return r
        return None

    def _recuperar_escrita(self, pivot: dict, chave: str) -> None:
        rec = self._recuperacao(pivot["passo"])
        if rec is None or (rec.get("busca_conteudo") or {}).get("status") == "nao_modelada":
            # busca_inconclusiva → escala HITL, NUNCA reenvio cego (N3-R-ENG-05)
            if self.st.fsm_estado == "executando":
                self._transitar("timeout_sem_resposta")
            self._transitar("busca_inconclusiva")  # incerto → aguardando_hitl
            self._sessao("aguardando_disposicao")
            self.j.append({"evento": "encerramento", "estado": "aguardando_disposicao"})
            raise AbortarRun(self.em.emitir(self._envelope_previa()))
        if self.st.fsm_estado == "executando":
            self._transitar("timeout_sem_resposta")  # → incerto
        busca = rec["busca_conteudo"]
        ep_id = self._endpoint_ref(busca["endpoint"])
        params = self._params_busca(busca.get("parametro", ""))
        try:
            raiz = self.chamar_api(ep_id, params, read_only=True)
            encontrados = extrair_lista(raiz, self.cat.endpoints[ep_id]["response"]["lista"])
        except ErroNegocioAPI as e:
            if str(e.codigo_api) == "20":
                encontrados = []
            else:
                self._erro_de_negocio(endpoint=e.endpoint, codigo_api=e.codigo_api,
                                      mensagem=e.mensagem)
                return
        except FalhaProtocolo as f:
            # busca esgotada em protocolo: permanece incerto + HITL (L-N3-ENG-4)
            r = f.resultado
            self._sessao("aguardando_disposicao")
            self.j.append({"evento": "encerramento", "estado": "aguardando_disposicao"})
            raise AbortarRun(self.em.erro_protocolo(
                r.kind or "unavailable",
                "busca de conteúdo falhou em protocolo; run permanece em incerto — NUNCA reenvio sem busca",
                hint="retome com --resume após restabelecer a API",
                details={"endpoint": ep_id}))
        if encontrados:
            adotado = encontrados[0]
            resposta = {"id": adotado.get("id")}
            if adotado.get("numero") is not None:
                resposta["numero"] = adotado["numero"]
            self.j.append({"evento": "efeito", "chave": chave, "passo": pivot["passo"],
                           "status": "confirmado", "resposta": resposta,
                           "via": "busca_conteudo"})
            self.st.escritas[chave].update({"status": "confirmado", "resposta": resposta})
            self._transitar("busca_encontrou")  # incerto → verificado
            return
        # busca_vazia → reenvia com a MESMA chave (N3-R-ENG-07)
        self._transitar("busca_vazia")  # incerto → executando
        payload = self.st.escritas[chave].get("payload") or pivot.get("payload") or {}
        self._enviar_escrita(pivot, chave, payload)
        if self.st.escritas.get(chave, {}).get("status") == "confirmado":
            self._transitar("escrita_confirmada")

    def _fase_incerto(self) -> None:
        for pv in self.st.plano["pivots"]:
            chave = chave_escrita(self.st.run_id, pv["passo"])
            reg = self.st.escritas.get(chave)
            if reg and reg.get("status") != "confirmado":
                self._recuperar_escrita(pv, chave)
                if self.st.fsm_estado != "incerto":
                    return

    def _endpoint_ref_busca(self, ref: str) -> str:
        return self._endpoint_ref(ref)

    def _params_busca(self, parametro: str) -> Dict[str, str]:
        """'numeroEcommerce=<chave WF do run>' / 'pesquisa=<nome>&cpf_cnpj=<doc>'."""
        raiz = self.slot_raiz()
        params: Dict[str, str] = {}
        for par in parametro.split("&"):
            if "=" not in par:
                continue
            k, v = par.split("=", 1)
            v = v.strip()
            if v.startswith("<chave"):
                params[k] = self.st.run_id
            elif v == "<nome>" and raiz:
                params[k] = str(self.st.slots.get(raiz["nome"], ""))
            elif v == "<doc>":
                doc = raiz and self.st.slots.get(raiz["nome"].split(".")[0] + ".cpf_cnpj")
                if doc:
                    params[k] = str(doc)
            elif v and not v.startswith("<"):
                params[k] = v
        return params

    # ---------------- erros de negócio / mapa_erros ----------------
    def _classificar_mapa(self, endpoint: Optional[str], codigo_api, mensagem: str) -> dict:
        fallback = None
        for e in self.c.raw.get("mapa_erros") or []:
            eps = e.get("endpoint")
            eps_lista = eps if isinstance(eps, list) else [eps]
            if "todos" not in eps_lista and endpoint not in eps_lista:
                continue
            if e.get("codigo_api") != "qualquer" and str(e.get("codigo_api")) != str(codigo_api):
                continue
            padrao = e.get("padrao_mensagem")
            if padrao == "não_mapeado":
                fallback = fallback or e
                continue
            if padrao and self._padrao_casa(str(padrao), mensagem):
                return e  # match específico (endpoint, código, padrão) vence o fallback
        return fallback or {"codigo_n2": "generico.ERRO_NAO_MAPEADO", "kind": "internal",
                            "retentar_com": None}

    @staticmethod
    def _padrao_casa(padrao: str, mensagem: str) -> bool:
        partes = [p.strip().lower() for p in padrao.split("...") if p.strip()]
        msg = mensagem.lower()
        return bool(partes) and all(p in msg for p in partes)

    def _erro_de_negocio(self, endpoint: Optional[str] = None, codigo_api=None,
                         mensagem: str = "", pivot: Optional[dict] = None,
                         chave: Optional[str] = None, payload: Optional[dict] = None,
                         entrada: Optional[dict] = None) -> None:
        if entrada is None:
            entrada = self._classificar_mapa(endpoint, codigo_api, mensagem)
        codigo_n2 = entrada.get("codigo_n2", "generico.ERRO_NAO_MAPEADO")
        kind = entrada.get("kind", "internal")
        retentar = entrada.get("retentar_com", None)
        if isinstance(retentar, dict) and retentar.get("aplicabilidade") == "machine_applicable":
            if not self._placeholders_resolviveis(retentar):
                # placeholder não resolvível → needs_confirmation (N3-R-ENG-14)
                retentar = dict(retentar, aplicabilidade="needs_confirmation")
            elif pivot is not None and self.st.tentativas_correcao < BUDGET_CORRECAO \
                    and self._aplicar_retentar_com(entrada, pivot, chave, payload):
                return
        self._sessao("falho")
        self.j.append({"evento": "encerramento", "estado": "falho", "codigo": codigo_n2})
        raise AbortarRun(self.em.erro_negocio(
            codigo_n2, kind, mensagem,
            hint=entrada.get("sugestao") or entrada.get("acao"),
            campo=entrada.get("campo"),
            sugestao=entrada.get("sugestao"),
            details={"codigo_api": codigo_api, "endpoint": endpoint},
            retentar_com=retentar))

    def _placeholders_resolviveis(self, retentar: dict) -> bool:
        return all(ph == "<nome>" for ph in re.findall(r"<[^>]+>", canonico(retentar)))

    def _aplicar_retentar_com(self, entrada: dict, pivot: dict, chave: str,
                              payload: dict) -> bool:
        """Executor machine_applicable (N3-R-ENG-14): padrão estrutural
        'executar: [<pesquisa de re-resolução>]' → re-resolve o raiz; vazio →
        sub-pivot de cadastro; retenta o pivot com a MESMA chave."""
        patch = (entrada.get("retentar_com") or {}).get("patch") or {}
        executar = patch.get("executar") or []
        if not any("pesquisa" in str(x) for x in executar):
            return False
        raiz = self.slot_raiz()
        if raiz is None:
            return False
        self.st.tentativas_correcao += 1
        self.j.append({"evento": "correcao", "codigo": entrada.get("codigo_n2")})
        ep_pesq = self._endpoint_resolucao(raiz["nome"], 0)
        query = self.st.slots.get(raiz["nome"])
        try:
            raiz_resp = self.chamar_api(ep_pesq, self._bind(ep_pesq, query=query),
                                        read_only=True)
            candidatos = extrair_lista(raiz_resp, self.cat.endpoints[ep_pesq]["response"]["lista"])
        except ErroNegocioAPI as e:
            candidatos = [] if str(e.codigo_api) == "20" else None
            if candidatos is None:
                return False
        except FalhaProtocolo:
            return False
        bloco = next((v for v in payload.values() if isinstance(v, dict) and "nome" in v), None)
        if candidatos:
            alvo = self._score(candidatos, query)
            if alvo is None:
                return False
            if bloco is not None and alvo.dados.get("codigo"):
                bloco["codigo"] = alvo.dados["codigo"]
        else:
            sub = self.sub_pivot_id()
            if not sub:
                return False
            ep_inc = self.endpoint_do_passo(sub)
            ep = self.cat.endpoints[ep_inc]
            minimo = self._payload_sub_pivot()
            envelope_api = json.dumps({ep["wrapper_lista"]: [{ep["wrapper_item"]: minimo}]},
                                      ensure_ascii=False)
            try:
                raiz_inc = self.chamar_api(ep_inc, {ep["payload_param"]: envelope_api},
                                           read_only=False)
            except (ErroNegocioAPI, FalhaProtocolo, EscritaIncerta):
                return False
            colecao, item = ep["response"]["registros"].split("[].")
            regs = [el[item] for el in raiz_inc.get(colecao) or []]
            if not regs or not regs[0].get("id"):
                return False
            self.st.slots["_cadastro_novo"] = False
            self.st.resultados.setdefault("_er", {})[raiz["nome"]] = {
                "banda": "auto_aceita", "candidato": {"id": regs[0]["id"], "nome": query},
                "alternativos": [], "evidencias_concordantes": ["cadastrado via retentar_com"]}
        self._enviar_escrita(pivot, chave, payload)  # MESMA chave (ledger)
        return self.st.escritas.get(chave, {}).get("status") == "confirmado"

    def _falha_protocolo(self, r: ResultadoTransporte) -> None:
        self._sessao("falho")
        self.j.append({"evento": "encerramento", "estado": "falho", "kind": r.kind})
        details = {}
        if r.retry_after_pedido is not None:
            details["retry_after_pedido"] = r.retry_after_pedido
        if r.excecao:
            details["excecao"] = r.excecao
        raise AbortarRun(self.em.erro_protocolo(
            r.kind or "unavailable", f"falha de protocolo: {r.kind}",
            hint="Retry-After do servidor vence a política local" if r.kind == "rate_limit" else None,
            details=details or None))

    # ---------------- verificado ----------------
    def _fase_verificacao(self) -> int:
        st = self.st
        chave = chave_escrita(st.run_id, self.pivot_id)
        reg = st.escritas.get(chave) or {}
        pedido_id = (reg.get("resposta") or {}).get("id")
        ep_ver = (self.c.raw.get("escopo") or {}).get("verificacao")
        warnings = []
        dados = {"resultado": {}}
        if pedido_id is not None and ep_ver:
            ep_id = self.endpoint_do_passo(ep_ver)
            try:
                raiz_resp = self._ler_com_cache(ep_ver, ep_id,
                                                self._bind(ep_id, resolvido_id=pedido_id))
                obj = raiz_resp.get(self.cat.endpoints[ep_id]["response"]["objeto"]) or {}
                dados["resultado"] = {"id": obj.get("id", pedido_id)}
                if obj.get("numero") is not None:
                    dados["resultado"]["numero"] = obj["numero"]
                prefixo = self.colecao_prefixo()
                esperado = len(st.slots.get(prefixo) or []) if prefixo else 0
                obtidos = obj.get(prefixo) or [] if prefixo else []
                if esperado and obtidos and len(obtidos) != esperado:
                    warnings.append({"codigo": "verificacao.DIVERGENCIA",
                                     "ref": ep_ver,
                                     "detalhe": f"itens divergem: esperado {esperado}, obtido {len(obtidos)}"})
            except (ErroNegocioAPI, FalhaProtocolo):
                dados["resultado"] = {"id": pedido_id}
        else:
            dados["resultado"] = reg.get("resposta") or {}
        warnings.extend(self._warnings_contrato())
        envelope = {"outcome": "ok", "dados": dados}
        if warnings:
            envelope["warnings"] = warnings
        next_steps = self._next_steps(pedido_id)
        if next_steps:
            envelope["next_steps"] = next_steps
        self._sessao("concluido")
        self.j.append({"evento": "encerramento", "estado": "concluido"})
        return self.em.emitir(envelope)

    def _warnings_contrato(self) -> List[dict]:
        """Warning por lacuna ativa: código vem do exemplo do contrato cujo
        `ref` cita a lacuna (dados, nunca inventado)."""
        exemplos = ((self.c.raw.get("saidas") or {}).get("exemplos") or {})
        warnings_ref = {}
        for w in (exemplos.get("sucesso") or {}).get("warnings") or []:
            for ref in str(w.get("ref", "")).split("/"):
                warnings_ref[ref.strip()] = w
        ativas = set()
        for inf in self.st.resultados.get("_inferidos", []):
            ativas.update(re.findall(r"L-[A-Z]+-?\d*", inf.get("proveniencia", "")))
        for lac in self.st.resultados.get("_lacunas", []):
            ativas.update(re.findall(r"L-[A-Z]+-?\d*", lac))
        for s in self.slots_spec():
            if s.get("decisao") == "omitir" and self.st.slots.get(s["nome"]) in (None, ""):
                if s.get("lacuna"):
                    ativas.add(s["lacuna"])
        if (self.c.raw.get("idempotencia") or {}).get("lacuna"):
            ativas.add(self.c.raw["idempotencia"]["lacuna"])
        out = []
        for ref in sorted(ativas):
            w = warnings_ref.get(ref)
            if w and not any(x["codigo"] == w["codigo"] for x in out):
                out.append({"codigo": w["codigo"], "ref": w.get("ref"),
                            "detalhe": w.get("detalhe", "")})
        return out

    def _next_steps(self, recurso_id) -> List[dict]:
        """Derivados do exemplo de sucesso do contrato (dados); args.id é
        substituído pelo id real do recurso criado."""
        exemplos = ((self.c.raw.get("saidas") or {}).get("exemplos") or {})
        steps = []
        for ns in (exemplos.get("sucesso") or {}).get("next_steps") or []:
            entry = {"comando": ns["comando"], "exige_hitl": bool(ns.get("exige_hitl"))}
            if ns.get("args") is not None:
                args = dict(ns["args"])
                if "id" in args and recurso_id is not None:
                    args["id"] = recurso_id
                entry["args"] = args
            entry["papel"] = ns.get("papel", "descritivo")
            if ns.get("caveat"):
                entry["caveat"] = ns["caveat"]
            steps.append(entry)
        return steps
