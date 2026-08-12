"""Fila da passada 4 (LLM) — NAO roda LLM, apenas monta a fila de candidatos.

Disparo normativo: endpoint de escrita com <2 arestas apos a passada 3,
OU par com confidence na zona 0.5-0.7.
Metrica obrigatoria: candidatos / (N x (N-1) pares) < 5%.
"""

import json
from pathlib import Path

from .util import WRITE_METHODS

ZONA_MIN, ZONA_MAX = 0.5, 0.7  # [0.5, 0.7)


def build_queue(nodes: list[dict], edges: list[dict]) -> dict:
    por_no: dict[str, int] = {}
    for e in edges:
        por_no[e["from"]] = por_no.get(e["from"], 0) + 1
        por_no[e["to"]] = por_no.get(e["to"], 0) + 1

    candidatos: list[dict] = []
    for n in nodes:
        if n["method"] in WRITE_METHODS and por_no.get(n["id"], 0) < 2:
            candidatos.append({
                "kind": "write-op-low-edges", "op": n["id"],
                "method": n["method"], "path": n["path"],
                "edges": por_no.get(n["id"], 0),
                "reason": "endpoint de escrita com <2 arestas apos passada 3",
            })
    for e in edges:
        if ZONA_MIN <= e["confidence"] < ZONA_MAX:
            candidatos.append({
                "kind": "zona-0.5-0.7", "from": e["from"], "to": e["to"],
                "field": e["field"], "confidence": e["confidence"],
                "reason": "par com confidence na zona 0.5-0.7",
            })

    n = len(nodes)
    total_pares = n * (n - 1)
    return {
        "candidatos": candidatos,
        "metrica": {
            "candidatos": len(candidatos),
            "total_pares": total_pares,
            "pct": round(100 * len(candidatos) / total_pares, 3) if total_pares else 0.0,
            "limite_pct": 5.0,
            "ok": (len(candidatos) / total_pares) < 0.05 if total_pares else True,
        },
    }


def write_queue(queue: dict, path: Path) -> None:
    path.write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
