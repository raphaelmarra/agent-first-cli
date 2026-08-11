# Modelo — tabelas-formas-pagamento

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2).
> Fonte congelada: `fontes/tabelas-formas-pagamento.html` + `fontes/tabelas-formas-pagamento.md` (render oficial).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.tabelas.formas-pagamento
method: POST
path: https://api.tiny.com.br/api2/tabelas.formas.pagamento.php
domain: tabelas
source: { kind: scrape, ref: fontes/tabelas-formas-pagamento.md }
summary: "Retorna a lista de formas de pagamento disponíveis, cada uma com seu código para uso na API."
produces: [forma_pagamento.codigo, forma_pagamento.descricao]
consumes: []
```

## Parâmetros (request)

| campo | type | required | vocab | slot | provenance | evidence |
|---|---|---|---|---|---|---|
| token / formato | string | sim | — / [json] | auth/data | documented | tabela Parâmetros |

## Campos (response)

**Não documentados** — a página não tem tabela de retorno nem exemplo de resposta. O que se sabe é prosa (Descrição):

- "Retorna lista de formas de pagamento como: Dinheiro, Cartão de Crédito, Cartão de Débito, Boleto Bancário, Transferência Bancária, PIX, Depósito, Cheque" (lista **exemplificativa** — "como" ⇒ não fechada).
- "Cada forma de pagamento inclui seu código para uso na API."
- → **L-TFP-1**: estrutura do retorno (nomes de campos, envelope) e vocab fechado indocumentados.

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Resolver o código de forma_pagamento aceito em pedido.incluir ('Código conforme tabela de formas') antes de escrever."
  when_not_to_use: "Meios/bandeiras NFe (tabela distinta, fora do escopo — stub tabelas-nota-fiscal); formas de recebimento de contas (stub contas-receber/pesquisar-formas-recebimento)."
  side_effects: []  # nenhum documentado
risk: read
idempotent: true      # inferred
auth: "token estático form-encoded" — documented
errors: []            # nenhum exemplo de erro na fonte → L-TFP-2
constraints: []       # sem parâmetros de negócio
examples:
  - ref: "Exemplo de chamada (curl)" — real da fonte; **sem exemplo de retorno** → L-TFP-1
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.tabelas.formas-pagamento | tiny.v2.pedidos.incluir | produces (vocab) | forma_pagamento | 0.5 | doc-note | '"Código conforme tabela de formas" (incluir-pedido, Informações de Pagamento)' |
| tiny.v2.tabelas.formas-pagamento | tiny.v2.pedidos.obter | produces (vocab) | forma_pagamento | 0.5 | doc-note | '"Código conforme Formas de pagamento" (obter-pedido, Pagamento)' |

## Lacunas

- **L-TFP-1** — schema do retorno e vocab fechado indocumentados (lista da Descrição é exemplificativa).
- **L-TFP-2** — erros indocumentados.
- **L-TFP-3** — relação entre os códigos desta tabela e os valores vistos nos exemplos de pedido ("dinheiro", "credito", "boleto", "crediario") não confirmada na fonte — pressupõe-se, não se afirma.

## QA (v3.2)

- Endpoint de leitura — metadados preenchidos ou lacuna registrada.
- Estabilidade de prosa: lista de formas re-extraída 3× — estável.
- Auditoria adversarial: **pendente externa**.
