# Modelo — obter-estoque

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2).
> Fonte congelada: `fontes/obter-estoque.html` + `fontes/obter-estoque.md` (render oficial).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.produtos.obter-estoque
method: POST
path: https://api.tiny.com.br/api2/produto.obter.estoque.php
domain: produtos
source: { kind: scrape, ref: fontes/obter-estoque.md }
summary: "Consulta saldo de estoque de um produto, total e por depósito."
produces: [estoque.saldo, estoque.saldoReservado, deposito.nome]
consumes: [produto.id]
```

## Parâmetros (request)

| campo | type | required | vocab | slot | match_role | provenance | evidence |
|---|---|---|---|---|---|---|---|
| token / formato | string | sim | — / [json] | auth/data | — | documented | tabela Parâmetros |
| id | int | sim | free | informable | blocking-key | documented | "Número de identificação do produto na Olist" (tabela Parâmetros) |

## Campos (response)

Proveniência por tabela: documented — tabela Retorno + 3 notas. Todos slot `requestable`.

- Raiz padrão (status_processamento, status, codigo_erro/erros[] condicional).
- `retorno.produto.`: id, nome, codigo, unidade, **saldo** (decimal — "Saldo em estoque"), **saldoReservado** (decimal — "retornado apenas se conta possui extensão \"Reserva de Estoques\" habilitada"), **depositos[].deposito.**{nome (string 120 — **sem id de depósito** → reforça L-LES-1), desconsiderar (enum [S,N] — "indica se o saldo do depósito é considerado no total"), saldo, empresa (apelido)}.
- Nota MultiEmpresas: 'Com extensão MultiEmpresas, configure "Considerar estoque para API" nas configurações da empresa' — pré-condição de configuração.

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Pré-checagem antes de incluir pedido (erro 'Produto sem estoque disponível' de pedido.incluir) e antes de pedido.lancar.estoque.php; saldo por depósito."
  when_not_to_use: "Atualizar estoque (escrita fora do escopo — stub produtos/atualizar-estoque na nav); dados cadastrais do produto."
  side_effects: []  # nenhum documentado
risk: read
idempotent: true      # inferred
auth: "token estático form-encoded" — documented
errors:
  - status: "codigo_erro = 2 (status_processamento 1)"
    condition: "token inválido"
    action: "corrigir credencial"
    evidence: '"token invalido" (Exemplos de retorno > Erro - Token inválido)'
  - status: "codigo_erro = 32 (status_processamento 2)"
    condition: "produto não localizado"
    action: "re-resolver id via produtos.pesquisa.php"
    evidence: '"Produto não localizado" (Exemplos de retorno > Erro - Produto não localizado)'
constraints: []  # único parâmetro de negócio
examples:
  - ref: "Exemplo de chamada (PHP); retorno Sucesso (3 depósitos) + 2 erros" — reais da fonte
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.produtos.pesquisar / obter | tiny.v2.produtos.obter-estoque | consumes | produto.id | 0.85 | schema-match | parâmetro `id` int |
| tiny.v2.pedidos.lancar-estoque | tiny.v2.produtos.obter-estoque | writes | estoque.saldo | 0.5 | doc-note | (espelho da aresta em lancar-estoque: "baixa automática no estoque dos produtos contidos no pedido") |
| tiny.v2.pedidos.incluir | tiny.v2.produtos.obter-estoque | sequence | — | 0.5 | doc-note | erro documentado de incluir: "Produto PROD-001 sem estoque disponível" ⇒ checar saldo antes |
| tiny.v2.produtos.atualizar-estoque (stub, external: true) | tiny.v2.produtos.obter-estoque | writes | estoque.saldo | 0.5 | doc-note | existência: `"/api-v2/produtos/atualizar-estoque"` na nav (`fontes/nav-v2.txt`); comportamento não evidenciado |

## Lacunas

- **L-OBE-1** — resposta de depósitos traz `nome` mas não `id`; lancar-estoque exige `id_deposito` — como resolver o id? (compõe L-LES-1).
- **L-OBE-2** — saldo é em tempo real ou cacheado? Defasagem não documentada.
- **L-OBE-3** — comportamento quando extensão MultiEmpresas não tem "Considerar estoque para API" configurada (omite depósito? zera?).

## QA (v3.2)

- Endpoint de leitura — metadados preenchidos; erros com âncora.
- Estabilidade de prosa: 3 notas re-extraídas 3× — estáveis.
- Auditoria adversarial: **pendente externa**.
