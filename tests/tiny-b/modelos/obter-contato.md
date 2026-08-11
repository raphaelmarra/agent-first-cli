# Modelo — tiny.v2.contatos.obter

> Artefato ODG de endpoint isolado (spec v3.2). Fonte: `tests/tiny/fontes/obter-contato.md`. Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.contatos.obter
method: POST
path: https://api.tiny.com.br/api2/contato.obter.php
domain: contatos
source:
  kind: scrape
  ref: tests/tiny/fontes/obter-contato.md
summary: "Obtém os dados completos de um contato específico pelo ID"
produces: [contato.id, contato.codigo, contato.nome, contato.cpf_cnpj, contato.id_vendedor, contato.id_lista_preco, contato.tipos_contato[], contato.pessoas_contato[]]
consumes: [contato.id]
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.contatos.pesquisar → tiny.v2.contatos.obter | consumes | `contato.id` → param `id` | 0.85 | schema-match + doc-note: "O ID do contato pode ser obtido através do endpoint de pesquisa de contatos" (Observações, link /api-v2/contatos/pesquisar-contatos) |
| tiny.v2.contatos.incluir → tiny.v2.contatos.obter | consumes | `registro.id` → param `id` | 0.85 | schema-match: "registros[].registro.id — ID do contato criado na Olist" (incluir-contato.md Retorno) |
| tiny.v2.contatos.obter → tiny.v2.pedidos.incluir | produces | `contato.codigo/nome/cpf_cnpj` → `cliente.*` | 0.7 | naming-heuristic + doc-note do incluir-pedido (busca por código) |
| tiny.v2.contatos.obter → tiny.v2.tabelas.codigos-erros (stub external) | consumes | `codigo_erro` | 0.5 | doc-note: "Consulte a tabela de códigos de erro" (Observações); existência: nav-v2.txt |

## Metadados por campo

### Request — documented

| campo | type | required | vocab | slot | match_role |
|---|---|---|---|---|---|
| token / formato | string | sim | [json] | informable | none |
| id | int | sim | free | informable | blocking-key |

### Response — documented (~50 campos; grupos)

- Identificação: id, codigo(30), nome(50), fantasia(60), tipo_pessoa [F,J,E], cpf_cnpj(18), ie, rg, im.
- Endereços: principal + cobrança (`*_cobranca`).
- Contato: contatos(100, pessoas), fone/fax/celular(40), email, email_nfe, site.
- Fiscais/comerciais: crt(1, "Código de regime tributário"), limite_credito, id_lista_preco, id_vendedor, nome_vendedor(50).
- Pessoa física: estadoCivil, profissao, sexo ["masculino","feminino"], data_nascimento, naturalidade, nome_pai/cpf_pai/nome_mae/cpf_mae — **retornados apenas para tipo "F"** (Observações).
- Situação: `contato.situacao` string(1) vocab [A, E, I, S] ("A (Ativo), E (Excluído), I (Inativo), S (Sem movimento)") — **diverge** de pesquisar-contatos (["Ativo","Excluido"]) e incluir-contato ([A,I,S]) → `divergencia-intra-fonte`.
- Listas: tipos_contato[].tipo ("Cliente, Fornecedor, etc."), pessoas_contato[].
- data_atualizacao marcada **obrigatório** no retorno (única ocorrência de campo obrigatório na resposta).
- Todos requestable.

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Ler cadastro completo do contato (endereços, fiscal, limite) para montar o cliente do pedido ou validar dados."
  when_not_to_use: "Sem o id — usar tiny.v2.contatos.pesquisar primeiro."
  side_effects: []
risk: read
idempotent: true   # inferred: consulta
auth: "token estático por request (form-encoded)"
errors:
  - {status: "codigo_erro=2", condition: "token invalido", action: "corrigir token", evidence: "Erro - Token inválido"}
  - {status: "codigo_erro=32", condition: "\"Contato não localizado\"", action: "resolver id via tiny.v2.contatos.pesquisar", evidence: "Erro - Contato não encontrado"}
constraints: []   # 1 param de negócio — checklist: preenchido
examples:
  - "curl + PHP; Sucesso (contato PF completo); Erros (reais da fonte)"
```

## Lacunas locais

- [ ] Divergência de vocab `situacao` (A/E/I/S vs "Ativo"/"Excluido" vs A/I/S) → `divergencia-intra-fonte`.
- [ ] Shape de `pessoas_contato[]` no retorno não detalhado (subcampos só documentados no incluir).
- [ ] `crt` aqui é string(1) sem valores; incluir documenta [0,1,3] → vocab vem do irmão; tabela de regimes (nav: `/api-v2/tabelas/lista-regimes-tributarios`) fora de escopo.
