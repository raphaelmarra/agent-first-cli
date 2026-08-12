"""Journal de runs + ledger de idempotência (bloco 04 — N3-R-PER-xx).

Um arquivo JSONL append-only por run em <state_dir>/runs/<run-id>.jsonl.
Write-ahead com fsync; lock exclusivo por run (crash-only, stale detectado no
acesso seguinte); reducer puro de replay; ledger com chave por escrita
(prefixo WF-<16 hex> do run + sufixo do passo — sintaxe do sufixo: decisão de
design, L-N3-PER-2: "-<passo>").
"""
from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional

from .failpoints import failpoint

RUN_ID_RE = re.compile(r"^WF-[0-9a-f]{16}$")

ESTADOS_SESSAO = ("em_andamento", "aguardando_disposicao", "concluido", "abortado", "falho")
SESSAO_RESUMIVEL = ("em_andamento", "aguardando_disposicao")


class JournalError(Exception):
    pass


class LockError(JournalError):
    pass


class JournalCorrompido(JournalError):
    pass


def chave_escrita(run_id: str, passo: str) -> str:
    """Chave por operação de escrita (N3-R-PER-05): prefixo do run + sufixo do passo."""
    return f"{run_id}-{passo}"


@dataclass
class EstadoRun:
    """Estado reconstruído pelo reducer puro de replay (N3-R-PER-13)."""
    run_id: Optional[str] = None
    contrato: Optional[dict] = None
    fsm_estado: str = "coletando"
    sessao: str = "em_andamento"
    slots: Dict = field(default_factory=dict)
    resultados: Dict = field(default_factory=dict)      # passo -> resultado (leituras/ER)
    escritas: Dict = field(default_factory=dict)        # chave -> {status, passo, resposta}
    plano: Optional[dict] = None
    plano_hash: Optional[str] = None
    aprovado_hash: Optional[str] = None
    transicoes: List = field(default_factory=list)
    tentativas_correcao: int = 0


def replay(linhas: List[dict]) -> EstadoRun:
    """Reducer puro: função determinística das linhas, sem IO (N3-R-PER-13)."""
    st = EstadoRun()
    for ev in linhas:
        tipo = ev.get("evento")
        if tipo == "abertura":
            st.run_id = ev["run_id"]
            st.contrato = ev["contrato"]
            st.slots = dict(ev.get("slots") or {})
            st.fsm_estado = ev.get("fsm_estado", "coletando")
            st.sessao = ev.get("sessao", "em_andamento")
        elif tipo == "transicao":
            st.fsm_estado = ev["para"]
            st.transicoes.append((ev.get("de"), ev.get("guarda"), ev.get("para")))
        elif tipo == "slots":
            st.slots.update(ev.get("slots") or {})
        elif tipo == "resultado":
            st.resultados[ev["passo"]] = ev["resultado"]
        elif tipo == "contexto":
            for k, v in (ev.get("dados") or {}).items():
                if v in (None, [], {}):
                    st.resultados.pop(k, None)
                else:
                    st.resultados[k] = v
        elif tipo == "intencao_escrita":
            st.escritas[ev["chave"]] = {"status": "pendente", "passo": ev["passo"],
                                        "payload": ev.get("payload")}
        elif tipo == "efeito":
            reg = st.escritas.setdefault(ev["chave"], {"passo": ev.get("passo")})
            reg["status"] = ev["status"]  # confirmado | incerto
            if ev.get("resposta") is not None:
                reg["resposta"] = ev["resposta"]
        elif tipo == "previa":
            st.plano = ev["plano"]
            st.plano_hash = ev["plano_hash"]
        elif tipo == "aprovacao":
            st.aprovado_hash = ev["plano_hash"]
        elif tipo == "sessao":
            st.sessao = ev["estado"]
        elif tipo == "encerramento":
            st.sessao = ev["estado"]
        elif tipo == "correcao":
            st.tentativas_correcao += 1
        # eventos desconhecidos: leitor tolerante (N3-R-ARQ-12-1) — ignora
    return st


class Journal:
    def __init__(self, state_dir: str, run_id: str):
        if not RUN_ID_RE.match(run_id):
            raise JournalError(f"run-id inválido: {run_id}")
        self.dir = os.path.join(state_dir, "runs")
        os.makedirs(self.dir, exist_ok=True)
        self.path = os.path.join(self.dir, f"{run_id}.jsonl")
        self.lock_path = self.path + ".lock"
        self.run_id = run_id
        self._lock_adquirido = False

    # --- lock exclusivo por run, crash-only (N3-R-PER-06) ---
    def adquirir_lock(self) -> None:
        if os.path.exists(self.lock_path):
            if self._pid_vivo(self._ler_pid()):
                raise LockError(f"run {self.run_id} já tem um processo escritor (lock ativo)")
            # stale: cleanup adiado — crash-only
            try:
                os.remove(self.lock_path)
            except OSError:
                pass
        try:
            fd = os.open(self.lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            raise LockError(f"run {self.run_id}: lock race perdida")
        with os.fdopen(fd, "w") as f:
            f.write(str(os.getpid()))
        self._lock_adquirido = True

    def liberar_lock(self) -> None:
        if self._lock_adquirido:
            try:
                os.remove(self.lock_path)
            except OSError:
                pass
            self._lock_adquirido = False

    def _ler_pid(self) -> Optional[int]:
        try:
            with open(self.lock_path) as f:
                return int(f.read().strip())
        except (OSError, ValueError):
            return None

    @staticmethod
    def _pid_vivo(pid: Optional[int]) -> bool:
        if not pid:
            return False
        if pid == os.getpid():
            return True
        try:
            os.kill(pid, 0)
        except OSError:
            return False
        return True

    # --- append com fsync (write-ahead, N3-R-PER-04) ---
    def append(self, evento: dict) -> None:
        failpoint("before_journal_commit", evento.get("evento"))
        linha = json.dumps(evento, ensure_ascii=False, sort_keys=True)
        failpoint("before_journal_fsync", evento.get("evento"))
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(linha + "\n")
            f.flush()
            os.fsync(f.fileno())
        failpoint("after_journal_commit", evento.get("evento"))

    def linhas(self) -> List[dict]:
        if not os.path.exists(self.path):
            return []
        out = []
        with open(self.path, "r", encoding="utf-8") as f:
            for i, linha in enumerate(f, 1):
                linha = linha.strip()
                if not linha:
                    continue
                try:
                    out.append(json.loads(linha))
                except json.JSONDecodeError:
                    # prefixo truncado = crash state válido (N3-R-PER-01): para no prefixo
                    break
        return out

    def estado(self) -> EstadoRun:
        return replay(self.linhas())


def abrir_run(state_dir: str, run_id: str) -> Journal:
    j = Journal(state_dir, run_id)
    j.adquirir_lock()
    if not os.path.exists(j.path):
        j.liberar_lock()
        raise JournalError(f"run inexistente: {run_id}")
    return j


def listar_runs(state_dir: str) -> List[str]:
    d = os.path.join(state_dir, "runs")
    if not os.path.isdir(d):
        return []
    return sorted(f[:-6] for f in os.listdir(d) if f.endswith(".jsonl"))
