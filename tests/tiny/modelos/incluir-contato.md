# Modelo — incluir-contato

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2).
> Fonte congelada: `fontes/incluir-contato.html` + `fontes/incluir-contato.md` (render oficial).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.contatos.incluir
method: POST
path: https://api.tiny.com.br/api2/contato.incluir.php
domain: contatos
source: { kind: scrape, ref: fontes/incluir-contato.md }
summary: "Cria cadastros de contatos (clientes, fornecedores etc.) em lote via array contatos[]."
produces: [contato.id]
consumes: [vendedor.id, vendedor.nome]
```

## Parâmetros de envelope

| campo | type | required | notas |
|---|---|---|---|
| token / formato | string | sim | documented — tabela Parâmetros |
| contato | object | sim | "Estrutura de dados do contato conforme layout" — na prática `{"contatos":[{"contato":{...}}]}` (exemplos curl/PHP da fonte) |

## Campos (payload `contatos[].contato`)

Proveniência por tabela: documented — tabelas da seção "Estrutura do objeto contato" + notas (1)–(8). slot `data` salvo indicado; match_role `none` salvo indicado.

- **Principais:** **sequencia** (int, **obrigatório** — "identificar cada contato" no retorno; slot data), codigo (string 30; informable/blocking-key? — papel de busca na inclusão não documentado → match_role **unknown**, L-INC-C-1), **nome** (string 50, **obrigatório**), fantasia, tipo_pessoa (enum [F,J,E]), cpf_cnpj (format cpf_cnpj), **situacao** (string 1, **obrigatório**, enum [A, I, S] — sem "E" na escrita; divergências cross-page → L-CON-4).
- **Pessoais** (nota 1: "se aplicam apenas a pessoas físicas (tipo_pessoa = \"F\")" → constraint): ie, rg, im, estadoCivil (int), profissao, sexo (enum [masculino, feminino]), data_nascimento (dd/mm/aaaa, nota 2), naturalidade, nome_pai, cpf_pai, nome_mae, cpf_mae.
- **Endereço principal:** endereco, numero, complemento, bairro, cep, cidade ("conforme tabela de municípios", nota 3 → aresta lista-municipios), uf, pais ("conforme tabela de países", nota 3 → aresta lista-paises).
- **Endereço de cobrança** (7 campos `*_cobranca`; nota 4: "apenas se diferentes do endereço principal").
- **Contato:** contatos (string 100), fone, fax, celular, email, email_nfe, site.
- **Comerciais:** crt (int 1, enum [0,1,3]; nota 5: "desconsiderado para pessoas físicas" → constraint), limite_credito (decimal, "." separador, nota 6), contribuinte (string 1, enum [0,1,2,9]), **id_vendedor** (int; informable/blocking-key; nota 7: "deve existir no sistema, caso contrário retornará erro" → aresta vendedores + erro), nome_vendedor (nota 8: "desconsiderado se id_vendedor for informado" → constraint), obs.
- **Listas:** tipos_contato[].tipo (string livre, ex.: "Cliente", "Fornecedor" — sem tabela de tipos na doc v2 → L-INC-C-2), pessoas_contato[].{nome, telefone, ramal, email, departamento} (ocorrência condicional).

## Campos (response)

Proveniência por tabela: documented — tabela Retorno + notas (9)–(11). Todos slot `requestable`.

- Raiz: status_processamento, status, codigo_erro/erros[] (condicional).
- `registros[].registro.`: sequencia (int, eco do payload), status (enum [OK, Erro]), codigo_erro, **id** (int, "ID do contato criado na Olist", nota 11), erros[].erro.

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Cadastrar cliente/fornecedor que a pesquisa não encontrou, antes de criar o pedido (erro 30 de pedido.incluir: 'Cliente ... não encontrado'). Suporta lote."
  when_not_to_use: "Atualizar cadastro existente (endpoint de alteração fora do escopo — stub contatos/alterar-contato na nav); deduplicar — verificar antes via pesquisa por cpf_cnpj."
  side_effects:
    - "Erro de registro com retorno.status global \"OK\": validação é POR REGISTRO — checar registros[].registro.status mesmo com status global OK" — documented: exemplo "Erro - Dados inválidos" (status_processamento 2, status "OK", registro.status "Erro", codigo_erro 6)
risk: write
idempotent: unknown   # dedupe por cpf_cnpj/codigo não documentado → L-INC-C-3
auth: "token estático form-encoded" — documented
errors:
  - status: "codigo_erro = 2 (status_processamento 1)"
    condition: "token inválido"
    action: "corrigir credencial"
    evidence: '"token invalido" (Exemplo de retorno > Erro - Token inválido)'
  - status: "registro.codigo_erro = 6 (registro.status Erro)"
    condition: "campo obrigatório não informado"
    action: "preencher o campo nomeado na mensagem e reenviar apenas o registro falho"
    evidence: '"Campo obrigatório não informado: nome" (Exemplo de retorno > Erro - Dados inválidos)'
  - status: "(código não exemplificado)"
    condition: "id_vendedor inexistente"
    action: "resolver vendedor via vendedor.pesquisa.php antes"
    evidence: '"O ID do vendedor informado deve existir no sistema, caso contrário retornará erro" (nota 7)'
constraints:
  - type: Requires
    fields: [sequencia, nome, situacao]
    evidence: 'ocorrência "obrigatório" (tabela Campos principais)'
  - type: relational
    fields: [tipo_pessoa, campos_pessoais.*]
    evidence: '"Campos de informações pessoais se aplicam apenas a pessoas físicas (tipo_pessoa = \"F\")" (nota 1)'
  - type: relational
    fields: [tipo_pessoa, crt]
    evidence: '"O campo CRT é desconsiderado para pessoas físicas (tipo_pessoa = \"F\")" (nota 5)'
  - type: relational
    fields: [id_vendedor, nome_vendedor]
    evidence: '"O campo nome_vendedor é desconsiderado se id_vendedor for informado" (nota 8)'
  - type: relational
    fields: [endereco.*, *_cobranca]
    evidence: '"devem ser informados apenas se diferentes do endereço principal" (nota 4)'
examples:
  - ref: "Exemplo de chamada (curl + PHP com lote); retorno Sucesso + 2 erros" — reais da fonte
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.contatos.incluir | tiny.v2.contatos.obter | produces | contato.id | 0.85 | schema-match | `registro.id` int → parâmetro `id` int de obter |
| tiny.v2.contatos.incluir | tiny.v2.contatos.pesquisar | produces | contato.codigo / cpf_cnpj | 0.7 | naming-heuristic | recém-cadastrado passa a ser localizável |
| tiny.v2.contatos.incluir | tiny.v2.pedidos.incluir | sequence | contato | 0.5 | doc-note | pedido.incluir erro 30 "Cliente ... não encontrado" ⇒ incluir contato antes |
| tiny.v2.vendedores.pesquisar | tiny.v2.contatos.incluir | produces | vendedor.id | 0.7 | naming-heuristic + doc-note | nota 7: id_vendedor "deve existir no sistema" |
| tiny.v2.tabelas.lista-municipios (stub, external: true) | tiny.v2.contatos.incluir | produces (vocab) | cidade | 0.5 | doc-note | link "[tabela de cidades](/api-v2/tabelas/lista-municipios)" (Observações) + nota 3 |
| tiny.v2.tabelas.lista-paises (stub, external: true) | tiny.v2.contatos.incluir | produces (vocab) | pais | 0.5 | doc-note | nota 3: "tabelas oficiais de municípios e países"; existência: `"/api-v2/tabelas/lista-paises"` na nav (`fontes/nav-v2.txt`) |
| tiny.v2.tabelas.codigos-erros (stub, external: true) | tiny.v2.contatos.incluir | produces (vocab) | codigo_erro | 0.5 | doc-note | link literal (Observações) |
| tiny.v2.contatos.alterar (stub, external: true) | — | (alternativa) | — | 0.5 | doc-note | existência: `"/api-v2/contatos/alterar-contato"` na nav |

## Lacunas

- **L-INC-C-1** — se `codigo` atua como chave de upsert/dedupe na inclusão (como os "campos de código" de pedido.incluir) não documentado.
- **L-INC-C-2** — vocab de `tipos_contato[].tipo` sem tabela na doc v2 (valores livres? fixos?).
- **L-INC-C-3** — idempotência/dedupe (repetir mesma inclusão cria duplicata?).
- **L-CON-4** (global contatos) — `situacao` tem 3 vocabs divergentes: escrita [A,I,S], obter [A,E,I,S], pesquisa request/response ["Ativo","Excluido"].

## QA (v3.2)

- Checklist escrita: `risk` ✓ `semantics` ✓ `errors` ✓ `constraints` ✓.
- Estabilidade de prosa: notas (1)–(8) re-extraídas 3× — estáveis.
- Auditoria adversarial: **pendente externa**.
