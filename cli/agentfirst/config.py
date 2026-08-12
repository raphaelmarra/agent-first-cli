"""Config e credenciais (bloco 07 — N3-R-CFG-01..05).

Fontes de credencial: env canônica, arquivo de config fora do versionado, ou
stdin em pipe. NUNCA flag. Precedência única: flag (não-sensível) > env >
arquivo > default. Nomes concretos são decisão de design (L-N3-CFG-1).
"""
from __future__ import annotations

import json
import os
import sys
from dataclasses import dataclass, field
from typing import Dict, Optional

# Nomes canônicos (decisão de design N3 — L-N3-CFG-1, sem fonte normativa):
ENV_TOKEN = "AF_TOKEN"
ENV_BASE_URL = "AF_BASE_URL"
ENV_STATE_DIR = "AF_STATE_DIR"
ENV_CONFIG = "AF_CONFIG"
ENV_TIMEOUTS = {
    "connect": "AF_TIMEOUT_CONNECT",
    "read": "AF_TIMEOUT_READ",
    "total": "AF_TIMEOUT_TOTAL",
}

# Defaults calibráveis de bancada (L-N3-TRA-1 / L-N3-TRA-2 — placeholders).
DEFAULTS = {
    "timeout_connect": 5.0,
    "timeout_read": 30.0,
    "timeout_total": 60.0,
    "retry_tentativas": 3,
    "retry_base_ms": 100.0,
    "retry_cap_ms": 30000.0,
}


class CredencialAusente(Exception):
    pass


def default_state_dir() -> str:
    if os.name == "nt":
        base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
        return os.path.join(base, "agentfirst")
    base = os.environ.get("XDG_STATE_HOME") or os.path.join(os.path.expanduser("~"), ".local", "state")
    return os.path.join(base, "agentfirst")


@dataclass
class Config:
    token: Optional[str]
    token_fonte: Optional[str]
    base_url: Optional[str]
    state_dir: str
    timeouts: Dict[str, float] = field(default_factory=dict)
    retry: Dict[str, float] = field(default_factory=dict)


def _load_file(path: Optional[str]) -> Dict:
    if not path:
        path = os.environ.get(ENV_CONFIG)
    if not path:
        candidate = os.path.join(default_state_dir(), "config.json")
        path = candidate if os.path.exists(candidate) else None
    if path and os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def load_config(*, flags: Optional[Dict] = None, file_path: Optional[str] = None,
                stdin_token: Optional[str] = None) -> Config:
    """Resolve a config efetiva. flags: apenas parâmetros NÃO sensíveis
    (base_url, state_dir, timeouts). Credencial nunca entra por flag."""
    flags = flags or {}
    arquivo = _load_file(file_path)

    # --- credencial: env > arquivo > stdin (N3-R-CFG-01) ---
    token, fonte = None, None
    if os.environ.get(ENV_TOKEN):
        token, fonte = os.environ[ENV_TOKEN], "env:" + ENV_TOKEN
    elif arquivo.get("token"):
        token, fonte = arquivo["token"], "arquivo"
    elif stdin_token:
        token, fonte = stdin_token, "stdin"

    base_url = flags.get("base_url") or os.environ.get(ENV_BASE_URL) \
        or arquivo.get("base_url")  # default: o do catálogo (resolvido pelo caller)

    state_dir = flags.get("state_dir") or os.environ.get(ENV_STATE_DIR) \
        or arquivo.get("state_dir") or default_state_dir()

    timeouts = {}
    for k in ("connect", "read", "total"):
        v = flags.get(f"timeout_{k}") or os.environ.get(ENV_TIMEOUTS[k]) \
            or arquivo.get(f"timeout_{k}") or DEFAULTS[f"timeout_{k}"]
        timeouts[k] = float(v)

    retry = {
        "tentativas": int(flags.get("retry_tentativas") or arquivo.get("retry_tentativas") or DEFAULTS["retry_tentativas"]),
        "base_ms": float(flags.get("retry_base_ms") or arquivo.get("retry_base_ms") or DEFAULTS["retry_base_ms"]),
        "cap_ms": float(flags.get("retry_cap_ms") or arquivo.get("retry_cap_ms") or DEFAULTS["retry_cap_ms"]),
    }
    return Config(token=token, token_fonte=fonte, base_url=base_url,
                  state_dir=state_dir, timeouts=timeouts, retry=retry)


def read_stdin_token() -> Optional[str]:
    """Credencial por stdin em pipe (nunca TTY)."""
    try:
        if not sys.stdin.isatty():
            data = sys.stdin.read().strip()
            return data or None
    except Exception:
        pass
    return None


def redigir(texto: str, segredos) -> str:
    """Redaction total de segredos (N3-R-CFG-03) — aplicada no momento do registro."""
    out = texto
    for s in segredos:
        if s:
            out = out.replace(str(s), "***")
    return out
