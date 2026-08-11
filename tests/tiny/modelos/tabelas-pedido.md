# Modelo — tabelas-pedido

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2).
> Fonte congelada: `fontes/tabelas-pedido.html` + `fontes/tabelas-pedido.md` (render oficial).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.tabelas.pedido
method: POST
path: https://api.tiny.com.br/api2/tabelas.pedido.php
domain: tabelas
source: { kind: scrape, ref: fontes/tabelas-pedido.md }
summary: "Retorna tabelas auxiliares de pedidos: situações, formas de pagamento, formas de frete, tipos de desconto."
produces: [situacao_pedido.*, forma_pagamento.*, forma_frete.*, tipo_desconto.*]
consumes: []
```

## Parâmetros (request)

| campo | type | required | vocab | slot | provenance | evidence |
|---|---|---|---|---|---|---|
| token / formato | string | sim | — / [json] | auth/data | documented | tabela Parâmetros |

## Campos (response)

**Não documentados** — sem tabela de retorno nem exemplo de resposta. Apenas prosa (Descrição): "Retorna tabelas auxiliares como: Situações de pedido, Formas de pagamento, Formas de frete, Tipos de desconto" ("como" ⇒ lista possivelmente não exaustiva) → **L-TPD-1**.

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Resolver vocabs de escrita/leitura de pedido: situacao (incluir, pesquisar), forma_pagamento, forma_envio/forma_frete, tipos de desconto — antes de escrever ou para interpretar leituras."
  when_not_to_use: "Tabelas de outros domínios (contato, produto, nota — stubs na nav); status de processamento/códigos de erro (stub tabelas/codigos-erros)."
  side_effects: []  # nenhum documentado
risk: read
idempotent: true      # inferred
auth: "token estático form-encoded" — documented
errors: []            # nenhum exemplo na fonte → L-TPD-2
constraints: []       # sem parâmetros de negócio
examples:
  - ref: "Exemplo de chamada (curl)" — real da fonte; **sem exemplo de retorno** → L-TPD-1
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.tabelas.pedido | tiny.v2.pedidos.incluir | produces (vocab) | situacao | 0.5 | doc-note | '"Situação conforme tabela de pedidos" (incluir-pedido, Dados Gerais)' |
| tiny.v2.tabelas.pedido | tiny.v2.pedidos.pesquisar | produces (vocab) | situacao | 0.5 | doc-note | '"conforme tabela de situações" (pesquisar-pedidos, Parâmetros)' |
| tiny.v2.tabelas.pedido | tiny.v2.pedidos.obter | produces (vocab) | situacao | 0.5 | doc-note | '"Conforme tabela Situações dos Pedidos" (obter-pedido, Dados Gerais)' |
| tiny.v2.tabelas.pedido | tiny.v2.pedidos.incluir | produces (vocab) | forma_envio / forma_frete | 0.5 | doc-note | '"Forma conforme tabela" / "Forma cadastrada (ex: PAC)" (incluir-pedido, Transportadora e Frete) — tabela citada sem nomear endpoint; associação a este nó é inferred |

## Lacunas

- **L-TPD-1** — schema do retorno indocumentado (quais tabelas, quais campos, formato).
- **L-TPD-2** — erros indocumentados.
- **L-TPD-3** — divergência de vocab de situações entre páginas (obter lista 8 valores; pesquisa exemplifica "Atendido"; alterar cita "aberto"/"aprovado") — este endpoint é a resolução presumida, mas sem retorno documentado não se pode confirmar.

## QA (v3.2)

- Endpoint de leitura — metadados preenchidos ou lacuna registrada.
- Estabilidade de prosa: lista de tabelas re-extraída 3× — estável.
- Auditoria adversarial: **pendente externa**.
