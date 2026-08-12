"""Render YAML -> Markdown por dominio (Jinja2; desvio documentado: spec diz Nunjucks).

Formato canonico do spec: Instructions (regras imperativas e armadilhas), Endpoints com
proposito + params enxutos + arestas inline (Produz: / Consumido por: / Escreve em:),
Optional para edge cases. Idempotente: dois renders seguidos produzem diff vazio.
Markdown de dominio e artefato GERADO — nunca editado a mao.
"""

from pathlib import Path

from jinja2 import Environment, StrictUndefined

TEMPLATE = """# Dominio: {{ dominio }}

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions
{% for regra in instructions %}
- {{ regra }}
{% endfor %}
## Endpoints
{% for ep in endpoints %}
### {{ ep.method }} {{ ep.path }} — `{{ ep.id }}`

{{ ep.summary or "(sem summary na spec)" }}

- Consome: {% if ep.consumes %}{% for c in ep.consumes %}`{{ c }}`{% if not loop.last %}, {% endif %}{% endfor %}{% else %}—{% endif %}
- Produz: {% if ep.produces %}{% for c in ep.produces %}`{{ c }}`{% if not loop.last %}, {% endif %}{% endfor %}{% else %}—{% endif %}
{% if ep.out_edges %}
- Arestas (como produtor):
{% for e in ep.out_edges %}
  - Produz: `{{ e.field }}` -> `{{ e.to }}` ({{ e.confidence }}, {{ e.kind }})
{% endfor %}
{% endif %}
{% if ep.in_edges %}
- Arestas (como consumidor):
{% for e in ep.in_edges %}
  - Consumido de: `{{ e.from }}` via `{{ e.field }}` ({{ e.confidence }}, {{ e.kind }})
{% endfor %}
{% endif %}
{% if ep.writes %}
- Arestas de escrita:
{% for e in ep.writes %}
  - **Escreve em:** `{{ e.to }}` via `{{ e.field }}` ({{ e.confidence }}, {{ e.kind }})
{% endfor %}
{% endif %}
{% endfor %}
## Optional

{% if lacunas %}
Lacunas do dominio (registradas, nunca inventadas):
{% for l in lacunas %}
- [ ] {{ l }}
{% endfor %}
{% else %}
Sem lacunas registradas neste dominio.
{% endif %}
{% if candidatos %}
Candidatos a revisao LLM (passada 4) neste dominio:
{% for c in candidatos %}
- {{ c }}
{% endfor %}
{% endif %}
"""


def _edge_view(e: dict) -> dict:
    return {
        "from": e["from"], "to": e["to"], "field": e["field"],
        "confidence": e["confidence"], "kind": e["evidence"][0]["kind"],
    }


def build_context(graph: dict, dominio: str, queue: dict) -> dict:
    nodes = sorted((n for n in graph["nodes"] if n["domain"] == dominio),
                   key=lambda n: (n["path"], n["method"]))
    edges = graph["edges"]
    out_por_no: dict[str, list] = {}
    in_por_no: dict[str, list] = {}
    writes_por_no: dict[str, list] = {}
    for e in edges:
        if e["type"] == "writes":
            writes_por_no.setdefault(e["from"], []).append(_edge_view(e))
        else:
            out_por_no.setdefault(e["from"], []).append(_edge_view(e))
            in_por_no.setdefault(e["to"], []).append(_edge_view(e))
    endpoints = []
    for n in nodes:
        endpoints.append({
            "id": n["id"], "method": n["method"], "path": n["path"],
            "summary": n["summary"],
            "consumes": sorted({f["path"] for f in n["consumes"]}),
            "produces": sorted({f["path"] for f in n["produces"]}),
            "out_edges": sorted(out_por_no.get(n["id"], []),
                                key=lambda e: (e["to"], e["field"])),
            "in_edges": sorted(in_por_no.get(n["id"], []),
                               key=lambda e: (e["from"], e["field"])),
            "writes": sorted(writes_por_no.get(n["id"], []),
                             key=lambda e: (e["to"], e["field"])),
        })

    externos_in = sorted({e["from"] for e in edges
                          if any(n["id"] == e["to"] for n in nodes)
                          and not any(n["id"] == e["from"] for n in nodes)})
    externos_out = sorted({e["to"] for e in edges
                           if any(n["id"] == e["from"] for n in nodes)
                           and not any(n["id"] == e["to"] for n in nodes)})
    instructions = [
        "Consulte as arestas inline de cada endpoint antes de encadear chamadas.",
        "Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.",
    ]
    if externos_in:
        instructions.append(
            "Este dominio consome dados produzidos fora dele: " + ", ".join(
                f"`{x}`" for x in externos_in) + ".")
    if externos_out:
        instructions.append(
            "Este dominio produz dados consumidos fora dele: " + ", ".join(
                f"`{x}`" for x in externos_out) + ".")
    low_write = [c["op"] for c in queue.get("candidatos", [])
                 if c["kind"] == "write-op-low-edges" and
                 any(n["id"] == c["op"] for n in nodes)]
    for op in sorted(low_write):
        instructions.append(
            f"ARMADILHA: `{op}` e endpoint de escrita com <2 arestas mapeadas — "
            "dependencias provaveis nao detectadas estaticamente (fila da passada 4).")

    lacunas = [l for l in graph.get("lacunas", []) if dominio in l.lower()]
    candidatos = sorted({c["op"] for c in queue.get("candidatos", [])
                         if c.get("op") and any(n["id"] == c["op"] for n in nodes)})
    return {"dominio": dominio, "instructions": instructions, "endpoints": endpoints,
            "lacunas": sorted(lacunas), "candidatos": candidatos}


def render(graph: dict, queue: dict, out_dir: Path) -> list[Path]:
    env = Environment(undefined=StrictUndefined, keep_trailing_newline=True)
    template = env.from_string(TEMPLATE)
    out_dir.mkdir(parents=True, exist_ok=True)
    escritos: list[Path] = []
    dominios = sorted({n["domain"] for n in graph["nodes"]})
    for dominio in dominios:
        ctx = build_context(graph, dominio, queue)
        path = out_dir / f"{dominio}.md"
        path.write_text(template.render(**ctx), encoding="utf-8")
        escritos.append(path)
    # remove renders obsoletos de dominios que nao existem mais
    for antigo in out_dir.glob("*.md"):
        if antigo.stem not in dominios:
            antigo.unlink()
    return escritos
