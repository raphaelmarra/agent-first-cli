"""Passada 2 — naming (barato): heursticas RESTler.

Sufixos `Id`/`_id`, path template `/pedidos/{idPedido}` <-> campo, singular/plural simples.
So processa pares (produtor, consumidor) nao resolvidos pela passada 1.
Confidence 0.7, evidence naming-heuristic.
"""

from .util import extract_resource, norm_resource


def _edge(frm, to, field, ref):
    return {
        "from": frm, "to": to, "type": "consumes", "field": field,
        "confidence": 0.7,
        "evidence": [{"kind": "naming-heuristic", "ref": ref}],
        "validated": False, "validatedAt": None,
    }


def run(nodes: list[dict], edges: list[dict]) -> list[dict]:
    pares_resolvidos = {(e["from"], e["to"]) for e in edges}
    # produtores por dominio normalizado (singular) que produzem folha `id`
    prod_por_recurso: dict[str, list[dict]] = {}
    for n in nodes:
        produz_id = any(f["name"] == "id" for f in n["produces"])
        if produz_id:
            prod_por_recurso.setdefault(norm_resource(n["domain"]), []).append(n)
    novos: list[dict] = []
    vistos: set[tuple] = set()
    for consumer in nodes:
        for f in consumer["consumes"]:
            recurso = extract_resource(f)
            if not recurso:
                continue
            for prod in prod_por_recurso.get(recurso, []):
                if prod["id"] == consumer["id"]:
                    continue
                if (prod["id"], consumer["id"]) in pares_resolvidos:
                    continue
                key = (prod["id"], consumer["id"], f["path"])
                if key in vistos:
                    continue
                # tipo compativel quando ambos informados
                tipos_prod = {pf["type"] for pf in prod["produces"] if pf["name"] == "id"}
                if tipos_prod and f["type"] not in tipos_prod:
                    continue
                vistos.add(key)
                novos.append(_edge(
                    prod["id"], consumer["id"], f["path"],
                    f"naming: campo `{f['path']}` -> recurso `{recurso}`; "
                    f"produtor {prod['method']} {prod['path']} produz `id`"))
    pares_resolvidos |= {(e["from"], e["to"]) for e in novos}
    return edges + novos
