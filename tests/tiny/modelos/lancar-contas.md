# Modelo — lancar-contas

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2).
> Fonte congelada: `fontes/lancar-contas.html` + `fontes/lancar-contas.md` (render oficial).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.pedidos.lancar-contas
method: POST
path: https://api.tiny.com.br/api2/pedido.lancar.contas.php
domain: pedidos
source: { kind: scrape, ref: fontes/lancar-contas.md }
summary: "Gera automaticamente contas a receber a partir das parcelas configuradas no pedido."
produces: [conta_receber.id, conta_receber.numero_doc]
consumes: [pedido.id, pedido.parcelas]
```

## Parâmetros (request)

Proveniência por tabela: documented — tabela Parâmetros.

| campo | type | required | vocab | slot | match_role | notas |
|---|---|---|---|---|---|---|
| token / formato | string | sim | — / [json] | auth/data | — | envelope |
| id | int | sim | free | informable | blocking-key | "ID do pedido" |

## Campos (response)

Documented — bloco Retorno: retorno.status_processamento (int), retorno.status ("OK"), retorno.registros[].registro.**id** (int), retorno.registros[].registro.**numero_doc** (string, ex. "12345/01" — formato parcelado "numero/parcela" inferred do exemplo → L-LCO-1). Sem bloco de erros documentado → L-LCO-2.

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Após criar o pedido com parcelas, para efetivar os títulos a receber no financeiro."
  when_not_to_use: "Pedido sem parcelas configuradas (efeito não documentado → L-LCO-3); para estornar, existe endpoint próprio fora do escopo (stub pedidos.estornar-contas)."
  side_effects:
    - "Cria (write) registros de contas a receber baseados nas parcelas do pedido" — documented: '"Este serviço gera automaticamente contas a receber baseadas nas parcelas configuradas no pedido." (Descrição)'
risk: write
idempotent: unknown   # dupla geração de títulos em retentativa não documentada → L-LCO-4
auth: "token estático form-encoded" — documented
errors:
  - status: "(sem exemplos de erro na fonte)"
    condition: "não documentado (pedido inexistente? sem parcelas? dupla geração?)"
    action: "obter o pedido e confirmar parcelas antes de lançar"
    evidence: 'ausência de seção de erros em fontes/lancar-contas.md'
    provenance_condition: unknown → L-LCO-2
constraints:
  - type: Requires
    fields: [id]
    evidence: 'ocorrência "obrigatório" (tabela Parâmetros)'
  - type: relational
    fields: [pedido.parcelas, conta_receber.*]
    evidence: '"contas a receber baseadas nas parcelas configuradas no pedido" (Descrição) — o payload de parcelas (incluir) determina os títulos gerados'
examples:
  - ref: "Exemplo de chamada (curl); Retorno de sucesso com numero_doc" — reais da fonte
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.pedidos.incluir / pesquisar | tiny.v2.pedidos.lancar-contas | consumes | pedido.id | 0.85 | schema-match | parâmetro `id` int (registrada nas pontas produtoras) |
| tiny.v2.pedidos.incluir | tiny.v2.pedidos.lancar-contas | consumes | pedido.parcelas | 0.5 | doc-note | "baseadas nas parcelas configuradas no pedido" — parcelas são definidas no payload de inclusão |
| tiny.v2.pedidos.lancar-contas | tiny.v2.contas-receber.pesquisar (stub, external: true) | produces | conta_receber.id / numero_doc | 0.7 | naming-heuristic | existência do nó: `"/api-v2/contas-receber/pesquisar-contas-receber"` na nav (`fontes/nav-v2.txt`); comportamento não evidenciado |
| tiny.v2.pedidos.estornar-contas (stub, external: true) | tiny.v2.pedidos.lancar-contas | (reversão) | — | 0.5 | doc-note | existência: `"/api-v2/pedidos/estornar-contas"` na nav |

## Lacunas

- **L-LCO-1** — semântica/formato de `numero_doc` ("12345/01") e do `id` retornado (id do título?) não documentados.
- **L-LCO-2** — erros indocumentados.
- **L-LCO-3** — comportamento quando o pedido não tem parcelas (gera título único? erro?).
- **L-LCO-4** — idempotência: lançar 2× duplica títulos? Crítico para agentes.
- **L-LCO-5** — papel de `parcela.destino` ("Caixa, Contas a Receber" no payload de incluir) sobre o que este endpoint gera — não documentado.

## QA (v3.2)

- Checklist escrita: `risk` ✓ `semantics` ✓ `errors` → lacuna ✓ `constraints` ✓.
- Estabilidade de prosa: descrição re-extraída 3× — estável.
- Auditoria adversarial: **pendente externa**.
