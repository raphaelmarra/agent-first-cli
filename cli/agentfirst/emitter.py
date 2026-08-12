"""Emissor de envelope — ÚNICO ponto de escrita em stdout/stderr
(N3-R-ARQ-04, N3-R-ENG-15/16, N3-R-ARQ-12-2).

Toda saída valida contra envelope.schema.json antes de ser emitida; o validador
é compilado uma única vez. Roteamento conforme a x-kind-table (lida do schema,
nunca duplicada em código): ok/previa/dry_run → stdout exit 0; envelopes de
erro → uma linha JSON na última linha do stderr com o exit code do kind.
"""
from __future__ import annotations

import json
import sys
from typing import IO, Optional

import jsonschema

from .artifacts import EnvelopeSchema


class ErroInternoEmissor(Exception):
    """Envelope fora do schema na emissão = bug interno do CLI (N3-R-ENG-15)."""


class Emissor:
    def __init__(self, schema: EnvelopeSchema, out: Optional[IO] = None,
                 err: Optional[IO] = None):
        self.schema = schema
        self._validator = jsonschema.Draft202012Validator(schema.raw)  # compilado 1x
        self.out = out if out is not None else sys.stdout
        self.err = err if err is not None else sys.stderr

    def exit_code(self, kind: str) -> int:
        entry = self.schema.kind_table.get(kind)
        if entry is None:
            return self.schema.kind_table["internal"]["exit_code"]
        return entry["exit_code"]

    def retryable(self, kind: str) -> bool:
        entry = self.schema.kind_table.get(kind)
        return bool(entry and entry["retryable"])

    def _validar(self, envelope: dict) -> None:
        erros = list(self._validator.iter_errors(envelope))
        if erros:
            detalhe = "; ".join(f"{'/'.join(map(str, e.path))}: {e.message}" for e in erros[:3])
            raise ErroInternoEmissor(f"envelope inválido na emissão: {detalhe}")

    def emitir(self, envelope: dict) -> int:
        """Valida e emite. Retorna o exit code. Falha de validação → internal."""
        try:
            self._validar(envelope)
        except ErroInternoEmissor:
            fallback = {"error": {"kind": "internal",
                                  "message": "erro interno do CLI: envelope fora do schema na emissão"}}
            self._validar(fallback)  # o fallback DEVE ser válido; se não for, sobe exceção
            self.err.write(json.dumps(fallback, ensure_ascii=False) + "\n")
            self.err.flush()
            return self.exit_code("internal")

        outcome = envelope.get("outcome")
        if outcome in ("ok", "previa", "dry_run"):
            self.out.write(json.dumps(envelope, ensure_ascii=False) + "\n")
            self.out.flush()
            return 0
        # envelopes de erro: uma linha JSON na última linha do stderr
        kind = envelope.get("kind") or envelope.get("error", {}).get("kind", "internal")
        self.err.write(json.dumps(envelope, ensure_ascii=False) + "\n")
        self.err.flush()
        return self.exit_code(kind)

    def erro_protocolo(self, kind: str, message: str, hint: Optional[str] = None,
                       details: Optional[dict] = None) -> int:
        env = {"error": {"kind": kind, "message": message}}
        if hint:
            env["error"]["hint"] = hint
        if details:
            env["error"]["details"] = details
        return self.emitir(env)

    def erro_negocio(self, codigo: str, kind: str, message: str, *,
                     hint=None, campo=None, esperado=None, recebido=None,
                     sugestao=None, details=None, retentar_com="..."):
        env = {"outcome": "erro", "codigo": codigo, "kind": kind, "message": message,
               "retryable": self.retryable(kind)}
        for k, v in (("hint", hint), ("campo", campo), ("esperado", esperado),
                     ("recebido", recebido), ("sugestao", sugestao), ("details", details)):
            if v is not None:
                env[k] = v
        if retentar_com != "...":
            env["retentar_com"] = retentar_com
        return self.emitir(env)
