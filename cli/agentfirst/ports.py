"""Portas injetáveis de não-determinismo (N3-R-ARQ-08, N3-R-TRA-08, N3-R-ENG-17).

Relógio, RNG, gerador de chave WF-<16 hex>, executor HTTP e filesystem entram
somente por aqui — por construção (construtor), nunca por monkey-patch.
"""
from __future__ import annotations

import json
import os
import random
import time
import urllib.error
import urllib.request
import uuid
from dataclasses import dataclass
from typing import Dict, Optional, Protocol, Tuple


class Clock(Protocol):
    def now(self) -> float: ...
    def sleep(self, seconds: float) -> None: ...


class Rng(Protocol):
    def uniform(self, a: float, b: float) -> float: ...


class IdGen(Protocol):
    """Gera a chave raiz do run: WF-<16 hex> (UUIDv4 truncado)."""
    def new_key(self) -> str: ...


@dataclass
class HttpResponse:
    status: int
    headers: Dict[str, str]
    body: bytes


class HttpError(Exception):
    """Falha de transporte sem resposta HTTP definitiva.

    fase='pre_envio'  → não-saída comprovável (DNS, connect recusado) — N3-R-TRA-03
    fase='indeterminado' → reset/timeout/erro após envio parcial — pior caso.
    """
    def __init__(self, motivo: str, fase: str = "indeterminado", kind_hint: Optional[str] = None):
        super().__init__(motivo)
        self.motivo = motivo
        self.fase = fase
        self.kind_hint = kind_hint  # 'timeout' | 'unavailable'


class HttpExecutor(Protocol):
    def execute(self, method: str, url: str, headers: Dict[str, str],
                body: Optional[bytes], timeout_connect: float,
                timeout_read: float) -> HttpResponse: ...


class RealClock:
    def now(self) -> float:
        return time.time()

    def sleep(self, seconds: float) -> None:
        time.sleep(seconds)


class RealRng:
    def __init__(self, seed: Optional[int] = None):
        self._r = random.Random(seed)

    def uniform(self, a: float, b: float) -> float:
        return self._r.uniform(a, b)


class RealIdGen:
    def new_key(self) -> str:
        return "WF-" + uuid.uuid4().hex[:16]


class UrllibHttpExecutor:
    """Executor HTTP real via stdlib. Nunca usado contra rede real na bancada —
    a base URL aponta para o mock (N3-R-CFG-04)."""

    def execute(self, method: str, url: str, headers: Dict[str, str],
                body: Optional[bytes], timeout_connect: float,
                timeout_read: float) -> HttpResponse:
        # urllib não separa connect/read; usa-se o maior dos dois como teto do
        # socket e o teto total é controlado pela camada de transporte.
        timeout = max(timeout_connect, timeout_read)
        req = urllib.request.Request(url, data=body, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return HttpResponse(resp.status, dict(resp.headers.items()), resp.read())
        except urllib.error.HTTPError as e:
            return HttpResponse(e.code, dict(e.headers.items() if e.headers else {}), e.read())
        except urllib.error.URLError as e:
            reason = e.reason
            if isinstance(reason, (ConnectionRefusedError,)) or "getaddrinfo" in str(reason):
                raise HttpError(str(reason), fase="pre_envio", kind_hint="unavailable")
            if isinstance(reason, TimeoutError) or "timed out" in str(reason):
                raise HttpError(str(reason), fase="indeterminado", kind_hint="timeout")
            raise HttpError(str(reason), fase="indeterminado", kind_hint="unavailable")
        except (TimeoutError,) as e:  # socket.timeout
            raise HttpError(str(e), fase="indeterminado", kind_hint="timeout")
        except (ConnectionResetError, BrokenPipeError) as e:
            raise HttpError(str(e), fase="indeterminado", kind_hint="unavailable")
        except ConnectionError as e:
            # RemoteDisconnected etc.: resposta perdida após envio → indeterminado
            raise HttpError(str(e), fase="indeterminado", kind_hint="unavailable")


@dataclass
class Ports:
    clock: Clock
    rng: Rng
    idgen: IdGen
    http: HttpExecutor


def default_ports(seed: Optional[int] = None) -> Ports:
    return Ports(clock=RealClock(), rng=RealRng(seed), idgen=RealIdGen(),
                 http=UrllibHttpExecutor())


def atomic_write_json(path: str, data) -> None:
    """Protocolo atômico: write-to-temp + fsync + rename (N3-R-PER-04)."""
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)
