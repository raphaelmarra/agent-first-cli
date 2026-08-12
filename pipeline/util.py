"""Utilitarios compartilhados do pipeline ODG (Etapa 1)."""

import re

HTTP_METHODS = {"get", "put", "post", "delete", "patch"}
SCHEMA_PREFIX = "#/components/schemas/"
WRITE_METHODS = {"POST", "PUT", "PATCH", "DELETE"}

# Stopwords removidas ao extrair "recurso" de nomes compostos (idListaDePreco -> lista preco).
_STOPWORDS = {"de", "da", "do", "e", "a", "o"}


def singularize(token: str) -> str:
    """Singular/plural simples (heuristica RESTler, PT/EN): ies->y; 'es' apos consoante
    -> remove 'es' (vendedores->vendedor); 's' apos vogal -> remove 's' (precos->preco)."""
    if len(token) > 3 and token.endswith("ies"):
        return token[:-3] + "y"
    if len(token) > 3 and token.endswith("es") and token[-3] not in "aeiou":
        return token[:-2]
    if len(token) > 2 and token.endswith("s") and not token.endswith("ss"):
        return token[:-1]
    return token


def split_tokens(name: str) -> list[str]:
    """Quebra camelCase / kebab-case / snake_case em tokens minusculos."""
    parts = re.split(r"[-_\s]+", name)
    tokens: list[str] = []
    for part in parts:
        tokens.extend(t.lower() for t in re.findall(r"[A-Z]+(?![a-z])|[A-Z]?[a-z0-9]+", part) if t)
    return tokens


def strip_accents(s: str) -> str:
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s)
                   if unicodedata.category(c) != "Mn")


def norm_resource(name: str) -> str:
    """Normaliza um nome de recurso: sem acento, tokens singulares, sem stopwords."""
    tokens = [t for t in split_tokens(strip_accents(name)) if t not in _STOPWORDS]
    return "".join(singularize(t) for t in tokens)


def extract_resource(field: dict) -> str | None:
    """Extrai o recurso referenciado por um campo consumido.

    Regras (naming heuristic):
    - `id<X>` / `<X>Id` / `<X>_id`  -> recurso X (ex.: idContato -> contato)
    - folha `id` com pai `<X>`      -> recurso X (ex.: vendedor.id -> vendedor)
    """
    name = field.get("name", "")
    parent = field.get("parent")
    if name == "id":
        return norm_resource(parent) if parent else None
    m = re.match(r"^id([A-Z].*)$", name)
    if m:
        return norm_resource(m.group(1))
    m = re.match(r"^(.+?)(?:_id|Id)$", name)
    if m and m.group(1).lower() != "id":
        return norm_resource(m.group(1))
    return None


def ref_name(ref: str) -> str:
    return ref.split("/")[-1]
