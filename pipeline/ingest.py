"""Passada 0 do pipeline ODG: swagger OpenAPI 3 -> nos do grafo.

- id estavel: tiny.v3.<dominio>.<operationId> (dominio = 1o segmento do path, sem versao; MECE)
- produces: campos das responses 2xx (achatados, $ref resolvido recursivamente com cache)
- consumes: parameters (path/query) + requestBody (achatado)
- cruza com inventario.csv da Etapa 0; divergencias -> lacunas
"""

import csv
import json
import re
from pathlib import Path

from .util import HTTP_METHODS, SCHEMA_PREFIX

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
SWAGGER_PATH = _PROJECT_ROOT / "casos" / "tiny" / "tiny-v3-swagger.json"
INVENTARIO_PATH = _PROJECT_ROOT / "casos" / "tiny" / "inventario.csv"


def _scalar_type(schema: dict) -> str:
    t = schema.get("type")
    if isinstance(t, list):
        t = next((x for x in t if x != "null"), None)
    return t or "object"


def flatten_schema(schema: dict, schemas: dict, seen: frozenset = frozenset(),
                   path: tuple = (), cache: dict | None = None):
    """Achata um schema em folhas (path, type, description) + conjunto de $refs usados.

    Resolve $ref local recursivamente (com cache por nome de schema) e para em ciclos.
    Arrays sao atravessados sem adicionar segmento ao path.
    Retorna (fields, refs) onde fields = [(path_tuple, type, description)].
    """
    fields: list[tuple[tuple, str, str]] = []
    refs: set[str] = set()

    if "$ref" in schema:
        ref = schema["$ref"]
        if not ref.startswith(SCHEMA_PREFIX):
            return fields, refs  # $ref externo: lacuna estrutural, nao inventar
        name = ref[len(SCHEMA_PREFIX):]
        refs.add(name)
        if name in seen or name not in schemas:
            return fields, refs  # ciclo ou ref quebrado: para aqui
        key = (name, path)
        if cache is not None and key in cache:
            sub_f, sub_r = cache[key]
            return list(sub_f), set(sub_r)
        sub_f, sub_r = flatten_schema(schemas[name], schemas, seen | {name}, path, cache)
        if cache is not None:
            cache[key] = (list(sub_f), set(sub_r))
        return sub_f, sub_r

    for sub in schema.get("allOf", []) or []:
        f, r = flatten_schema(sub, schemas, seen, path, cache)
        fields.extend(f)
        refs |= r
    for sub in schema.get("oneOf", []) or [] + schema.get("anyOf", []) or []:
        f, r = flatten_schema(sub, schemas, seen, path, cache)
        fields.extend(f)
        refs |= r

    t = _scalar_type(schema)
    if t == "object" and schema.get("properties"):
        for prop, sub in sorted(schema["properties"].items()):
            f, r = flatten_schema(sub, schemas, seen, path + (prop,), cache)
            fields.extend(f)
            refs |= r
    elif t == "array" and isinstance(schema.get("items"), dict):
        f, r = flatten_schema(schema["items"], schemas, seen, path, cache)
        fields.extend(f)
        refs |= r
    elif path:
        fields.append((path, t, (schema.get("description") or "").strip()))
    return fields, refs


def _json_schema_of(content_holder: dict) -> dict | None:
    content = (content_holder or {}).get("content") or {}
    media = content.get("application/json") or next(iter(content.values()), None)
    return (media or {}).get("schema")


def _domain_of(path: str) -> str:
    for seg in path.strip("/").split("/"):
        if seg and not re.fullmatch(r"v\d+", seg):
            return seg.lower()
    return "raiz"


def _field_dict(path_tuple, ftype, description, origin) -> dict:
    parts = list(path_tuple)
    return {
        "path": ".".join(parts),
        "name": parts[-1],
        "parent": parts[-2] if len(parts) > 1 else None,
        "type": ftype,
        "in": origin,
        "description": description,
    }


def build_nodes(swagger_path: Path = SWAGGER_PATH):
    spec = json.loads(Path(swagger_path).read_text(encoding="utf-8"))
    schemas = spec.get("components", {}).get("schemas", {})
    nodes: list[dict] = []
    for path, item in sorted(spec["paths"].items()):
        for method, op in sorted(item.items()):
            if method not in HTTP_METHODS:
                continue
            operation_id = op.get("operationId") or f"{method.upper()} {path}"
            domain = _domain_of(path)
            node = {
                "id": f"tiny.v3.{domain}.{operation_id}",
                "method": method.upper(),
                "path": path,
                "domain": domain,
                "operationId": operation_id,
                "source": {"kind": "openapi", "ref": "casos/tiny/tiny-v3-swagger.json"},
                "summary": (op.get("summary") or "").strip(),
                "consumes": [],
                "produces": [],
                "requestRefs": [],
                "responseRefs": [],
            }
            cache: dict = {}
            for p in op.get("parameters", []) or []:
                if "$ref" in p:
                    continue
                ftype = _scalar_type(p.get("schema") or {})
                node["consumes"].append({
                    "path": p["name"], "name": p["name"], "parent": None,
                    "type": ftype, "in": p.get("in", "query"),
                    "description": (p.get("description") or "").strip(),
                    "required": bool(p.get("required")),
                })
            body_schema = _json_schema_of(op.get("requestBody") or {})
            if body_schema:
                fields, refs = flatten_schema(body_schema, schemas, cache=cache)
                node["requestRefs"] = sorted(refs)
                seen_paths = set()
                for pt, ftype, desc in fields:
                    if pt in seen_paths:
                        continue
                    seen_paths.add(pt)
                    node["consumes"].append(_field_dict(pt, ftype, desc, "body"))
            resp_refs: set[str] = set()
            for code in sorted(op.get("responses", {})):
                if not str(code).startswith("2"):
                    continue
                schema = _json_schema_of(op["responses"][code])
                if not schema:
                    continue
                fields, refs = flatten_schema(schema, schemas, cache=cache)
                resp_refs |= refs
                if not node["produces"]:
                    seen_paths = set()
                    for pt, ftype, desc in fields:
                        if pt in seen_paths:
                            continue
                        seen_paths.add(pt)
                        node["produces"].append(_field_dict(pt, ftype, desc, "response"))
            node["responseRefs"] = sorted(resp_refs)
            nodes.append(node)
    return nodes, spec


def cross_inventory(nodes: list[dict], inventario_path: Path = INVENTARIO_PATH) -> list[str]:
    """Cruza grafo x inventario da Etapa 0. Divergencias viram lacunas (nunca suposicao)."""
    lacunas: list[str] = []
    inv: dict[tuple[str, str], dict] = {}
    with open(inventario_path, encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            inv[(row["method"].strip().upper(), row["path"].strip())] = row
    graph = {(n["method"], n["path"]): n for n in nodes}
    for key in sorted(set(inv) - set(graph)):
        lacunas.append(f"Endpoint no inventario Etapa 0 ausente na spec v3: {key[0]} {key[1]}")
    for key in sorted(set(graph) - set(inv)):
        lacunas.append(f"Endpoint na spec v3 ausente no inventario Etapa 0: {key[0]} {key[1]}")
    for key in sorted(set(inv) & set(graph)):
        from .util import norm_resource
        inv_dom = norm_resource(inv[key]["domain"].strip())
        g_dom = norm_resource(graph[key]["domain"])
        if inv_dom != g_dom:
            lacunas.append(
                f"Dominio divergente em {key[0]} {key[1]}: inventario='{inv_dom}' vs grafo='{g_dom}'")
    return lacunas


def find_campos_sem_produtor(nodes: list[dict]) -> list[str]:
    """Campos consumidos que referenciam recurso sem dominio produtor na API -> lacuna.

    Regra do projeto: lacuna se registra, nunca se inventa. Recurso extraido por naming
    (id<X>, <X>.id, ou 'id' de body em path cujo ultimo segmento estatico e um recurso).
    """
    from .util import extract_resource, norm_resource
    dominios = {norm_resource(n["domain"]) for n in nodes}
    lacunas: set[str] = set()
    for n in nodes:
        segmentos = [s for s in n["path"].strip("/").split("/")
                     if s and not s.startswith("{")]
        ultimo = segmentos[-1] if segmentos else None
        for f in n["consumes"]:
            recurso = extract_resource(f)
            if recurso is None and f["name"] == "id" and f["in"] == "body" \
                    and f["parent"] is None and ultimo:
                recurso = norm_resource(ultimo)
            if recurso and recurso not in dominios and recurso != norm_resource(n["domain"]):
                lacunas.add(
                    f"Campo `{f['path']}` de {n['method']} {n['path']} referencia recurso "
                    f"'{recurso}' sem endpoint produtor conhecido na API v3")
    return sorted(lacunas)
