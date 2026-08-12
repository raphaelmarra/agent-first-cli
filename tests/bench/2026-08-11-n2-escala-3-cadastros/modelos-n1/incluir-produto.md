# Modelo — incluir-produto

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2, skill v3.3).
> Fonte congelada: `tests/bench/2026-08-11-n2-escala-3-cadastros/fontes/incluir-produto.md` (render oficial `.md` da doc Tiny v2).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.produtos.incluir
method: POST
path: https://api.tiny.com.br/api2/produto.incluir.php
domain: produtos
source: { kind: scrape, ref: fontes/incluir-produto.md }
summary: "Serviço destinado a fazer inclusão de Produtos — batch (lista `produtos[]` com `sequencia` por item), retorno por registro (status/id/erros individuais); cria também variações (ids retornados)."
produces: [produto.id, produto.variacao.id]
consumes: [produto.id (kit), contato.id (id_fornecedor), tag.id]
```

## Parâmetros (request)

Proveniência por tabela: documented — tabela Parâmetros.

| campo | type | required | vocab | slot | match_role | notas |
|---|---|---|---|---|---|---|
| token | string | sim | — | auth | — | "Chave gerada para identificar sua empresa" |
| produto | object | sim | — | data | — | "Dados do produto conforme layout especificado" — no exemplo de chamada é string **XML serializada** form-encoded (`$produto = '<produtos>...</produtos>'`); JSON no payload → L-INPR-8 |
| formato | string | sim | enum: [json] | data | — | "Formato do retorno (json)" |

## Estrutura do parâmetro "produto" (campos de escrita)

Proveniência por tabela: documented — tabela "Estrutura do parâmetro produto" + 7 notas de rodapé (citadas individualmente onde se aplicam). Todos slot `data` (payload de escrita); `match_role` = none, salvo candidatos de dedupe marcados `unknown` (sem evidência para classificar → L-INPR-1).

| campo | type (tam.) | required | vocab | match_role | notas |
|---|---|---|---|---|---|
| produtos[] | list | **sim** | — | — | "Conjunto de Produtos" — batch |
| .sequencia | inteiro | **sim** | free | none | "Número sequencial para identificar cada produto" — escopo/unicidade → L-INPR-9 |
| .nome | string (120) | **sim** | free | unknown | |
| .codigo | string (30) | não | free | unknown | candidato a chave de duplicidade → L-INPR-1 |
| .unidade | string (3) | **sim** | free (tabela de unidades?) → L-INPR-10 | none | |
| .preco | decimal | **sim** | free | none | separador "." — nota: 'Campos com valores decimais utilizam "." (ponto) como separador (ex: "5.25")' |
| .preco_promocional | decimal | não | free | none | **só com extensão instalada** — nota: 'Campo `preco_promocional` considerado apenas com extensão "Preço promocional" instalada' → constraint + L-INPR-11 |
| .ncm | string (10) | não | free (formato NCM) | none | |
| .origem | string (1) | **sim** | **tabela indocumentada** ("Código conforme Tabela Origem") → L-INPR-3 | none | |
| .gtin | string (14) | não | free (gtin/ean) | unknown | candidato a chave de duplicidade → L-INPR-1 |
| .gtin_embalagem | string (14) | não | free (gtin/ean) | none | |
| .localizacao | string (50) | **condicional** | free | none | condição não especificada → L-INPR-2 |
| .peso_liquido / .peso_bruto | decimal | não | free (Kg) | none | |
| .estoque_minimo / .estoque_maximo | decimal | não | free | none | |
| .estoque_atual | decimal | não | free | none | escreve saldo de estoque? → aresta writes (0.5) + L-INPR-5 |
| .id_fornecedor | int | não | free | none | "Identificação do fornecedor na Olist" → default_source contatos; pré-existência → L-INPR-12 |
| .codigo_fornecedor | string (15) | não | free | none | "Código do fornecedor na Olist" |
| .codigo_pelo_fornecedor | string (20) | não | free | none | |
| .unidade_por_caixa | string (3) | não | free | none | "Ítens por embalagem" |
| .preco_custo | decimal | não | free | none | |
| .situacao | string (1) | **sim** | enum: [A, I] — 'Situação: "A" (Ativo) ou "I" (Inativo)' | none | sem "E" (consistente com obter; diverge da pesquisa [A,I,E] — ver L-OBPR-1 do modelo obter-produto) |
| .tipo | string (1) | **sim** | enum: [P, S] — '"P" (Produto) ou "S" (Serviço)' | none | |
| .classe_ipi | string (5) | não | **tabela indocumentada** ("conforme tabela") → L-INPR-3 | none | |
| .valor_ipi_fixo | decimal | não | free | none | |
| .cod_lista_servicos | string (5) | não | **tabela indocumentada** ("Código conforme Tabela Lista de Serviços") → L-INPR-3 | none | |
| .descricao_complementar | text | não | free | none | |
| .obs | text | não | free | none | |
| .garantia | text (20) | não | free | none | |
| .cest | text (9) | não | free (formato CEST) | none | |
| .codigo_anvisa | text (13) | **condicional** ("obrigatório para medicamentos") | free | none | como a API reconhece "medicamento" → L-INPR-13 |
| .valor_max | decimal | não | free | none | |
| .motivo_isencao | text (255) | não | free | none | |
| .dias_preparacao | int (9) | não | free | none | |
| .marca | string | não | free | none | |
| .tipo_embalagem | int | não | enum: [1, 2, 3] — "1 (Envelope), 2 (Caixa), 3 (Rolo)" | none | |
| .altura/largura/comprimento/diametro_embalagem | decimal | não | free (cm) | none | |
| .categoria | string | não | free (árvore, separador ">>") — nota: 'Campo `categoria` espera árvore de categorias usando separador ">>" (ex: "Categoria pai >> Categoria filha")' | none | criação automática da árvore? → L-INPR-14 |
| .anexos[].anexo | string | não | free (URL) | none | "URL de acesso ao anexo/imagem" |
| .imagens_externas[].imagem_externa.url | string | **sim** (dentro da lista) | free (URL) | none | |
| .classe_produto | string (1) | não | enum: [S, K, V, F, M], **default S** — nota: 'S (Simples), K (Kit), V (Com variações), F (Fabricado), M (Matéria-prima). Padrão: S' | none | primeiro `default` documentado do endpoint |
| .kit[].item.id_produto | int | **sim** (dentro do kit) | free | none | "ID do produto na Olist" → consumes produto.id (auto) |
| .kit[].item.quantidade | decimal | **sim** (dentro do kit) | free | none | |
| .variacoes[].variacao.{codigo, preco, preco_promocional, estoque_atual} | string/decimal | não | free | none | |
| .variacoes[].variacao.grade[] | array | não | chave-valor livre — nota: 'Array `grade` onde chave é tipo variação (ex: Tamanho, Cor) e valor é valor da variação (ex: GG, Branco)' | none | |
| .tags[] | array | não | IDs pré-cadastradas ("Tags do produto (IDs pré-cadastradas)") → stub tags | none | ID inexistente? → L-INPR-15 |
| .seo.{seo_title(120), seo_keywords(255), link_video(100), seo_description(255), slug} | string/text | não | free | none | |

## Campos (response)

Proveniência por tabela: documented — tabela Retorno + 3 exemplos JSON. Todos slot `requestable`.

- Raiz: `status_processamento` (int, **vocab tabela indocumentada** "Status de Processamento" → L-INPR-3; exemplos mostram 3=sucesso, 1=erro auth, 2=erro registro), `status` (enum [OK, Erro]), `codigo_erro` (int, **vocab tabela indocumentada** "Códigos de erro" → L-INPR-3), `erros[].erro` (condicional).
- `registros[].registro` (condicional): `sequencia` (int), `status` (enum [OK, Erro]), `codigo_erro`, `erros[].erro`, **`id`** (int, "ID do Produto na Olist" — o valor produzido pelo endpoint), `variacoes[].variacao.id` (int, "ID da variação").
- **Divergência intra-fonte** (classe `divergencia-intra-fonte`): tabela tipa `sequencia`/`codigo_erro`/`id` como int, mas os exemplos JSON os trazem como string (`"sequencia": "1"`, `"codigo_erro": "30"`, `"id": "49644544"`) → L-INPR-16.

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Cadastrar produtos novos (unitário ou em lote via produtos[]), incluindo estruturas de kit (classe_produto=K), variações (classe_produto=V), imagens externas e SEO."
  when_not_to_use: "Atualizar produto existente — reenvio vira erro 30 'Registro em duplicidade' (não é upsert); endpoint de alteração não consta no material de referência → L-INPR-4. Saldo de estoque de produto já cadastrado (stub produtos.atualizar-estoque existe na nav — ver GRAFO.md — comportamento não evidenciado)."
  side_effects:
    - "Criação de variações com ids próprios (retorno `variacoes[].variacao.id`)" — documented (tabela Retorno + exemplo Sucesso)
    - "Possível escrita de saldo de estoque via campo `estoque_atual`" — inferred (campo documentado, efeito não) → L-INPR-5
    - "Nenhum side effect de prosa documentado (notas só tratam de formato/condicionalidade de campos)" — passada 4 executada, sem achado de escrita fantasma
risk: write
idempotent: false      # inferred — evidência: reenvio do mesmo produto gera erro per-registro codigo_erro 30 "Registro em duplicidade" (Exemplos de retorno > Erro - Duplicidade), não retorna o id original; natural key desconhecida → L-INPR-1
auth: "token estático form-encoded" — documented (tabela Parâmetros + exemplo de chamada)
errors:
  - status: "codigo_erro = 2 (status_processamento 1)"
    condition: "token inválido"
    action: "corrigir credencial"
    evidence: '"token invalido" (Exemplos de retorno > Erro - Autenticação)'
  - status: "codigo_erro = 30 (status_processamento 2, nível do registro)"
    condition: "registro em duplicidade — produto já cadastrado"
    action: "não reenviar; dedupe prévio via produtos.pesquisa.php e/ou obter o id existente (qual campo dispara a duplicidade → L-INPR-1)"
    evidence: '"Registro em duplicidade" (Exemplos de retorno > Erro - Duplicidade)'
  - status: "demais códigos"
    condition: "tabela 'Códigos de erro' indocumentada nesta fonte"
    action: "lacuna L-INPR-3"
    evidence: '"Conforme tabela \"Códigos de erro\"" (tabela Retorno)'
constraints:
  - type: Requires
    fields: [produtos[].produto.{sequencia, nome, unidade, preco, origem, situacao, tipo}]
    evidence: 'ocorrência "obrigatório" (tabela Estrutura do parâmetro "produto")'
  - type: relational
    fields: [kit[], classe_produto]
    evidence: 'nota: "Campo `kit` considerado apenas se classe_produto = \'K\'"'
  - type: relational
    fields: [variacoes[], classe_produto]
    evidence: 'nota: "Campo `variacoes` considerado apenas se classe_produto = \'V\'"'
  - type: relational
    fields: [preco_promocional]
    evidence: 'nota: "Campo `preco_promocional` considerado apenas com extensão \"Preço promocional\" instalada"'
  - type: Requires (condicional)
    fields: [codigo_anvisa]
    evidence: 'ocorrência "obrigatório para medicamentos" (tabela Estrutura)'
  - type: condicional-sem-condição
    fields: [localizacao]
    evidence: 'ocorrência "condicional" sem critério declarado (tabela Estrutura) → L-INPR-2'
default_source:
  - field: produtos[].produto.kit[].item.id_produto
    from: tiny.v2.produtos.pesquisar / tiny.v2.produtos.obter
    field_source: produto.id
    evidence: '"ID do produto na Olist" (tabela Estrutura) + arestas produces produto.id dos modelos de referência'
    provenance: inferred
  - field: produtos[].produto.id_fornecedor
    from: tiny.v2.contatos.pesquisar
    field_source: contato.id (fornecedor)
    evidence: '"Identificação do fornecedor na Olist" (tabela Estrutura); espelho da aresta produtos.obter→contatos.obter (fornecedor é contato) em GRAFO.md'
    provenance: inferred
  - field: produtos[].produto.tags[]
    from: tiny.v2.tags.pesquisar (stub, external: true)
    field_source: tag.id
    evidence: '"Tags do produto (IDs pré-cadastradas)" (tabela Estrutura)'
    provenance: inferred
examples:
  - ref: "Exemplo de chamada (PHP, `$data = \"token=$token&produto=$produto&formato=JSON\"`) — real da fonte; token é placeholder da própria doc"
  - ref: "Retorno Sucesso (2 registros: 1 simples id=49644544; 1 com 2 variações ids=31232333/43234442)" — real da fonte
  - ref: "Retorno Erro - Autenticação (status_processamento 1, codigo_erro 2)" — real da fonte
  - ref: "Retorno Erro - Duplicidade (status_processamento 2, registro codigo_erro 30)" — real da fonte
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.produtos.incluir | tiny.v2.produtos.obter | produces | produto.id | 0.85 | schema-match | `retorno.registros[].registro.id` int "ID do Produto na Olist" → parâmetro `id` int de produto.obter.php (modelo obter-produto) |
| tiny.v2.produtos.incluir | tiny.v2.produtos.obter-estoque | produces | produto.id | 0.85 | schema-match | mesmo `id` int → parâmetro `id` de produto.obter.estoque.php (GRAFO.md) |
| tiny.v2.produtos.incluir | tiny.v2.produtos.obter | produces | produto.variacao.id | 0.85 | schema-match | `retorno...variacoes[].variacao.id` int — obter retorna o mesmo campo (modelo obter-produto); consumidor de escrita não consta nos 16 |
| tiny.v2.produtos.obter | tiny.v2.produtos.incluir | produces (auto) | produto.id | 0.7 | naming-heuristic | `kit[].item.id_produto` int "ID do produto na Olist" — item de kit referencia produto (mesmo padrão da auto-aresta de obter-produto) |
| tiny.v2.contatos.pesquisar | tiny.v2.produtos.incluir | produces | contato.id | 0.7 | naming-heuristic | `id_fornecedor` int "Identificação do fornecedor na Olist" (espelho de produtos.obter→contatos.obter, GRAFO.md) |
| tiny.v2.tags.pesquisar (stub, external: true) | tiny.v2.produtos.incluir | produces | tag.id | 0.7 | naming-heuristic | `tags[]` "Tags do produto (IDs pré-cadastradas)"; existência do nó: stub em GRAFO.md (`"/api-v2/tags/pesquisar-tags"` na nav) |
| tiny.v2.produtos.pesquisar | tiny.v2.produtos.incluir | sequence | dedupe | 0.5 | doc-note | erro per-registro 30 "Registro em duplicidade" (Exemplos de retorno > Erro - Duplicidade) implica verificação prévia |
| tiny.v2.produtos.incluir | tiny.v2.produtos.obter-estoque | writes | estoque.saldo | 0.5 | doc-field | campo de escrita `estoque_atual` "Quantidade no estoque" (tabela Estrutura) — efeito não afirmado pela fonte → L-INPR-5 |

Sem aresta para tabelas fiscais (Origem, Lista de Serviços, classe IPI): nem evidência de existência de endpoint consta no material permitido → lacuna `tabela-indocumentada` (L-INPR-3), não stub.

## Lacunas

- **L-INPR-1** (crítica) — Natural key da duplicidade: qual(is) campo(s) disparam o erro 30 "Registro em duplicidade" (codigo? gtin? nome? combinação?). Sem ela, retry seguro e dedupe prévio são às cegas. (`match_role` de codigo/gtin/nome fica `unknown`.)
- **L-INPR-2** (crítica) — `localizacao` tem ocorrência "condicional" sem a condição declarada em lugar nenhum da fonte.
- **L-INPR-3** (crítica) — Tabelas indocumentadas (classe `tabela-indocumentada`): **Origem** (campo obrigatório!), Lista de Serviços, classe IPI, Status de Processamento, Códigos de erro. Única fonte congelada desta bancada checada — vocabs ausentes; modelo obter-produto registra a mesma lacuna (L-GLOBAL-2).
- **L-INPR-4** — Atualização de produto existente: endpoint de alteração não consta no material de referência (GRAFO.md lista `produtos.atualizar-estoque`, não `produtos.alterar`); caminho de correção pós-cadastro desconhecido.
- **L-INPR-5** — `estoque_atual` na inclusão: cria saldo/movimento de estoque, é ignorado, ou exige algo (depósito)? Candidato a `writes` (aresta 0.5).
- **L-INPR-6** — Atomicidade do batch: com N produtos e erro em 1, os demais persistem? Exemplos mostram status por registro, mas a fonte não afirma (comportamento transacional ausente).
- **L-INPR-7** — Limite de produtos por chamada (tamanho máximo do lote) não documentado.
- **L-INPR-8** — Formato do payload `produto`: o exemplo serializa XML (`'<produtos>...</produtos>'`); se JSON é aceito no parâmetro, a fonte não diz.
- **L-INPR-9** — `sequencia`: escopo e unicidade (apenas correlaciona request↔response dentro da chamada?).
- **L-INPR-10** — `unidade` (obrigatório, 3 chars): vocab livre ou tabela de unidades?
- **L-INPR-11** — Extensão "Preço promocional": como detectar instalação; erro ou ignorância silenciosa do campo sem ela?
- **L-INPR-12** — `id_fornecedor`/`codigo_fornecedor`: fornecedor precisa pré-existir? Criação implícita? (prosa não diz — contraste com a escrita fantasma de cliente em pedido.incluir, que aqui **não** aparece.)
- **L-INPR-13** — `codigo_anvisa` "obrigatório para medicamentos": como a API identifica que o produto é medicamento (NCM? flag?)?
- **L-INPR-14** — `categoria` (árvore ">>"): cria nós inexistentes automaticamente ou rejeita?
- **L-INPR-15** — `tags[]` com ID inexistente: erro ou ignorância silenciosa? (endpoint de tags é stub externo.)
- **L-INPR-16** — `divergencia-intra-fonte`: tabela Retorno tipa `sequencia`/`codigo_erro`/`id` como int; exemplos JSON os serializam como string ("1", "30", "49644544"). Variantes ancoradas, sem escolha.

## QA (v3.2)

- Endpoint de **escrita** — `risk`/`semantics`/`errors`/`constraints` preenchidos ou lacunados: lint OK.
- Estabilidade de prosa (executor solo, com distância de contexto): as 7 notas de rodapé foram extraídas na 1ª passagem; o modelo foi escrito sem reconsultá-las; depois re-li **somente as âncoras na fonte congelada** (trecho literais linha a linha) e conferi cada afirmação — 7/7 estáveis na re-extração; 3ª verificação feita ao revisar o diff final contra as mesmas âncoras — estável → `inferred` onde marcado.
- Passada 4 (prosa) executada: notas tratam exclusivamente de formato e condicionalidade de campos; nenhuma escrita fantasma encontrada (registrado em `side_effects`).
- Divergência intra-fonte tipos int×string no retorno registrada como `divergencia-intra-fonte` (L-INPR-16), sem escolher variante.
- Amostragem: N/A — endpoint único (100% do escopo re-lido contra a fonte).
- Auditoria adversarial: **pendente externa**.
