"""Testes dos matchers (pass1, pass2) e do linter do pipeline ODG."""

import pytest

from pipeline import lint as lint_mod, pass1_structural, pass2_naming
from pipeline.util import extract_resource, norm_resource


def _node(node_id, domain, consumes=None, produces=None, req_refs=(), resp_refs=(),
          method="GET", path="/x"):
    return {
        "id": node_id, "method": method, "path": path, "domain": domain,
        "operationId": node_id, "source": {"kind": "openapi", "ref": "spec"},
        "summary": "", "consumes": consumes or [], "produces": produces or [],
        "requestRefs": list(req_refs), "responseRefs": list(resp_refs),
    }


def _field(path, ftype="integer", origin="body"):
    parts = path.split(".")
    return {"path": path, "name": parts[-1],
            "parent": parts[-2] if len(parts) > 1 else None,
            "type": ftype, "in": origin, "description": ""}


# --- pass1: match exato nome+tipo -------------------------------------------

def test_pass1_nome_tipo_exato():
    prod = _node("tiny.v3.pedidos.Obter", "pedidos",
                 produces=[_field("listaPreco.id")])
    cons = _node("tiny.v3.pedidos.Criar", "pedidos",
                 consumes=[_field("listaPreco.id")], method="POST", path="/pedidos")
    edges = pass1_structural.run([prod, cons])
    assert len(edges) == 1
    e = edges[0]
    assert e["from"] == "tiny.v3.pedidos.Obter" and e["to"] == "tiny.v3.pedidos.Criar"
    assert e["confidence"] == 0.85 and e["evidence"][0]["kind"] == "schema-match"


def test_pass1_nome_igual_tipo_diferente_nao_casa():
    prod = _node("a.P", "a", produces=[_field("x.id", "integer")])
    cons = _node("b.C", "b", consumes=[_field("x.id", "string")], method="POST")
    assert pass1_structural.run([prod, cons]) == []


def test_pass1_ref_compartilhado():
    prod = _node("a.P", "a", resp_refs=["PedidoModel"])
    cons = _node("b.C", "b", req_refs=["PedidoModel"], method="POST")
    edges = pass1_structural.run([prod, cons])
    assert len(edges) == 1 and edges[0]["confidence"] == 0.95


# --- pass2: sufixo Id / path template ---------------------------------------

def test_pass2_sufixo_id():
    prod = _node("tiny.v3.contatos.Obter", "contatos", produces=[_field("id")])
    cons = _node("tiny.v3.pedidos.Criar", "pedidos",
                 consumes=[_field("idContato")], method="POST", path="/pedidos")
    edges = pass2_naming.run([prod, cons], [])
    assert len(edges) == 1
    e = edges[0]
    assert e["from"] == "tiny.v3.contatos.Obter"
    assert e["confidence"] == 0.7 and e["evidence"][0]["kind"] == "naming-heuristic"


def test_pass2_campo_aninhado_pai():
    prod = _node("tiny.v3.vendedores.Listar", "vendedores", produces=[_field("id")])
    cons = _node("tiny.v3.pedidos.Criar", "pedidos",
                 consumes=[_field("vendedor.id")], method="POST", path="/pedidos")
    edges = pass2_naming.run([prod, cons], [])
    assert len(edges) == 1 and edges[0]["from"] == "tiny.v3.vendedores.Listar"


def test_pass2_so_pares_nao_resolvidos():
    prod = _node("tiny.v3.contatos.Obter", "contatos", produces=[_field("id")])
    cons = _node("tiny.v3.pedidos.Criar", "pedidos",
                 consumes=[_field("idContato")], method="POST", path="/pedidos")
    existente = {"from": prod["id"], "to": cons["id"], "type": "consumes",
                 "field": "idContato", "confidence": 0.85,
                 "evidence": [{"kind": "schema-match", "ref": "x"}],
                 "validated": False, "validatedAt": None}
    edges = pass2_naming.run([prod, cons], [existente])
    assert len(edges) == 1  # nao duplicou par ja resolvido


def test_extract_resource_e_normalizacao():
    assert extract_resource(_field("idContato")) == "contato"
    assert extract_resource(_field("vendedor.id")) == "vendedor"
    assert extract_resource(_field("listaPreco.id")) == "listapreco"
    assert extract_resource(_field("numeroPedido")) is None
    assert norm_resource("listas-precos") == "listapreco"
    assert norm_resource("contas-pagar") == "contapagar"
    assert norm_resource("vendedores") == "vendedor"


# --- linter ------------------------------------------------------------------

def _grafo_minimo():
    return {
        "nodes": [_node("a.P", "a", produces=[_field("id")]),
                  _node("b.C", "b", consumes=[_field("id")], method="POST")],
        "edges": [{"from": "a.P", "to": "b.C", "type": "consumes", "field": "id",
                   "confidence": 0.7,
                   "evidence": [{"kind": "naming-heuristic", "ref": "x"}],
                   "validated": False, "validatedAt": None}],
        "lacunas": [],
    }


def test_lint_grafo_valido():
    assert lint_mod.lint(_grafo_minimo()) == []


def test_lint_detecta_aresta_orfa():
    grafo = _grafo_minimo()
    grafo["edges"][0]["to"] = "no.inexistente"
    erros = lint_mod.lint(grafo)
    assert any("inexistente" in e for e in erros)


def test_lint_rename_quebra_build():
    """Prova de integridade referencial: renomear um id faz o lint falhar."""
    grafo = _grafo_minimo()
    grafo["nodes"][1]["id"] = "b.Renomeado"
    erros = lint_mod.lint(grafo)
    assert any("inexistente" in e for e in erros)


def test_lint_confidence_fora_da_tabela():
    grafo = _grafo_minimo()
    grafo["edges"][0]["confidence"] = 0.9  # naming-heuristic so aceita 0.7
    erros = lint_mod.lint(grafo)
    assert any("fora da tabela" in e for e in erros)


def test_lint_validated_exige_runtime_trace():
    grafo = _grafo_minimo()
    grafo["edges"][0]["validated"] = True
    erros = lint_mod.lint(grafo)
    assert any("validated=true" in e for e in erros)
