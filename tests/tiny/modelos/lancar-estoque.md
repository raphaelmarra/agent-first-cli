# Modelo — lancar-estoque

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2).
> Fonte congelada: `fontes/lancar-estoque.html` + `fontes/lancar-estoque.md` (render oficial).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.pedidos.lancar-estoque
method: POST
path: https://api.tiny.com.br/api2/pedido.lancar.estoque.php
domain: pedidos
source: { kind: scrape, ref: fontes/lancar-estoque.md }
summary: "Dá baixa automática no estoque dos produtos contidos no pedido."
produces: []
consumes: [pedido.id, deposito.id]
```

## Parâmetros (request)

Proveniência por tabela: documented — tabela Parâmetros.

| campo | type | required | vocab | slot | match_role | notas |
|---|---|---|---|---|---|---|
| token / formato | string | sim | — / [json] | auth/data | — | envelope |
| id | int | sim | free | informable | blocking-key | "ID do pedido" |
| id_deposito | int | não | free | informable | blocking-key | "ID do depósito (padrão: principal)" — default documentado; **não há endpoint de depósitos na doc v2** (nav completa em `fontes/nav-v2.txt`) → L-LES-1 |

## Campos (response)

Documented — bloco Retorno: apenas retorno.status_processamento (int) e retorno.status ("OK"). Sem payload de dados, sem bloco de erros documentado → L-LES-2.

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Após criar/confirmar o pedido, quando a baixa de estoque deve ser efetivada (fluxo 'criar pedido' → lançar estoque → lançar contas)."
  when_not_to_use: "Pedido sem itens ou sem estoque suficiente (condição não documentada → L-LES-2); para estornar, existe endpoint próprio fora do escopo (stub pedidos.estornar-estoque)."
  side_effects:
    - "Baixa (write) no saldo de estoque dos produtos do pedido" — documented: '"Este serviço realiza a baixa automática no estoque dos produtos contidos no pedido." (Descrição)'
risk: write
idempotent: unknown   # risco de dupla baixa em retentativa não documentado → L-LES-3
auth: "token estático form-encoded" — documented
errors:
  - status: "(sem exemplos de erro na fonte)"
    condition: "não documentado (estoque insuficiente? pedido inexistente? dupla baixa?)"
    action: "pré-checagem recomendada via produto.obter.estoque.php e pedido.obter.php"
    evidence: 'ausência de seção de erros em fontes/lancar-estoque.md'
    provenance_condition: unknown → L-LES-2
constraints:
  - type: Requires
    fields: [id]
    evidence: 'ocorrência "obrigatório" (tabela Parâmetros)'
  - type: relational
    fields: [id_deposito, pedido.nome_deposito]
    evidence: 'default "principal" documentado aqui vs campo nome_deposito no payload de incluir — relação não documentada → L-LES-4'
examples:
  - ref: "Exemplo de chamada (curl); Retorno de sucesso mínimo" — reais da fonte
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.pedidos.incluir / pesquisar | tiny.v2.pedidos.lancar-estoque | consumes | pedido.id | 0.85 | schema-match | parâmetro `id` int (registrada nas pontas produtoras) |
| tiny.v2.pedidos.incluir | tiny.v2.pedidos.lancar-estoque | sequence | — | 0.5 | doc-note | fluxo implícito: incluir cria pedido "com itens", lançar dá baixa "dos produtos contidos no pedido" (Descrição) |
| tiny.v2.pedidos.lancar-estoque | tiny.v2.produtos.obter-estoque | writes | estoque.saldo | 0.5 | doc-note | "baixa automática no estoque dos produtos contidos no pedido" ⇒ altera o que obter-estoque retorna |
| tiny.v2.pedidos.estornar-estoque (stub, external: true) | tiny.v2.pedidos.lancar-estoque | (reversão) | — | 0.5 | doc-note | existência: `"/api-v2/pedidos/estornar-estoque"` na nav (`fontes/nav-v2.txt`) |

## Lacunas

- **L-LES-1** — não existe endpoint de depósitos na doc v2 para resolver `id_deposito` (nav completa checada).
- **L-LES-2** — erros completamente indocumentados (estoque insuficiente, pedido inexistente, pedido sem itens, dupla baixa).
- **L-LES-3** — idempotência: o que acontece se lançar 2× o mesmo pedido? Crítico para agentes.
- **L-LES-4** — interação entre `id_deposito` aqui e `nome_deposito` do payload de inclusão.
- **L-LES-5** — pré-condição de situação do pedido para lançar estoque não documentada (comparar com a restrição documentada de alterar-pedido).

## QA (v3.2)

- Checklist escrita: `risk` ✓ `semantics` ✓ `errors` → lacuna registrada ✓ `constraints` ✓.
- Estabilidade de prosa: descrição de baixa re-extraída 3× — estável.
- Auditoria adversarial: **pendente externa**.
