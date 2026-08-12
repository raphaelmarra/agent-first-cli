# Modelo ODG — tiny.v2.contatos.incluir-contato

> Endpoint isolado: estrutura ODG embutida neste `.md` (spec Etapa 1 v3.4, "Escopo do artefato").
> Skill executada: modelar-api-agent-first v3.4 (snapshot congelado da bancada).
> Fontes: `tests/tiny/fontes/incluir-contato.md` (render `.md` oficial — base de extração) + `tests/tiny/fontes/incluir-contato.html` (fonte de auditoria). Fonte primária (portal oficial api-docs.erp.olist.com) prevalece.
> **auditoria adversarial: pendente externa**

## Nó

```yaml
id: tiny.v2.contatos.incluir-contato
method: POST
path: /api2/contato.incluir.php
url: "https://api.tiny.com.br/api2/contato.incluir.php"
domain: contatos
source:
  kind: scrape
  ref: tests/tiny/fontes/incluir-contato.md
x-source: scrape
x-confidence: high        # fonte primária, render .md oficial por página (convenção Mintlify)
summary: "Cria novos cadastros de contatos (clientes, fornecedores e outros tipos), em lote via array contatos"
produces: [contato.id]
consumes: [vendedor.id]
```

- Proveniência do nó: `documented` — evidence: "POST https://api.tiny.com.br/api2/contato.incluir.php" (seção "Endpoint"); summary ancorado em "Crie novos cadastros de clientes, fornecedores e outros tipos de contatos" (lead) e "É possível incluir múltiplos contatos em uma única chamada através do array `contatos`" (seção "Observações").

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Criar um ou vários contatos novos (cliente, fornecedor etc. — o tipo vai em tipos_contato) numa única chamada."
  when_not_to_use: "Não usar para atualizar contato existente — a página não documenta chave de deduplicação nem comportamento de update; existe endpoint irmão de alteração ('/api-v2/contatos/alterar-contato', link de navegação no HTML congelado — evidência de existência apenas)."
  side_effects:
    - "Nenhum side effect fora do cadastro do próprio contato é documentado nesta página"
  provenance: documented
  evidence: "when_to_use: seção 'Observações' ('É possível incluir múltiplos contatos em uma única chamada através do array contatos'); side_effects: leitura integral da página (passada 4) — sem notas de escrita cruzada"
risk: write
papel: null                 # nenhuma evidência documented de endpoint nativo de validação/preview/match
idempotent: unknown         # reenvio do mesmo payload: comportamento não documentado → lacuna L5
auth: "token estático por request, parâmetro form-encoded obrigatório"
  # provenance: documented — evidence: tabela 'Parâmetros': "token | string | obrigatório | Chave gerada para identificar sua empresa"; exemplo de chamada usa -d "token=SEU_TOKEN&formato=json&contato=..."
```

## Erros (status → condição → ação corretiva)

Proveniência das condições: `documented` (seção "Exemplo de retorno"). Ações corretivas: `inferred` a partir do texto do erro documentado — a fonte não prescreve ação.

| status | condição (documented) | ação corretiva (inferred) |
|---|---|---|
| `status_processamento=1`, `codigo_erro=2` | "token invalido" | Corrigir/renovar o token antes de qualquer retry |
| `status_processamento=2`, `registro.codigo_erro=6` | "Campo obrigatório não informado: nome" | Preencher o campo obrigatório indicado na mensagem e reenviar o registro |

Steering adicional (documented, exemplo "Erro - Dados inválidos"): erro de validação por registro pode vir com `retorno.status = "OK"` no nível global e `status = "Erro"` dentro de `registros[].registro` — o agente DEVE inspecionar cada registro, não apenas o status global.

## Constraints (IDL)

```yaml
constraints:
  - type: relational
    fields: [tipo_pessoa, ie, rg, im, estadoCivil, profissao, sexo, data_nascimento, naturalidade, nome_pai, cpf_pai, nome_mae, cpf_mae]
    semantics: "campos de informações pessoais se aplicam apenas a pessoa física (tipo_pessoa = \"F\")"
    provenance: documented
    evidence: "nota de rodapé da seção 'Informações pessoais': \"(1) Campos de informações pessoais se aplicam apenas a pessoas físicas (tipo_pessoa = \"F\")\""
  - type: relational
    fields: [tipo_pessoa, crt]
    semantics: "crt é desconsiderado para pessoa física (tipo_pessoa = \"F\")"
    provenance: documented
    evidence: "nota de rodapé: \"(5) O campo CRT é desconsiderado para pessoas físicas (tipo_pessoa = \"F\")\""
  - type: relational
    fields: [endereco, endereco_cobranca e demais *_cobranca]
    semantics: "endereço de cobrança só deve ser informado se diferente do endereço principal"
    provenance: documented
    evidence: "nota de rodapé: \"(4) Campos de endereço de cobrança são opcionais e devem ser informados apenas se diferentes do endereço principal\""
  - type: relational
    fields: [id_vendedor, nome_vendedor]
    semantics: "nome_vendedor é desconsiderado quando id_vendedor é informado"
    provenance: documented
    evidence: "nota de rodapé: \"(8) O campo nome_vendedor é desconsiderado se id_vendedor for informado\""
```

## Exemplos — forma serializada do request (v3.4, obrigatório)

Proveniência: `documented`. Forma no fio: POST form-encoded com o JSON serializado no parâmetro `contato`; envelopamento real é `{"contatos":[{"contato":{...}}]}` — evidence: seção "Exemplo de chamada" (verbatim da fonte):

```bash
curl -X POST https://api.tiny.com.br/api2/contato.incluir.php \
  -d "token=SEU_TOKEN&formato=json&contato={\"contatos\":[{\"contato\":{\"sequencia\":\"1\",\"nome\":\"Contato Teste\",\"situacao\":\"A\"}}]}"
```

Payload completo documentado (exemplo PHP da mesma seção, `json_encode` de):

```json
{
  "contatos": [
    {
      "contato": {
        "sequencia": "1",
        "codigo": "1234",
        "nome": "Contato Teste 1",
        "fantasia": "Teste 1",
        "tipo_pessoa": "F",
        "cpf_cnpj": "12345678900",
        "endereco": "Rua Teste",
        "numero": "123",
        "bairro": "Centro",
        "cep": "95700-000",
        "cidade": "Bento Gonçalves",
        "uf": "RS",
        "email": "teste@teste.com.br",
        "fone": "(54) 3055-3808",
        "situacao": "A",
        "tipos_contato": [
          {"tipo": "Cliente"},
          {"tipo": "Fornecedor"}
        ]
      }
    }
  ]
}
```

Nota de envelopamento (documented): `tipos_contato` é array de objetos soltos (`{"tipo": ...}`), diferente do wrapper `{"contato": {...}}` do nível raiz — evidence: exemplo PHP da seção "Exemplo de chamada".

## Campos — metadados

Proveniência por tabela (v3.2): tipo/tamanho/ocorrência de todos os campos = `documented`, evidence = a tabela homônima da seção "Estrutura do objeto contato". Defaults de classificação por grupo; exceções citam âncora própria. Formatos (documented, notas de rodapé): `data_nascimento` em `dd/mm/aaaa` ("(2) Data de nascimento deve estar no formato dd/mm/aaaa"); decimais com `.` ("(6) Valores decimais devem usar \".\" como separador decimal").

### Parâmetros do request (envelope)

```yaml
- {name: token,   type: string, required: true, vocab: free, slot: data, match_role: none}
- {name: contato, type: object, required: true, vocab: free, slot: data, match_role: none, evidence: "'Estrutura de dados do contato conforme layout' (tabela 'Parâmetros') — forma serializada real: {\"contatos\":[{\"contato\":{...}}]}, ver Exemplos"}
- {name: formato, type: string, required: true, vocab: enum [json], slot: data, match_role: none, evidence: "'Formato do retorno. Use `json`' (tabela 'Parâmetros')"}
```

### Campos principais — default do grupo: slot: data, match_role: none

```yaml
- {name: sequencia,   type: int,    required: true, vocab: free, evidence: "'Número sequencial para identificar cada contato' (tabela 'Campos principais') + 'O campo sequencia é obrigatório para identificar cada contato no retorno' (seção 'Observações') — chave de correlação request↔response"}
- {name: codigo,      type: string, size: 30, required: false, vocab: free, match_role: unknown, evidence: "a página não documenta comportamento de busca por codigo neste endpoint"}
- {name: nome,        type: string, size: 50, required: true,  vocab: free, match_role: match-evidence, provenance: inferred, evidence: "heurística de naming (nome) sobre tabela 'Campos principais'"}
- {name: fantasia,    type: string, size: 60, required: false, vocab: free}
- {name: tipo_pessoa, type: string, size: 1,  required: false, vocab: enum [F, J, E], evidence: "'F (Física), J (Jurídica), E (Estrangeiro)' (tabela 'Campos principais')"}
- {name: cpf_cnpj,    type: string, size: 18, required: false, vocab: free, format: cpf_cnpj, match_role: blocking-key, provenance: inferred, evidence: "heurística de naming (cpf_cnpj) sobre tabela 'Campos principais'"}
- {name: situacao,    type: string, size: 1,  required: true,  vocab: enum [A, I, S], evidence: "'A (Ativo), I (Inativo), S (Sem movimento)' (tabela 'Campos principais')"}
```

### Informações pessoais — default do grupo: slot: data, match_role: none (grupo só se aplica a tipo_pessoa = "F", ver constraints)

```yaml
- {name: ie,              type: string, size: 18,  required: false, vocab: free}
- {name: rg,              type: string, size: 10,  required: false, vocab: free}
- {name: im,              type: string, size: 18,  required: false, vocab: free}
- {name: estadoCivil,     type: int,               required: false, vocab: LACUNA-L2, evidence: "'Código do estado civil (1)' (tabela 'Informações pessoais') — códigos não documentados"}
- {name: profissao,       type: string, size: 50,  required: false, vocab: free}
- {name: sexo,            type: string, size: 10,  required: false, vocab: enum [masculino, feminino], evidence: "'\"masculino\" ou \"feminino\" (1)' (tabela 'Informações pessoais')"}
- {name: data_nascimento, type: string, size: 10,  required: false, vocab: free, format: data-dd/mm/aaaa}
- {name: naturalidade,    type: string, size: 40,  required: false, vocab: free}
- {name: nome_pai,        type: string, size: 100, required: false, vocab: free}
- {name: cpf_pai,         type: string, size: 18,  required: false, vocab: free, format: cpf}
- {name: nome_mae,        type: string, size: 100, required: false, vocab: free}
- {name: cpf_mae,         type: string, size: 18,  required: false, vocab: free, format: cpf}
```

### Endereços (principal e cobrança) — default do grupo: slot: data, match_role: none

```yaml
- {name: endereco,             type: string, size: 50, required: false, vocab: free}
- {name: numero,               type: string, size: 10, required: false, vocab: free}
- {name: complemento,          type: string, size: 50, required: false, vocab: free}
- {name: bairro,               type: string, size: 30, required: false, vocab: free}
- {name: cep,                  type: string, size: 10, required: false, vocab: free, format: cep}
- {name: cidade,               type: string, size: 30, required: false, vocab: LACUNA-L1, evidence: "'Cidade conforme tabela de municípios (3)' (tabela 'Endereço principal') + 'Consulte a tabela de cidades (/api-v2/tabelas/lista-municipios)' (seção 'Observações')"}
- {name: uf,                   type: string, size: 30, required: false, vocab: free}
- {name: pais,                 type: string, size: 50, required: false, vocab: LACUNA-L1, evidence: "'País conforme tabela de países (3)' (tabela 'Endereço principal')"}
- {name: endereco_cobranca,    type: string, size: 50, required: false, vocab: free}
- {name: numero_cobranca,      type: string, size: 10, required: false, vocab: free}
- {name: complemento_cobranca, type: string, size: 50, required: false, vocab: free}
- {name: bairro_cobranca,      type: string, size: 30, required: false, vocab: free}
- {name: cep_cobranca,         type: string, size: 10, required: false, vocab: free, format: cep}
- {name: cidade_cobranca,      type: string, size: 30, required: false, vocab: free}
- {name: uf_cobranca,          type: string, size: 30, required: false, vocab: free}
```

### Informações de contato / comerciais — default do grupo: slot: data, match_role: none

```yaml
- {name: contatos,       type: string,  size: 100, required: false, vocab: free, evidence: "'Pessoas de contato' (tabela 'Informações de contato')"}
- {name: fone,           type: string,  size: 40,  required: false, vocab: free}
- {name: fax,            type: string,  size: 40,  required: false, vocab: free}
- {name: celular,        type: string,  size: 40,  required: false, vocab: free}
- {name: email,          type: string,  size: 50,  required: false, vocab: free, format: email, match_role: blocking-key, provenance: inferred, evidence: "heurística de naming (email) sobre tabela 'Informações de contato'"}
- {name: email_nfe,      type: string,  size: 50,  required: false, vocab: free, format: email}
- {name: site,           type: string,  size: 40,  required: false, vocab: free}
- {name: crt,            type: int,     size: 1,   required: false, vocab: enum [0, 1, 3], evidence: "'Código de regime tributário: 0 (Não informado), 1 (Simples Nacional), 3 (Normal) (5)' (tabela 'Informações comerciais')"}
- {name: limite_credito, type: decimal,            required: false, vocab: free, format: "decimal com '.'", evidence: "nota '(6)'"}
- {name: contribuinte,   type: string,  size: 1,   required: false, vocab: enum ["0", "1", "2", "9"], evidence: "'0 (Não informado), 1 (Contribuinte ICMS), 2 (Isento), 9 (Não contribuinte)' (tabela 'Informações comerciais')"}
- {name: id_vendedor,    type: int,               required: false, vocab: free, slot: informable, match_role: blocking-key, provenance: documented, evidence: "'ID do vendedor (7)' (tabela 'Informações comerciais') + \"(7) O ID do vendedor informado deve existir no sistema, caso contrário retornará erro\""}
- {name: nome_vendedor,  type: string,  size: 50,  required: false, vocab: free, match_role: match-evidence, provenance: inferred, evidence: "heurística de naming (nome); ver constraint relational id_vendedor/nome_vendedor"}
- {name: obs,            type: string,  size: 200, required: false, vocab: free}
```

### Listas de tipos e pessoas — default do grupo: slot: data, match_role: none

```yaml
- {name: tipos_contato,                 type: array,  required: false, evidence: "tabela 'Listas de tipos e pessoas'; forma serializada: [{\"tipo\": \"Cliente\"}] (exemplo de chamada)"}
- {name: tipos_contato[].tipo,          type: string, required: condicional, vocab: free, evidence: "'Descrição do tipo (ex: \"Cliente\", \"Fornecedor\")' (tabela 'Listas de tipos e pessoas') — condição do 'condicional' não documentada → lacuna L4"}
- {name: pessoas_contato,               type: array,  required: false}
- {name: pessoas_contato[].nome,        type: string, size: 50, required: condicional, vocab: free, evidence: "condição do 'condicional' não documentada → lacuna L4"}
- {name: pessoas_contato[].telefone,    type: string, size: 30, required: condicional, vocab: free}
- {name: pessoas_contato[].ramal,       type: string, size: 20, required: condicional, vocab: free}
- {name: pessoas_contato[].email,       type: string, size: 50, required: condicional, vocab: free, format: email}
- {name: pessoas_contato[].departamento, type: string, size: 50, required: condicional, vocab: free}
```

### Campos de response (produces) — proveniência por tabela: documented, tabela "Retorno"

```yaml
- {name: retorno.status_processamento,       type: int, required: true, vocab: LACUNA-L3, evidence: "'Código de status do processamento' (tabela 'Retorno') — valores 1 e 3 aparecem nos exemplos sem tabela de significados"}
- {name: retorno.status,                     type: string, required: true, vocab: enum [OK, Erro]}
- {name: retorno.codigo_erro,                type: int, required: condicional, vocab: LACUNA-L3, evidence: "'Código do erro conforme tabela da API (9)' (tabela 'Retorno') + 'Consulte a tabela de códigos de erro (/api-v2/tabelas/codigos-erros)' (seção 'Observações') — valores 2 e 6 vistos em exemplos"}
- {name: registros[].registro.sequencia,     type: int, required: condicional, evidence: "correlação com o campo sequencia do request ('O campo sequencia é obrigatório para identificar cada contato no retorno', seção 'Observações')"}
- {name: registros[].registro.status,        type: string, required: condicional, vocab: enum [OK, Erro]}
- {name: registros[].registro.id,            type: int, required: condicional, slot: requestable, evidence: "'ID do contato criado na Olist (11)' (tabela 'Retorno') + \"(11) Retornado quando o registro foi incluído com sucesso\""}
```

## Arestas

Escopo modelado = 2 endpoints (incluir-pedido, incluir-contato). Nós fora de escopo entram como stub (`external: true`) com link de navegação do HTML congelado como evidência de **existência** apenas (v3.2). Toda aresta com confidence < 1 gera entrada em lacunas (L6) até validação dinâmica.

```yaml
edges:
  - {from: tiny.v2.contatos.incluir-contato, to: tiny.v2.vendedores.pesquisar-vendedores, type: consumes, field: id_vendedor, confidence: 0.5,
     evidence: [{kind: doc-note, ref: "\"(7) O ID do vendedor informado deve existir no sistema, caso contrário retornará erro\" (nota de rodapé da tabela 'Informações comerciais')"},
                {kind: naming-heuristic, ref: "existência do nó: link '/api-v2/vendedores/pesquisar-vendedores' no HTML congelado"}], validated: false}
  - {from: tiny.v2.contatos.incluir-contato, to: tiny.v2.contatos.obter-contato, type: consumes, field: contato.id, confidence: 0.7,
     evidence: [{kind: naming-heuristic, ref: "response produz 'ID do contato criado na Olist' (tabela 'Retorno'); existência do nó: link '/api-v2/contatos/obter-contato' no HTML congelado"}], validated: false}
    # direção: incluir-contato é o produtor de contato.id; obter-contato é o consumidor presumido (comportamento do stub NÃO modelado)
  # aresta reversa (incluir-pedido --writes--> este nó) está modelada no modelo tiny.v2.pedidos.incluir-pedido

external_stubs:
  - {id: tiny.v2.vendedores.pesquisar-vendedores, external: true}
  - {id: tiny.v2.contatos.obter-contato, external: true}
  - {id: tiny.v2.contatos.alterar-contato, external: true, evidence: "link '/api-v2/contatos/alterar-contato' no HTML congelado"}
  - {id: tiny.v2.tabelas.lista-municipios, external: true, evidence: "link '/api-v2/tabelas/lista-municipios' na própria página (seção 'Observações') e no HTML"}
  - {id: tiny.v2.tabelas.lista-paises, external: true, evidence: "link '/api-v2/tabelas/lista-paises' no HTML congelado"}
  - {id: tiny.v2.tabelas.codigos-erros, external: true, evidence: "link '/api-v2/tabelas/codigos-erros' na própria página (seção 'Observações') e no HTML"}
```

## Lacunas

| # | classe | descrição | âncora / busca feita |
|---|---|---|---|
| L1 | tabela-indocumentada | vocab de `cidade` / `pais` — tabelas oficiais referenciadas, valores não documentados | "'Cidade conforme tabela de municípios (3)'" + nota "(3) Os valores de cidade e país devem estar de acordo com as tabelas oficiais de municípios e países"; buscado nas 4 fontes congeladas — ausente; stubs `lista-municipios`, `lista-paises` candidatos a validação dinâmica |
| L2 | tabela-indocumentada | vocab de `estadoCivil` ("Código do estado civil") | tabela 'Informações pessoais'; buscado nas 4 fontes — ausente |
| L3 | tabela-indocumentada | tabelas de `status_processamento` e `codigo_erro` — valores 1/3 e 2/6 vistos em exemplos, sem tabela de significados | tabela 'Retorno' + 'Consulte a tabela de códigos de erro (/api-v2/tabelas/codigos-erros)' (seção 'Observações'); stub `codigos-erros` |
| L4 | semantica-indocumentada | condição da ocorrência "condicional" de `tipos_contato[].tipo` e `pessoas_contato[].*` — quando são exigidos não é documentado | tabela 'Listas de tipos e pessoas' |
| L5 | validacao-dinamica | idempotência: reenvio do mesmo payload cria duplicata ou é rejeitado? Não documentado (não há exemplo de erro de duplicidade nem chave de dedupe) | leitura integral da página |
| L6 | validacao-dinamica | 2 arestas com confidence < 1 (0.5–0.7) aguardando validação dinâmica | seção "Arestas" deste modelo |
| L7 | inventario | aceita XML? Parâmetro `contato` é "object" e todos os exemplos são JSON; suporte a XML (como no irmão incluir-pedido) não é documentado nesta página | tabela 'Parâmetros' + seção 'Exemplo de chamada' |
| L8 | inventario | rate limits não documentados | ausente na página; link '/api-v2/limites' existe no HTML congelado (existência apenas) |
| L9 | inventario | webhooks/deprecações não documentados nesta página | leitura integral da página |
| L10 | inventario | cobertura do `llms.txt` não verificada — o cabeçalho da página aponta o índice, mas ele está fora das fontes congeladas desta bancada | "> Fetch the complete documentation index at: https://api-docs.erp.olist.com/llms.txt" (topo da página) |

## QA (v3.2/v3.3)

- **Checklist de escrita:** `risk` ✓, `semantics` ✓, `errors` ✓, `constraints` ✓, exemplo serializado de request ✓ (documented — form-encoded com JSON `{"contatos":[{"contato":{...}}]}`).
- **Estabilidade (executor solo, distância de contexto):** afirmações de prosa extraídas com âncora; verificação re-lendo apenas as âncoras na fonte congelada (notas de rodapé (1)–(8), linhas 117–132; seção 'Observações', linhas 271–277) — 0 oscilações; todas as afirmações de prosa entram como `documented` com âncora literal.
- **Auditoria adversarial: pendente externa** (quem dispara é o orquestrador, nunca o executor).
- **Amostragem:** escopo total da bancada = 2 endpoints; ambos extraídos diretamente da fonte (100%, não amostral).
