"""Transporte HTTP (bloco 05 — N3-R-TRA-xx).

Classifica todo outcome numa categoria fechada ANTES de qualquer decisão;
retry local SÓ para read-only; escrita sem resposta definitiva → sinal
`incerto` (o transporte nunca reenvia escrita por conta própria — exceção 429
com Retry-After, N3-R-TRA-02/05). Não emite envelope, não decide FSM.
"""
from __future__ import annotations

import email.utils
from dataclasses import dataclass, field
from typing import Dict, List, Optional

from .ports import HttpError, HttpResponse, Ports


@dataclass
class ResultadoTransporte:
    """Relatório estruturado à engine (N3-R-TRA-11)."""
    classe: str            # sucesso | definitiva | incerto | esgotado
    kind: Optional[str] = None       # kind do envelope quando erro de protocolo
    status: Optional[int] = None
    headers: Dict = field(default_factory=dict)
    corpo: Optional[bytes] = None
    excecao: Optional[str] = None
    incerto: bool = False            # escrita sem resposta definitiva
    pre_envio: bool = False          # não-saída comprovável (N3-R-TRA-03)
    tentativas: int = 1
    retry_after_pedido: Optional[float] = None  # valor pedido pelo servidor (details)


# Classificação fechada HTTP → classe/kind (N3-R-TRA-01). A tabela é política
# do bloco 05; os exit codes/retryable vêm da x-kind-table (dados do schema).
def classificar_status(status: int) -> tuple:
    if 200 <= status < 300:
        return ("sucesso", None)
    if status in (401, 403):
        return ("definitiva", "auth")
    if status == 404:
        return ("definitiva", "not_found")
    if status == 409:
        return ("definitiva", "conflict")
    if status == 429:
        return ("definitiva", "rate_limit")
    if 400 <= status < 500:
        return ("definitiva", "validation")
    if status >= 500:
        return ("transitoria", "unavailable")
    return ("definitiva", "parse")


def parse_retry_after(valor: Optional[str], agora: float) -> Optional[float]:
    """Retry-After: delta-segundos ou HTTP-date (N3-R-TRA-05). Relógio injetado."""
    if not valor:
        return None
    valor = valor.strip()
    try:
        return max(0.0, float(valor))
    except ValueError:
        pass
    try:
        dt = email.utils.parsedate_to_datetime(valor)
        return max(0.0, dt.timestamp() - agora)
    except (TypeError, ValueError):
        return None


class Transporte:
    def __init__(self, ports: Ports, base_url: str, timeouts: Dict[str, float],
                 retry: Dict[str, float]):
        self.ports = ports
        self.base_url = base_url.rstrip("/") + "/"
        self.timeouts = timeouts
        self.retry = retry

    def chamar(self, endpoint_id: str, path: str, params: Dict[str, str],
               read_only: bool) -> ResultadoTransporte:
        """Executa a chamada e aplica a política de retentativa local.

        Retentativa local somente quando read_only (N3-R-TRA-02). Em escrita,
        falha sem resposta definitiva → incerto, zero reenvio. Exceção: 429 em
        escrita PODE ser retentado honrando Retry-After (resposta definitiva de
        recusa — a escrita não foi processada).
        """
        url = self.base_url + path
        body = "&".join(f"{k}={v}" for k, v in params.items()).encode("utf-8")
        headers = {"Content-Type": "application/x-www-form-urlencoded"}
        tentativas_max = int(self.retry["tentativas"]) if read_only else 1
        deadline = self.ports.clock.now() + float(self.timeouts["total"])
        tentativa = 0
        ultimo: Optional[ResultadoTransporte] = None

        while True:
            tentativa += 1
            restante = deadline - self.ports.clock.now()
            if restante <= 0:
                r = ResultadoTransporte(classe="esgotado", kind="timeout",
                                        excecao="timeout total da chamada", tentativas=tentativa - 1)
                r.incerto = not read_only
                return r
            try:
                resp = self.ports.http.execute(
                    "POST", url, headers, body,
                    float(self.timeouts["connect"]),
                    min(float(self.timeouts["read"]), restante))
            except HttpError as e:
                classe = "definitiva" if False else None  # placeholder, ver abaixo
                if e.fase == "pre_envio" and e.kind_hint == "unavailable":
                    # não-saída comprovável (N3-R-TRA-03): reenviável sem incerto
                    resultado = ResultadoTransporte(
                        classe="transitoria", kind="unavailable", excecao=e.motivo,
                        tentativas=tentativa, pre_envio=True)
                else:
                    resultado = ResultadoTransporte(
                        classe="transitoria", kind=e.kind_hint or "unavailable",
                        excecao=e.motivo, tentativas=tentativa)
                ultimo = resultado
                if tentativa < tentativas_max:
                    self._esperar(tentativa)
                    continue
                return self._esgotar(resultado, read_only)
            except Exception as e:  # qualquer outra falha de cliente HTTP
                resultado = ResultadoTransporte(
                    classe="transitoria", kind="unavailable", excecao=str(e),
                    tentativas=tentativa)
                ultimo = resultado
                if tentativa < tentativas_max:
                    self._esperar(tentativa)
                    continue
                return self._esgotar(resultado, read_only)

            classe, kind = classificar_status(resp.status)
            if classe == "sucesso":
                return ResultadoTransporte(classe="sucesso", status=resp.status,
                                           headers=resp.headers, corpo=resp.body,
                                           tentativas=tentativa)
            if classe == "transitoria":
                # 5xx: retentável só read-only; em escrita → incerto imediato
                ultimo = ResultadoTransporte(classe="transitoria", kind=kind,
                                             status=resp.status, headers=resp.headers,
                                             corpo=resp.body, tentativas=tentativa)
                if tentativa < tentativas_max:
                    self._esperar(tentativa)
                    continue
                return self._esgotar(ultimo, read_only)
            if kind == "rate_limit":
                espera = parse_retry_after(resp.headers.get("Retry-After"),
                                           self.ports.clock.now())
                cap = float(self.retry["cap_ms"]) / 1000.0
                if espera is not None and espera > cap:
                    # teto local excedido: esgota e reporta com o valor pedido (TRA-05)
                    r = ResultadoTransporte(classe="esgotado", kind="rate_limit",
                                            status=resp.status, headers=resp.headers,
                                            corpo=resp.body, tentativas=tentativa,
                                            retry_after_pedido=espera)
                    r.incerto = False  # 429 = recusa definitiva, escrita não processada
                    return r
                # 429 é definitivo: retentável inclusive em escrita (TRA-02 exceção)
                max_429 = tentativas_max if read_only else int(self.retry["tentativas"])
                if tentativa < max_429:
                    if espera is None:
                        self._esperar(tentativa)
                    else:
                        self.ports.clock.sleep(espera)
                    continue
                r = ResultadoTransporte(classe="esgotado", kind="rate_limit",
                                        status=resp.status, headers=resp.headers,
                                        corpo=resp.body, tentativas=tentativa)
                return r
            # demais definitivas (auth/not_found/conflict/validation/parse)
            return ResultadoTransporte(classe="definitiva", kind=kind,
                                       status=resp.status, headers=resp.headers,
                                       corpo=resp.body, tentativas=tentativa)

    def _esperar(self, tentativa: int) -> None:
        """Backoff exponencial com full jitter (N3-R-TRA-04):
        espera = aleatorio(0, min(cap, base × 2^(tentativa-1)))."""
        base = float(self.retry["base_ms"]) / 1000.0
        cap = float(self.retry["cap_ms"]) / 1000.0
        nominal = min(cap, base * (2 ** (tentativa - 1)))
        self.ports.clock.sleep(self.ports.rng.uniform(0.0, nominal))

    def _esgotar(self, ultimo: ResultadoTransporte, read_only: bool) -> ResultadoTransporte:
        ultimo.classe = "esgotado"
        # escrita sem resposta definitiva → incerto; exceto não-saída comprovável
        ultimo.incerto = (not read_only) and not ultimo.pre_envio
        return ultimo
