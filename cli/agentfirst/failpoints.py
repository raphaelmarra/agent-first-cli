"""Failpoints nomeados nas fronteiras journal↔efeito (N3-R-PER-10, N3-R-ENG-19).

Ativação por variável de ambiente AFC_FAILPOINT=<nome>; ação = os._exit
(emulação de SIGKILL — sem finally/atexit). Desligados: custo e efeito zero.
"""
from __future__ import annotations

import os
from typing import Optional

FAILPOINTS = (
    "before_journal_commit",
    "after_journal_commit",
    "after_http_send",
    "before_journal_fsync",
)

ENV_VAR = "AFC_FAILPOINT"
ENV_EVENTO = "AFC_FAILPOINT_EVENTO"  # opcional: só crasha no commit deste evento


def failpoint(nome: str, evento: Optional[str] = None) -> None:
    """Se o failpoint está ativo por env var, mata o processo imediatamente.
    AFC_FAILPOINT_EVENTO restringe o crash a commits do evento nomeado
    (enumeração de crash points da bancada — N3-R-BAN-40)."""
    if nome not in FAILPOINTS:
        raise ValueError(f"failpoint desconhecido: {nome}")
    alvo = os.environ.get(ENV_VAR)
    if not alvo or alvo != nome:
        return
    ev = os.environ.get(ENV_EVENTO)
    if evento is not None and ev and ev != evento:
        return
    os._exit(111)
