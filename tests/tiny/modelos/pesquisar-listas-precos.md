# Modelo — pesquisar-listas-precos

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2).
> Fonte congelada: `fontes/pesquisar-listas-precos.html` + `fontes/pesquisar-listas-precos.md` (render oficial).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.listas-precos.pesquisar
method: POST
path: https://api.tiny.com.br/api2/listas.precos.pesquisa.php
domain: listas-precos
source: { kind: scrape, ref: fontes/pesquisar-listas-precos.md }
summary: "Consulta listas de preços cadastradas (id, descrição, percentual de acréscimo/desconto), paginado 100/página."
produces: [lista_preco.id, lista_preco.descricao, lista_preco.acrescimo_desconto]
consumes: [lista_preco.descricao]
```

## Parâmetros (request)

Proveniência por tabela: documented — tabela Parâmetros.

| campo | type | required | vocab | slot | match_role | notas |
|---|---|---|---|---|---|---|
| token / formato | string | sim | — / [json] | auth/data | — | envelope |
| pesquisa | string | **não** | free | informable | match-evidence | "Descrição ou **parte** da descrição da lista" — único pesquisar do escopo com `pesquisa` opcional (listagem total possível) |
| pagina | int | não | free | data | none | 100/página, padrão 1 |

## Campos (response)

Proveniência por tabela: documented — tabela Retorno + nota decimal. Todos slot `requestable`.

- Raiz: status_processamento ("conforme tabela de processamento" → L-GLOBAL-1), status, codigo_erro (condicional — **sem bloco erros[] na tabela**, mas exemplo de erro o exibe → L-PLP-1), pagina, numero_paginas.
- `registros[].registro.`: **id** (int → chave para `id_lista_preco`/`idListaPreco`), descricao (string 30), **acrescimo_desconto** (decimal, "Porcentagem" — exemplo mostra valores negativos: -5, -10 ⇒ desconto = negativo, inferred).

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Resolver id_lista_preco para pedido.incluir ou para recalcular preços em produtos.pesquisa (idListaPreco); inspecionar regra de preço do cliente (contato.id_lista_preco)."
  when_not_to_use: "Preço efetivo por produto (usar produtos.pesquisa.php com idListaPreco — esta lista só traz o percentual)."
  side_effects: []  # nenhum documentado
risk: read
idempotent: true      # inferred
auth: "token estático form-encoded" — documented
errors:
  - status: "codigo_erro = 2 (status_processamento 1)"
    condition: "token inválido"
    action: "corrigir credencial"
    evidence: '"token invalido" (Exemplos de retorno > Erro)'
constraints: []  # nenhuma inter-parâmetro documentada
examples:
  - ref: "Exemplo de chamada (PHP); retorno Sucesso (2 listas) + 1 erro" — reais da fonte
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.listas-precos.pesquisar | tiny.v2.pedidos.incluir | produces | lista_preco.id | 0.7 | naming-heuristic | `id_lista_preco` int no payload de pedido |
| tiny.v2.listas-precos.pesquisar | tiny.v2.produtos.pesquisar | produces | lista_preco.id | 0.7 | naming-heuristic | parâmetro `idListaPreco` int |
| tiny.v2.contatos.obter | tiny.v2.listas-precos.pesquisar | produces (sequence) | lista_preco.id | 0.7 | naming-heuristic | `contato.id_lista_preco` → lista do cliente |

## Lacunas

- **L-PLP-1** — bloco `erros[]` ausente da tabela de retorno (só aparece no exemplo de erro).
- **L-PLP-2** — como `acrescimo_desconto` se aplica (sobre preco? preco_promocional? base de cálculo) não documentado.
- **L-PLP-3** — comportamento de zero resultados não documentado (erro 20 como contatos/produtos? lista vazia?).

## QA (v3.2)

- Endpoint de leitura — metadados preenchidos.
- Estabilidade de prosa: re-extração 3× — estável (página curta, sem notas de rodapé).
- Auditoria adversarial: **pendente externa**.
