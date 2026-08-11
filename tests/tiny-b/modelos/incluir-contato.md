# Modelo — tiny.v2.contatos.incluir

> Artefato ODG de endpoint isolado (spec v3.2). Fonte: `tests/tiny/fontes/incluir-contato.md`. Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.contatos.incluir
method: POST
path: https://api.tiny.com.br/api2/contato.incluir.php
domain: contatos
source:
  kind: scrape
  ref: tests/tiny/fontes/incluir-contato.md
summary: "Cria novos cadastros de contatos (clientes, fornecedores e outros), em lote"
produces: [contato.id, registro.sequencia]
consumes: [vendedor.id, contato.situacao (vocab), cidade/pais (tabelas externas)]
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.contatos.incluir → tiny.v2.contatos.obter | produces | `registros[].registro.id` → param `id` | 0.85 | schema-match: "ID do contato criado na Olist" (Retorno, nota 11) |
| tiny.v2.vendedores.pesquisar → tiny.v2.contatos.incluir | consumes | `vendedor.id` → `id_vendedor` | 0.7 | naming-heuristic + doc-note: "O ID do vendedor informado deve existir no sistema, caso contrário retornará erro" (nota 7) |
| tiny.v2.contatos.incluir → tiny.v2.pedidos.incluir | produces | `contato.codigo/nome` → `cliente.*` | 0.7 | naming-heuristic + doc-note do incluir-pedido ("Campos de código buscam registros existentes") |
| tiny.v2.contatos.incluir → tiny.v2.tabelas.lista-municipios (stub external) | consumes | `cidade` | 0.5 | doc-note: "Os valores de cidade e país devem estar de acordo com as tabelas oficiais de municípios e países" (nota 3); existência: nav-v2.txt `/api-v2/tabelas/lista-municipios` |
| tiny.v2.contatos.incluir → tiny.v2.tabelas.lista-paises (stub external) | consumes | `pais` | 0.5 | doc-note: nota 3 (idem); existência: nav-v2.txt `/api-v2/tabelas/lista-paises` |
| tiny.v2.contatos.incluir → tiny.v2.tabelas.codigos-erros (stub external) | consumes | `codigo_erro` | 0.5 | doc-note: "Consulte a tabela de códigos de erro" (Observações); existência: nav-v2.txt |

## Metadados por campo (request) — documented, seções indicadas

### Envelope + principais

| campo | type | required | vocab | slot | match_role | default_source |
|---|---|---|---|---|---|---|
| token / formato | string | sim | [json] | informable | none | — |
| contato (objeto) | object | sim | — | data | none | array `contatos[]` permite lote (Observações) |
| sequencia | int | **sim** | free | data | none | "identificar cada contato no retorno" (Observações) |
| codigo | string(30) | não | free | informable | blocking-key | — |
| nome | string(50) | **sim** | free | data | match-evidence | — |
| situacao | string(1) | **sim** | enum: [A, I, S] — **diverge** de obter (A/E/I/S) e pesquisar ("Ativo"/"Excluido") → `divergencia-intra-fonte` | data | none | — |
| tipo_pessoa | string(1) | não | enum: [F, J, E] | data | none | — |
| cpf_cnpj | string(18) | não | free (cpf_cnpj) | data | blocking-key | — |

### Demais grupos (proveniência por tabela, documented)

- Informações pessoais (ie, rg, im, estadoCivil, profissao, sexo, data_nascimento, naturalidade, pais/mães): **aplicáveis só a tipo_pessoa="F"** (nota 1) → constraint conditional; sexo enum [masculino, feminino]; data_nascimento dd/mm/aaaa (nota 2).
- Endereço principal: cidade/país conforme tabelas oficiais (nota 3).
- Endereço de cobrança: só se diferente do principal (nota 4) → constraint.
- Comerciais: crt [0,1,3] **desconsiderado para tipo F** (nota 5); limite_credito separador "." (nota 6); contribuinte [0,1,2,9]; id_vendedor deve existir (nota 7); nome_vendedor desconsiderado se id_vendedor (nota 8).
- Listas: tipos_contato[].tipo (condicional), pessoas_contato[].{nome,telefone,ramal,email,departamento}.

## Metadados por campo (response) — documented, seção Retorno

`retorno.{status_processamento,status,codigo_erro,erros[]}`; `registros[].registro.{sequencia,status,codigo_erro,id,erros[]}`. `registro.id` requestable → obter-contato. **Semântica de falha parcial**: exemplo "Erro - Dados inválidos" tem `retorno.status="OK"` com `registro.status="Erro"` cod. 6 — erro por registro não derruba o lote (documented pelo exemplo).

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Cadastrar cliente/fornecedor que não existe antes de criar pedido; carga em lote de contatos."
  when_not_to_use: "Para atualizar contato existente (endpoint de alteração fora de escopo: /api-v2/contatos/alterar-contato)."
  side_effects: []   # nenhum efeito colateral em prosa além da própria criação
risk: write
idempotent: unknown   # doc não trata dedup por cpf_cnpj/codigo → lacuna
auth: "token estático por request (form-encoded)"
errors:
  - {status: "codigo_erro=2", condition: "token invalido", action: "corrigir token", evidence: "Erro - Token inválido"}
  - {status: "registro.codigo_erro=6", condition: "\"Campo obrigatório não informado: nome\"", action: "preencher nome; verificar registros[] individualmente mesmo com status raiz OK", evidence: "Erro - Dados inválidos"}
  - {status: "codigo_erro=?", condition: "id_vendedor inexistente", action: "pesquisar vendedor antes", evidence: "\"deve existir no sistema, caso contrário retornará erro\" (nota 7) — código não documentado → lacuna"}
constraints:
  - {type: OnlyOne, fields: [id_vendedor, nome_vendedor], evidence: "nota 8: nome_vendedor desconsiderado se id_vendedor informado"}
  - {type: relational, fields: [campos_pessoais, tipo_pessoa], evidence: "nota 1: campos pessoais só se tipo_pessoa=\"F\""}
  - {type: relational, fields: [crt, tipo_pessoa], evidence: "nota 5: CRT desconsiderado para \"F\""}
  - {type: relational, fields: [endereco_*_cobranca, endereco_principal], evidence: "nota 4: cobrança só se diferente do principal"}
  - {type: Requires, fields: [sequencia, nome, situacao], evidence: "tabela Campos principais (obrigatórios)"}
examples:
  - "curl (JSON inline) + PHP (lote com tipos_contato); Sucesso; Erros (reais da fonte)"
```

## Lacunas locais

- [ ] Idempotência/dedup: o que acontece ao incluir contato com cpf_cnpj ou codigo já existente?
- [ ] Vocab `situacao` divergente entre as 3 páginas de contato → `divergencia-intra-fonte`.
- [ ] Código de erro para vendedor inexistente.
- [ ] Tamanho máximo do lote (`contatos[]`) não documentado.
