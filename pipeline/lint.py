"""Linter do grafo ODG (integridade — roda em CI/pre-commit).

Regras normativas:
1. Toda aresta aponta para no existente no grafo
2. Todo endpoint em exatamente um dominio (particao MECE), zero orfaos de dominio
3. confidence respeita a tabela por evidence.kind
4. validated: true exige validatedAt e evidence.kind runtime-trace
5. Renomear um id quebra o build (prova de integridade referencial)
"""

import sys
from pathlib import Path

import yaml

CONFIDENCE_POR_KIND = {
    "schema-match": {0.95, 0.85},
    "naming-heuristic": {0.7},
    "embedding": {0.6},
    "llm-inference": {0.5},
    "doc-note": {0.5},
    "runtime-trace": {1.0},
    "manual": None,  # manual: qualquer confidence documentada
}
EDGE_TYPES = {"consumes", "produces", "writes", "auth", "sequence"}


def lint(graph: dict) -> list[str]:
    erros: list[str] = []
    nodes = graph.get("nodes", [])
    edges = graph.get("edges", [])
    ids = [n["id"] for n in nodes]
    id_set = set(ids)

    if len(ids) != len(id_set):
        erros.append("ids de nos duplicados no grafo")

    # Regra 2 — particao MECE: todo no tem exatamente um dominio nao-vazio
    for n in nodes:
        dominios = n.get("domain")
        if not dominios or not isinstance(dominios, str):
            erros.append(f"no {n.get('id')} sem dominio unico (particao MECE violada)")

    for i, e in enumerate(edges):
        tag = f"aresta[{i}] {e.get('from')} -> {e.get('to')}"
        # Regra 1 — integridade referencial
        if e.get("from") not in id_set:
            erros.append(f"{tag}: `from` aponta para no inexistente")
        if e.get("to") not in id_set:
            erros.append(f"{tag}: `to` aponta para no inexistente")
        if e.get("type") not in EDGE_TYPES:
            erros.append(f"{tag}: type invalido: {e.get('type')}")
        # Regra 3 — tabela de confidence por evidence.kind
        evidencias = e.get("evidence") or []
        if not evidencias:
            erros.append(f"{tag}: sem evidence")
            continue
        kind = evidencias[0].get("kind")
        permitidas = CONFIDENCE_POR_KIND.get(kind)
        if permitidas is None and kind != "manual":
            erros.append(f"{tag}: evidence.kind desconhecido: {kind}")
        elif permitidas is not None and e.get("confidence") not in permitidas:
            erros.append(
                f"{tag}: confidence {e.get('confidence')} fora da tabela para kind {kind} "
                f"(permitidas: {sorted(permitidas)})")
        # Regra 4 — validated exige validatedAt + runtime-trace
        if e.get("validated"):
            kinds = {ev.get("kind") for ev in evidencias}
            if not e.get("validatedAt") or "runtime-trace" not in kinds:
                erros.append(f"{tag}: validated=true exige validatedAt e evidence runtime-trace")
        elif e.get("confidence", 1) < 1 and e.get("validatedAt"):
            erros.append(f"{tag}: validatedAt preenchido com validated=false")
    return erros


def main(argv: list[str]) -> int:
    path = Path(argv[1]) if len(argv) > 1 else Path("casos/tiny/odg/odg.yaml")
    graph = yaml.safe_load(path.read_text(encoding="utf-8"))
    erros = lint(graph)
    if erros:
        print(f"LINT FALHOU — {len(erros)} erro(s) em {path}:")
        for e in erros:
            print(f"  - {e}")
        return 1
    print(f"LINT OK — {path}: {len(graph.get('nodes', []))} nos, "
          f"{len(graph.get('edges', []))} arestas, 0 erros")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
