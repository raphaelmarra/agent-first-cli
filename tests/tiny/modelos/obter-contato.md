# Modelo — obter-contato

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2).
> Fonte congelada: `fontes/obter-contato.html` + `fontes/obter-contato.md` (render oficial).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.contatos.obter
method: POST
path: https://api.tiny.com.br/api2/contato.obter.php
domain: contatos
source: { kind: scrape, ref: fontes/obter-contato.md }
summary: "Consulta os dados completos de um contato específico pelo ID interno."
produces: [contato.id, contato.codigo, contato.cpf_cnpj, contato.id_lista_preco, vendedor.id]
consumes: [contato.id]
```

## Parâmetros (request)

| campo | type | required | vocab | slot | match_role | provenance | evidence |
|---|---|---|---|---|---|---|---|
| token / formato | string | sim | — / [json] | auth/data | — | documented | tabela Parâmetros |
| id | int | sim | free | informable | blocking-key | documented | "Número de identificação do contato na Olist" (tabela Parâmetros) |

## Campos (response)

Proveniência por tabela: documented — tabela Retorno + notas (1)(2). Todos slot `requestable`.

- Raiz: status_processamento, status, codigo_erro/erros[] (condicional, nota 1), retorno.contato (condicional, nota 2).
- **contato.** (48 campos): id, codigo, nome, fantasia, tipo_pessoa (enum [F,J,E]), cpf_cnpj, ie, rg, im, endereco..pais (8), endereco de cobrança (7 campos `*_cobranca`), contatos (pessoas, string 100), fone/fax/celular, email, email_nfe, site, crt (string 1, "Código de regime tributário" — tipo diverge de incluir (int) → L-OBC-1), estadoCivil (int), profissao, sexo (enum [masculino, feminino]), data_nascimento, naturalidade, nome_pai/cpf_pai/nome_mae/cpf_mae, limite_credito (decimal), **situacao (string 1, enum [A, E, I, S]** — diverge de pesquisar → L-CON-4), obs, id_lista_preco (int), id_vendedor, nome_vendedor, data_criacao, **data_atualizacao (obrigatório** — único campo não-condicional dentro de contato, conforme tabela), tipos_contato[].tipo (ex.: Cliente, Fornecedor), pessoas_contato[] (array — **campos internos não expandidos nesta página** → L-OBC-2).
- Regra documentada: "Campos de pessoa física (estado civil, profissão, etc.) são retornados apenas para contatos do tipo \"F\"" (Observações).

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Ler cadastro completo do contato após resolver o id na pesquisa — pré-preencher payload de pedido, validar lista de preço/vendedor do cliente."
  when_not_to_use: "Descobrir o contato sem id (usar contatos.pesquisa.php — a própria fonte aponta: 'O ID do contato pode ser obtido através do endpoint de pesquisa de contatos')."
  side_effects: []  # nenhum documentado
risk: read
idempotent: true      # inferred
auth: "token estático form-encoded" — documented
errors:
  - status: "codigo_erro = 2 (status_processamento 1)"
    condition: "token inválido"
    action: "corrigir credencial"
    evidence: '"token invalido" (Exemplo de retorno > Erro - Token inválido)'
  - status: "codigo_erro = 32 (status_processamento 2)"
    condition: "contato não localizado"
    action: "re-resolver id via contatos.pesquisa.php (cadastro pode ter sido excluído — situacao E)"
    evidence: '"Contato não localizado" (Exemplo de retorno > Erro - Contato não encontrado)'
constraints: []  # único parâmetro de negócio
examples:
  - ref: "Exemplo de chamada (curl + PHP); retorno Sucesso completo + 2 erros" — reais da fonte
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.contatos.pesquisar | tiny.v2.contatos.obter | consumes | contato.id | 0.85 | schema-match + doc-note | parâmetro `id` int + "O ID do contato pode ser obtido através do endpoint de [pesquisa de contatos](/api-v2/contatos/pesquisar-contatos)" (Observações) |
| tiny.v2.contatos.obter | tiny.v2.pedidos.incluir | produces (default_source) | cliente.* | 0.5 | doc-note | incluir: "registros encontrados carregam dados adicionais do banco" — obter é a leitura completa desses dados |
| tiny.v2.contatos.obter | tiny.v2.listas-precos.pesquisar | produces | lista_preco.id | 0.7 | naming-heuristic | `contato.id_lista_preco` |
| tiny.v2.contatos.obter | tiny.v2.vendedores.pesquisar | produces | vendedor.id | 0.7 | naming-heuristic | `contato.id_vendedor` |
| tiny.v2.tabelas.codigos-erros (stub, external: true) | tiny.v2.contatos.obter | produces (vocab) | codigo_erro | 0.5 | doc-note | link literal "[tabela de códigos de erro](/api-v2/tabelas/codigos-erros)" (Observações) |

## Lacunas

- **L-OBC-1** — `crt` declarado string(1) aqui, int(1) em incluir-contato; exemplo mostra "0" (string).
- **L-OBC-2** — estrutura interna de `pessoas_contato[]` não documentada nesta página (só em incluir-contato).
- **L-OBC-3** — campo `contatos` (string) vs `pessoas_contato` (array): sobreposição não explicada.

## QA (v3.2)

- Endpoint de leitura — metadados preenchidos; erros com âncora.
- Estabilidade de prosa: observações re-extraídas 3× — estáveis.
- Auditoria adversarial: **pendente externa**.
