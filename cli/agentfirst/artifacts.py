"""Carga e validação dos artefatos de entrada (N3-R-ARQ-01/06/10, N3-R-ENG-01/02).

Contrato N2, odg.yaml (estrutural), catálogo derivado e envelope.schema.json
são DADOS em runtime. A validação de load falha rápido, antes de qualquer efeito.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
from dataclasses import dataclass
from typing import Dict, List

import yaml


class ArtefatoInvalido(Exception):
    """Artefato malformado: parse, campo obrigatório ou referência interna."""


@dataclass
class Contrato:
    raw: dict
    path: str
    sha256: str

    @property
    def id(self) -> str:
        return self.raw["meta"]["id"]

    @property
    def identidade(self) -> dict:
        return {"id": self.id, "versao_formato": self.raw["meta"].get("versao_formato"),
                "sha256": self.sha256}


@dataclass
class Catalogo:
    raw: dict

    @property
    def endpoints(self) -> Dict[str, dict]:
        return self.raw["endpoints"]

    @property
    def base_url(self) -> str:
        return self.raw["base_url"]

    @property
    def envelope(self) -> dict:
        return self.raw["envelope"]


@dataclass
class EnvelopeSchema:
    raw: dict
    kind_table: Dict[str, dict]  # kind -> {exit_code, retryable}


def _sha256_file(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def load_yaml(path: str, oque: str) -> dict:
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
    except (OSError, yaml.YAMLError) as e:
        raise ArtefatoInvalido(f"{oque}: falha de parse em {path}: {e}")
    if not isinstance(data, dict):
        raise ArtefatoInvalido(f"{oque}: raiz não é objeto em {path}")
    return data


def load_contrato(path: str) -> Contrato:
    raw = load_yaml(path, "contrato")
    for secao in ("meta", "slots", "passos", "fsm", "mapa_erros", "idempotencia"):
        if secao not in raw:
            raise ArtefatoInvalido(f"contrato: seção obrigatória ausente: {secao}")
    c = Contrato(raw=raw, path=path, sha256=_sha256_file(path))
    _validar_fsm(c)
    return c


def _validar_fsm(c: Contrato) -> None:
    """Validação estrutural da FSM (N3-R-ENG-02): estados declarados, guardas no
    vocabulário fechado, anti-colisão (mesma guarda 2x do mesmo estado)."""
    fsm = c.raw["fsm"]
    estados = set((fsm.get("estados") or {}).keys())
    vocab = set(fsm.get("vocabulario_guardas") or [])
    if not estados or not vocab:
        raise ArtefatoInvalido("contrato: fsm.estados/vocabulario_guardas ausentes")
    vistos = set()
    for t in fsm.get("transicoes") or []:
        de, para, quando = t.get("de"), t.get("para"), t.get("quando")
        for nome, val in (("de", de), ("para", para)):
            if val != "qualquer" and val not in estados:
                raise ArtefatoInvalido(
                    f"contrato: transição referencia estado não declarado: {nome}={val}")
        if quando not in vocab:
            raise ArtefatoInvalido(
                f"contrato: guarda fora do vocabulario_guardas: {quando}")
        chave = (de, quando)
        if chave in vistos:
            raise ArtefatoInvalido(
                f"contrato: colisão de transição — ({de}, {quando}) declarada duas vezes")
        vistos.add(chave)


def load_catalogo(path: str) -> Catalogo:
    raw = load_yaml(path, "catalogo")
    if "endpoints" not in raw or "base_url" not in raw:
        raise ArtefatoInvalido("catalogo: endpoints/base_url ausentes")
    return Catalogo(raw=raw)


def load_odg(path: str) -> dict:
    """ODG N1 (estrutural). Validação mínima: parse + nós com id/method/path."""
    raw = load_yaml(path, "odg")
    nodes = raw.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        raise ArtefatoInvalido("odg: sem nós")
    for n in nodes:
        if not all(k in n for k in ("id", "method", "path")):
            raise ArtefatoInvalido(f"odg: nó sem id/method/path: {n.get('id')}")
    return raw


def load_envelope_schema(path: str) -> EnvelopeSchema:
    try:
        with open(path, "r", encoding="utf-8") as f:
            raw = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        raise ArtefatoInvalido(f"envelope.schema: falha de parse: {e}")
    kinds = {}
    for k in raw.get("x-kind-table", {}).get("kinds", []):
        kinds[k["kind"]] = {"exit_code": k["exit_code"], "retryable": k["retryable"]}
    if not kinds:
        raise ArtefatoInvalido("envelope.schema: x-kind-table ausente")
    return EnvelopeSchema(raw=raw, kind_table=kinds)


def validar_referencias(c: Contrato, cat: Catalogo) -> None:
    """Endpoints dos passos presentes no catálogo (N3-R-ARQ-10)."""
    faltantes = []
    for p in c.raw["passos"]:
        chamadas = p.get("chamada")
        if isinstance(chamadas, str):
            chamadas = [chamadas]
        for ch in chamadas or []:
            if ch not in cat.endpoints:
                faltantes.append(f"{p.get('id')}→{ch}")
    if faltantes:
        raise ArtefatoInvalido(
            "contrato: endpoints de passos ausentes no catálogo: " + ", ".join(faltantes))


def comando_do_contrato(contrato_id: str) -> str:
    """Nome do comando de negócio (N3-R-SUP-01): kebab-case derivado do id —
    segmento final (verbo) + penúltimo (objeto): 'a.b.pedido.criar' → criar-pedido."""
    segs = [s for s in re.split(r"[.]", contrato_id) if s]
    if len(segs) >= 2:
        return f"{segs[-1]}-{segs[-2]}"
    return segs[0]
