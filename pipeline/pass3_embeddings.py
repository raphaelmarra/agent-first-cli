"""Passada 3 — embeddings (medio): sentence-transformers all-MiniLM-L6-v2.

Similaridade de cosseno >= 0.7 sobre nome+path+descricao dos campos, top-3 produtores
por operacao consumidora. So pares nao resolvidos pelas passadas 1-2.
Confidence 0.6, evidence embedding.
"""

import numpy as np

from .util import norm_resource

THRESHOLD = 0.7
TOP_K = 3
MODEL_NAME = "all-MiniLM-L6-v2"


def _texto_campo(node: dict, f: dict) -> str:
    return f"{node['domain']} {f['path']} {f.get('description') or ''}".strip()


def _edge(frm, to, field, score):
    return {
        "from": frm, "to": to, "type": "consumes", "field": field,
        "confidence": 0.6,
        "evidence": [{"kind": "embedding",
                      "ref": f"all-MiniLM-L6-v2 cos={score:.3f} (>= {THRESHOLD})"}],
        "validated": False, "validatedAt": None,
    }


def run(nodes: list[dict], edges: list[dict], model=None) -> list[dict]:
    pares_resolvidos = {(e["from"], e["to"]) for e in edges}
    produtores = [n for n in nodes if n["produces"]]
    consumidores = [n for n in nodes if n["consumes"]]
    if model is None:
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer(MODEL_NAME)

    textos_p = [(pi, fi, _texto_campo(n, f))
                for pi, n in enumerate(produtores) for fi, f in enumerate(n["produces"])]
    emb_p = model.encode([t for _, _, t in textos_p], normalize_embeddings=True,
                         show_progress_bar=False)
    emb_p = np.asarray(emb_p)

    novos: list[dict] = []
    for consumer in consumidores:
        textos_c = [_texto_campo(consumer, f) for f in consumer["consumes"]]
        emb_c = np.asarray(model.encode(textos_c, normalize_embeddings=True,
                                        show_progress_bar=False))
        sims = emb_c @ emb_p.T  # (campos_c, campos_p)
        melhor: dict[int, tuple[float, int, int]] = {}  # produtor -> (score, ci, fi)
        for col, (pi, fi, _) in enumerate(textos_p):
            prod = produtores[pi]
            if prod["id"] == consumer["id"] or (prod["id"], consumer["id"]) in pares_resolvidos:
                continue
            ci = int(np.argmax(sims[:, col]))
            score = float(sims[ci, col])
            if score >= THRESHOLD and (pi not in melhor or score > melhor[pi][0]):
                melhor[pi] = (score, ci, fi)
        top = sorted(melhor.items(), key=lambda kv: -kv[1][0])[:TOP_K]
        for pi, (score, ci, fi) in top:
            prod = produtores[pi]
            campo = consumer["consumes"][ci]["path"]
            novos.append(_edge(prod["id"], consumer["id"], campo, score))
            pares_resolvidos.add((prod["id"], consumer["id"]))
    return edges + novos
