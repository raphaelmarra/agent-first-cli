"""Passada 1 — estrutural (gratis): schema-match.

1a) $ref de schema compartilhado entre request do consumidor e response 2xx do produtor
    -> confidence 0.95.
1b) match exato nome+tipo (path achatado completo) entre campo produzido e consumido
    -> confidence 0.85 (algoritmo RestTestGen).
"""

from .util import ref_name

MAX_REFS_COMPARTILHADOS = 10  # $ref usado por mais produtores que isto e generico (envelope/paginacao)


def _edge(frm, to, field, confidence, ref):
    return {
        "from": frm, "to": to, "type": "consumes", "field": field,
        "confidence": confidence,
        "evidence": [{"kind": "schema-match", "ref": ref}],
        "validated": False, "validatedAt": None,
    }


def match_ref_compartilhado(nodes: list[dict]) -> list[dict]:
    produtores_por_ref: dict[str, list[dict]] = {}
    for n in nodes:
        for r in n["responseRefs"]:
            produtores_por_ref.setdefault(r, []).append(n)
    edges: list[dict] = []
    seen: set[tuple] = set()
    for consumer in nodes:
        for r in consumer["requestRefs"]:
            produtores = produtores_por_ref.get(r, [])
            if len(produtores) > MAX_REFS_COMPARTILHADOS:
                continue
            for prod in produtores:
                if prod["id"] == consumer["id"]:
                    continue
                key = (prod["id"], consumer["id"], r)
                if key in seen:
                    continue
                seen.add(key)
                edges.append(_edge(
                    prod["id"], consumer["id"], r, 0.95,
                    f"{consumer['id']}.request -> $ref {r} <- {prod['id']}.response"))
    return edges


def match_nome_tipo(nodes: list[dict]) -> list[dict]:
    """Match exato nome+tipo: path achatado completo + tipo identicos.

    Exige pelo menos um '.' no path (folha aninhada) para nao casar `id` genericos.
    """
    idx: dict[tuple[str, str], list[dict]] = {}
    for n in nodes:
        for f in n["produces"]:
            p = f["path"].lower()
            if "." not in p:
                continue
            idx.setdefault((p, f["type"]), []).append(n)
    edges: list[dict] = []
    seen: set[tuple] = set()
    for consumer in nodes:
        for f in consumer["consumes"]:
            p = f["path"].lower()
            if "." not in p:
                continue
            for prod in idx.get((p, f["type"]), []):
                if prod["id"] == consumer["id"]:
                    continue
                key = (prod["id"], consumer["id"], f["path"])
                if key in seen:
                    continue
                seen.add(key)
                edges.append(_edge(
                    prod["id"], consumer["id"], f["path"], 0.85,
                    f"nome+tipo exato: {f['path']} ({f['type']}) "
                    f"{prod['id']}.response -> {consumer['id']}.request"))
    return edges


def run(nodes: list[dict]) -> list[dict]:
    edges = match_ref_compartilhado(nodes)
    pares = {(e["from"], e["to"]) for e in edges}
    for e in match_nome_tipo(nodes):
        if (e["from"], e["to"]) not in pares:
            pares.add((e["from"], e["to"]))
            edges.append(e)
    return edges
