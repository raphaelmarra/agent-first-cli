"""Orquestrador do pipeline ODG (Etapa 1): ingest -> passadas 1-3 -> fila 4 -> lint -> render.

Uso: python -m pipeline.run [--no-embeddings]
Emite estatisticas: arestas por passada e por tipo, % fila LLM, orfaos.
Artefatos em casos/tiny/odg/: odg.yaml, dominios/*.md, passada4-candidatos.json,
relatorio-pipeline.md.
"""

import argparse
import sys
import time
from collections import Counter
from pathlib import Path

import yaml

from . import ingest, lint as lint_mod, pass1_structural, pass2_naming, pass4_queue, render

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ODG_DIR = PROJECT_ROOT / "casos" / "tiny" / "odg"


def montar_grafo(nodes, edges, lacunas_estruturais, queue):
    lacunas = list(lacunas_estruturais)
    for e in edges:
        if e["confidence"] < 1 and not e["validated"]:
            lacunas.append(
                f"Validar aresta {e['from']} -> {e['to']} ({e['field']}; "
                f"{e['evidence'][0]['kind']} {e['confidence']}) — pendente validacao dinamica")
    return {
        "version": 1,
        "case": "tiny-v3",
        "source": {"kind": "openapi", "ref": "casos/tiny/tiny-v3-swagger.json"},
        "domains": sorted({n["domain"] for n in nodes}),
        "nodes": nodes,
        "edges": edges,
        "lacunas": lacunas,
        "passada4": queue["metrica"],
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-embeddings", action="store_true",
                        help="pula passada 3 (modo offline/rapido)")
    args = parser.parse_args(argv)
    t0 = time.time()

    nodes, _spec = ingest.build_nodes()
    lacunas_estruturais = ingest.cross_inventory(nodes) + ingest.find_campos_sem_produtor(nodes)
    print(f"[ingest] {len(nodes)} nos, {len(lacunas_estruturais)} divergencia(s) de inventario")

    edges = pass1_structural.run(nodes)
    n1 = len(edges)
    print(f"[pass1] +{n1} arestas (schema-match)")

    edges = pass2_naming.run(nodes, edges)
    n2 = len(edges) - n1
    print(f"[pass2] +{n2} arestas (naming-heuristic)")

    if args.no_embeddings:
        n3 = 0
        print("[pass3] pulada (--no-embeddings)")
    else:
        from . import pass3_embeddings
        edges = pass3_embeddings.run(nodes, edges)
        n3 = len(edges) - n1 - n2
        print(f"[pass3] +{n3} arestas (embedding)")

    queue = pass4_queue.build_queue(nodes, edges)
    m = queue["metrica"]
    print(f"[pass4] fila: {m['candidatos']} candidatos / {m['total_pares']} pares "
          f"= {m['pct']}% (limite 5% — {'OK' if m['ok'] else 'ESTOUROU'})")

    graph = montar_grafo(nodes, edges, lacunas_estruturais, queue)

    erros = lint_mod.lint(graph)
    orfaos = sum(1 for e in erros if "inexistente" in e)
    if erros:
        print(f"[lint] FALHOU — {len(erros)} erro(s):")
        for e in erros[:20]:
            print(f"  - {e}")
        return 1
    print(f"[lint] OK — 0 arestas orfas, particao MECE, tabela de confidence respeitada")

    ODG_DIR.mkdir(parents=True, exist_ok=True)
    odg_path = ODG_DIR / "odg.yaml"
    odg_path.write_text(yaml.safe_dump(graph, allow_unicode=True, sort_keys=False, width=140),
                        encoding="utf-8")
    pass4_queue.write_queue(queue, ODG_DIR / "passada4-candidatos.json")
    escritos = render.render(graph, queue, ODG_DIR / "dominios")

    por_passada = Counter()
    for e in edges:
        k = e["evidence"][0]["kind"]
        c = e["confidence"]
        if k == "schema-match" and c == 0.95:
            por_passada["pass1 ($ref compartilhado, 0.95)"] += 1
        elif k == "schema-match":
            por_passada["pass1 (nome+tipo exato, 0.85)"] += 1
        elif k == "naming-heuristic":
            por_passada["pass2 (naming, 0.7)"] += 1
        elif k == "embedding":
            por_passada["pass3 (embedding, 0.6)"] += 1
    por_tipo = Counter(e["type"] for e in edges)

    stats = {
        "nos": len(nodes), "arestas": len(edges),
        "por_passada": dict(por_passada), "por_tipo": dict(por_tipo),
        "fila_passada4": m, "orfaos": orfaos,
        "dominios": len(graph["domains"]), "docs_renderizados": len(escritos),
        "duracao_s": round(time.time() - t0, 1),
    }
    rel = ["# Relatorio do pipeline ODG — Tiny v3", "",
           f"- Nos: {stats['nos']} | Dominios: {stats['dominios']} | Arestas: {stats['arestas']}",
           f"- Duracao: {stats['duracao_s']}s", "", "## Arestas por passada", ""]
    rel += [f"- {k}: {v}" for k, v in sorted(por_passada.items())]
    rel += ["", "## Arestas por tipo", ""]
    rel += [f"- {k}: {v}" for k, v in sorted(por_tipo.items())]
    rel += ["", "## Fila passada 4 (LLM)", "",
            f"- Candidatos: {m['candidatos']} / {m['total_pares']} pares = **{m['pct']}%** "
            f"(limite 5% — {'OK' if m['ok'] else 'ESTOUROU'})", "",
            "## Integridade", "",
            f"- Arestas orfas: {orfaos} (lint OK)",
            f"- Docs por dominio renderizados: {len(escritos)}", "",
            "## Lacunas estruturais", ""]
    rel += [f"- [ ] {l}" for l in lacunas_estruturais] or ["- nenhuma"]
    (ODG_DIR / "relatorio-pipeline.md").write_text("\n".join(rel) + "\n", encoding="utf-8")

    print(f"[render] {len(escritos)} docs em casos/tiny/odg/dominios/")
    print(f"[fim] {stats['duracao_s']}s — artefatos em casos/tiny/odg/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
