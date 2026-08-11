# Modelo — alterar-pedido

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2).
> Fonte congelada: `fontes/alterar-pedido.html` + `fontes/alterar-pedido.md` (render oficial).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.pedidos.alterar
method: POST
path: https://api.tiny.com.br/api2/pedido.alterar.php
domain: pedidos
source: { kind: scrape, ref: fontes/alterar-pedido.md }
summary: "Altera dados de um pedido existente substituindo completamente os dados anteriores (payload = estrutura da inclusão)."
produces: [pedido.id, pedido.numero]
consumes: [pedido.id]
```

## Parâmetros (request)

Proveniência por tabela: documented — tabela Parâmetros.

| campo | type | required | vocab | slot | match_role | notas |
|---|---|---|---|---|---|---|
| token / formato | string | sim | — / [json] | auth/data | — | envelope |
| id | int | sim | free | informable | blocking-key | "ID do pedido a ser alterado" |
| pedido | **xml** | sim | free | data | none | tipo declarado `xml` (incluir aceita xml/json) — divergência → L-ALT-1; schema = o de incluir-pedido por referência: "Utilize a mesma estrutura XML do serviço de inclusão" (Observações) |

Os campos do payload `pedido` são os do modelo `incluir-pedido` (documented por referência explícita, âncora acima). Não duplicados aqui.

## Campos (response)

Documented — bloco Retorno: retorno.status_processamento (int), retorno.status ("OK"), retorno.registros[].registro.**id** (int), retorno.registros[].registro.**numero** (int, no exemplo string "12345" → L-ALT-2). Sem tabela formal de retorno nem bloco de erros documentado → L-ALT-3.

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Corrigir/atualizar um pedido existente (itens, cliente, condições) antes do faturamento."
  when_not_to_use: "Pedidos fora de \"aberto\"/\"aprovado\" (rejeitados — ver side_effects); mudar só a situação (existe endpoint próprio fora do escopo — stub pedidos.atualizar-situacao)."
  side_effects:
    - "Substituição COMPLETA dos dados anteriores — campos omitidos são perdidos (full replace, não patch)" — documented: '"A alteração substitui completamente os dados anteriores" (Observações)'
    - "Restrição de estado: apenas pedidos com situação \"aberto\" ou \"aprovado\" podem ser alterados" — documented: '"Apenas pedidos com situação \"aberto\" ou \"aprovado\" podem ser alterados" (Observações)'
risk: write   # com perda potencial de dados por full-replace — mitigação: obter antes, reenviar tudo
idempotent: unknown   # full-replace sugere replay seguro do mesmo payload, mas side effects (estoque? contas? cliente?) não documentados → lacuna L-ALT-4
auth: "token estático form-encoded" — documented
errors:
  - status: "(sem exemplos de erro na fonte)"
    condition: "pedido em situação não alterável"
    action: "obter o pedido e checar situacao antes de alterar"
    evidence: '"Apenas pedidos com situação \"aberto\" ou \"aprovado\" podem ser alterados" (Observações)'
    provenance_condition: inferred   # a regra existe; o formato/código do erro não está documentado → L-ALT-3
constraints:
  - type: Requires
    fields: [id, pedido]
    evidence: 'ocorrência "obrigatório" de ambos (tabela Parâmetros)'
  - type: relational
    fields: [id, pedido.situacao]
    evidence: '"Apenas pedidos com situação \"aberto\" ou \"aprovado\" podem ser alterados" — pré-condição de estado do recurso, não do payload'
examples:
  - ref: "Exemplo de chamada (curl, payload truncado '...' na fonte); Retorno de sucesso" — reais da fonte (exemplo de request incompleto na própria doc → L-ALT-5)
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.pedidos.pesquisar / incluir | tiny.v2.pedidos.alterar | consumes | pedido.id | 0.85 | schema-match | parâmetro `id` int (registrada nas pontas produtoras) |
| tiny.v2.pedidos.obter | tiny.v2.pedidos.alterar | sequence | pedido (payload completo) | 0.5 | doc-note | full-replace ⇒ ler antes para reenviar tudo: "A alteração substitui completamente os dados anteriores" |
| tiny.v2.pedidos.alterar | tiny.v2.pedidos.incluir | (compartilha schema) | pedido.* | 0.5 | doc-note | "Utilize a mesma estrutura XML do serviço de inclusão" |
| tiny.v2.pedidos.atualizar-situacao (stub, external: true) | tiny.v2.pedidos.alterar | (alternativa) | pedido.situacao | 0.5 | doc-note | existência do nó: `"/api-v2/pedidos/atualizar-situacao"` na nav (`fontes/nav-v2.txt`) |

## Lacunas

- **L-ALT-1** — payload declarado `xml` apenas; incluir aceita xml/json. JSON funciona aqui?
- **L-ALT-2** — tipos inconsistentes no exemplo de retorno (`numero` string "12345" vs int).
- **L-ALT-3** — sem tabela de retorno formal nem exemplos/tabela de erros (erro de situação não alterável, id inválido, validação de campos).
- **L-ALT-4** — idempotência e side effects da alteração (re-baixa estoque? atualiza cliente como no incluir?) não documentados.
- **L-ALT-5** — exemplo de request truncado (`<pedido>...</pedido>`) na própria fonte.
- **L-ALT-6** — se alterar pedido já com estoque/contas lançados refaz os lançamentos — não documentado (acoplamento com lancar-estoque/lancar-contas).

## QA (v3.2)

- Checklist escrita: `risk` ✓ `semantics` ✓ `errors` ✓ (condição registrada; formato → lacuna) `constraints` ✓.
- Estabilidade de prosa: as 3 observações re-extraídas 3× — estáveis.
- Auditoria adversarial: **pendente externa**.
