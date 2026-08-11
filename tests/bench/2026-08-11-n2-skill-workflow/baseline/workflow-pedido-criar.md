# Workflow — "criar pedido" (Tiny v2, braço BASELINE)

> Desenho do fluxo de um agente de IA que recebe um pedido em linguagem natural
> (ex.: "cria um pedido pra Fabiana com 10 unidades do SKU X") e opera os 16 endpoints
> modelados em `tests/tiny/modelos/`.
> Regra deste artefato: todo passo cita `arquivo:seção`. O que os modelos não dizem
> vira **lacuna explícita** (referenciando LACUNAS.md ou declarada aqui), nunca suposição.
> Decisões tomadas sem evidência nos modelos estão marcadas como **[SEM EVIDÊNCIA]** e
> consolidadas na seção 9.

## 0. Contrato da tarefa

**Entrada:** frase em linguagem natural contendo, no mínimo, cliente e itens
(quantidade + identificador do produto). Pode conter: condição de pagamento,
vendedor, lista de preço, data, observações, marcadores.

**Saída:** objeto estruturado (formato proposto na seção 8) com o pedido criado
(`pedido.id`, `pedido.numero` — produzidos por incluir-pedido, `incluir-pedido.md:Campos (response)`),
trilha de resolução de cada dado e pendências.

**Fato estruturante:** incluir-pedido é o único endpoint que cria o pedido e exige
apenas `cliente.nome` + `itens[]` com `descricao/unidade/quantidade/valor_unitario`
(`incluir-pedido.md:Campos (request)` — required "sim"; constraint Requires de itens
em `incluir-pedido.md:Metadados`). Todo o resto é resolvível ou omitível — mas
resolver `cliente.codigo` e `item.id_produto`/`item.codigo` ativa o comportamento
documentado de "campos de código buscam registros existentes e carregam dados
adicionais do banco" (`incluir-pedido.md:Metadados — side_effects`), o que reduz o
payload e o risco de erro de digitação.

## 1. Fase 0 — Parsing e plano de slots

O agente extrai da frase os slots que o modelo de incluir-pedido declara:

- `cliente.nome` (slot `data`, match_role `match-evidence`) — "Fabiana"
- `item.codigo` ou descrição do produto (slot `informable`, blocking-key) — "SKU X"
- `item.quantidade` (slot `data`) — 10
- opcionais detectados: `forma_pagamento`, `id_vendedor`, `id_lista_preco`,
  `numero_pedido_ecommerce`, `parcelas[]`, `marcadores[]`

(todos os slots/match_roles em `incluir-pedido.md:Campos (request)`).

Slots obrigatórios ausentes na frase (`item.valor_unitario`, `item.unidade`,
`item.descricao`) entram na fila de resolução das fases 2–4 — nunca se inventa
valor: `item.valor_unitario` tem `default_source` não documentado (L-INC-4,
`incluir-pedido.md:Lacunas`), mas pesquisar-produtos registra candidato inferido
(`pesquisar-produtos.md:Metadados — default_source`, provenance `inferred`).

## 2. Fase 1 — Resolver o cliente (entity resolution)

Sequência fundamentada nas arestas `contatos.pesquisar → pedidos.incluir`
(confidence 0.7, `GRAFO.md:Arestas — naming-heuristic`) e
`contatos.pesquisar → contatos.obter` (0.85, schema-match).

1. `POST contatos.pesquisa.php` com `pesquisa = "Fabiana"` — busca parcial é
   documentada ("Nome ou código **(ou parte)**", `pesquisar-contatos.md:Parâmetros`).
   - **0 resultados = erro 20**, não lista vazia (`pesquisar-contatos.md:Metadados — errors`;
     steering crítico confirmado em `LACUNAS.md:L-CON-5`). Tratar como "não achei",
     não como falha de infra. Fallbacks, em ordem: afrouxar o termo (sobrenome,
     parte do nome); se a frase trouxer CPF/CNPJ, tentar `cpf_cnpj` — mas usá-lo
     **sozinho** (sem `pesquisa`, que é obrigatório) é lacuna L-PSC-1, então manter
     `pesquisa` preenchida com o melhor termo disponível **[SEM EVIDÊNCIA: ordem dos
     fallbacks é escolha de design]**.
   - **N candidatos (N > 1):** o agente não escolhe sozinho. Escopo/case/acentos da
     busca parcial não são documentados (L-PSC-3), então match automático só se
     aceita com evidência forte: `cpf_cnpj` exato OU código exato. Empate ou só nome
     parcial → **HITL** (pergunta com a lista de candidatos: nome, código, cidade/uf
     — campos presentes no retorno, `pesquisar-contatos.md:Campos (response)`).
   - **1 candidato:** seguir sem HITL.
2. `POST contato.obter.php` com o `id` resolvido (`obter-contato.md:Metadados —
   when_to_use`: "pré-preencher payload de pedido, validar lista de preço/vendedor
   do cliente"). Colhe `codigo` (blocking-key para o pedido), `id_lista_preco` e
   `id_vendedor` do cadastro (`obter-contato.md:Campos (response)`).
3. **Cliente inexistente** (erro 20 persistindo após fallbacks): HITL obrigatório —
   "Fabiana não está cadastrada; cadastrar?". Se sim, `POST contato.incluir.php`
   (`incluir-contato.md:Metadados — when_to_use`: "Cadastrar cliente que a pesquisa
   não encontrou, antes de criar o pedido"). Obrigatórios: `sequencia`, `nome`,
   `situacao` (constraint Requires, `incluir-contato.md:Metadados`). `situacao`
   de escrita aceita [A, I, S] — usar "A" **[SEM EVIDÊNCIA: o vocab não indica
   default; "A"=Ativo é leitura do enum, não da doc]**. Dados mínimos além do nome
   (endereço, CPF) → perguntar ao humano ou deixar o cadastro mínimo com aviso.
   Atenção ao side effect documentado: **status global "OK" com erro por registro** —
   checar `registros[].registro.status` sempre (`incluir-contato.md:Metadados —
   side_effects`).

## 3. Fase 2 — Resolver os itens (produto, preço, unidade, estoque)

Para cada item da frase:

1. `POST produtos.pesquisa.php` com `pesquisa = "SKU X"` — busca parcial casa
   nome ou código (`pesquisar-produtos.md:Parâmetros`), mas **sem filtro de código
   exato** (L-PSPR-3): risco de falso match. Se a frase deu um código, o match
   automático exige `produto.codigo` igual à string pedida; caso contrário HITL
   com a lista de candidatos. Se o cliente tem `id_lista_preco` (fase 1), passar
   `idListaPreco` já nesta chamada: os preços vêm "calculados conforme lista
   informada" (`pesquisar-produtos.md:Parâmetros — notas`).
2. `POST produto.obter.php` com o `id` — validar antes de compor o item
   (`obter-produto.md:Metadados — when_to_use`): colhe `unidade`, `preco`,
   `situacao` (enum [A, I] — descartar ou alertar se "I") e, crítico,
   `tipoVariacao`: se "P" (pai), o item deve usar o `id` de uma **variação**
   (`obter-produto.md:Metadados — when_to_use`: "tipoVariacao=P exige id da
   variação, não do pai") → HITL para escolher a variação, salvo se a frase a
   especificar.
3. Defaults do item, por campo:
   - `item.id_produto` / `item.codigo`: do passo 1/2 (blocking-keys,
     `incluir-pedido.md:Itens`).
   - `item.unidade`: de obter-produto (`obter-produto.md:Arestas` — produces
     `unidade` para incluir, 0.7).
   - `item.valor_unitario`: `preco_promocional` se presente, senão `preco` —
     candidato de default registrado em `pesquisar-produtos.md:Metadados —
     default_source` com provenance **inferred**; a doc não afirma que incluir
     aplica a lista (L-INC-4). Marcar no output como "preço inferido".
   - `item.descricao`: `nome` do produto **[SEM EVIDÊNCIA: nenhum modelo liga
     `produto.nome` a `item.descricao`; é composição natural do agente]**.
4. `POST produto.obter.estoque.php` com o `id` — pré-checagem recomendada pelo
   próprio modelo (`obter-estoque.md:Metadados — when_to_use`: erro "sem estoque
   disponível" de incluir). Se `saldo < quantidade`: **HITL** (confirmar mesmo
   assim / reduzir / cancelar item). Ressalvas: saldo em tempo real ou cacheado
   é lacuna (L-OBE-2) e comportamento sem "Considerar estoque para API" é lacuna
   (L-OBE-3) — o resultado é indicativo, não garantia.

## 4. Fase 3 — Resolver vocabs e referenciais opcionais

Só roda o que a frase mencionar (ou o que o cadastro do cliente exigir):

- **forma_pagamento** (se dita na frase, ex.: "no PIX"): `POST
  tabelas.formas.pagamento.php` e casar a descrição ("PIX" está na lista
  exemplificativa, `tabelas-formas-pagamento.md:Campos (response)`). **Limite
  duro:** o schema do retorno é indocumentado (L-TFP-1) e a relação código↔valor
  dos exemplos ("dinheiro", "credito") não é confirmada (L-TFP-3). Se não houver
  match inequívoco → HITL, nunca chutar o código.
- **situacao** (quase sempre omitir na criação): vocab vem de tabelas-pedido
  (`tabelas-pedido.md:Arestas`), mas o retorno é indocumentado (L-TPD-1) e os
  vocabs divergem entre páginas (L-TPD-3). Default: **omitir o campo** e deixar o
  ERP atribuir **[SEM EVIDÊNCIA: nenhum modelo diz qual situação um pedido nasce;
  omitir é o caminho sem risco pois o campo não é required]**.
- **id_vendedor**: se a frase citar vendedor, `POST vendedores.pesquisa.php`
  (obrigatório resolver — "Vendedores não existentes geram erro",
  `incluir-pedido.md:Transporte/Vendedor`). Busca parcial **não** afirmada neste
  endpoint (L-PVE-1) → match exato de nome/código ou HITL. Se não citar, usar o
  `id_vendedor` do cadastro do cliente (fase 1, passo 2) ou omitir.
- **id_lista_preco**: usar `contato.id_lista_preco` se existir (aresta
  `contatos.obter → listas-precos`, `obter-contato.md:Arestas`); se a frase citar
  uma lista por nome, `POST listas.precos.pesquisa.php` (`pesquisa` é opcional
  aqui, `pesquisar-listas-precos.md:Parâmetros`). Zero resultados: comportamento
  indocumentado (L-PLP-3) → tratar como "não achou", HITL.
- **numero_pedido_ecommerce**: se a frase trouxer um identificador externo,
  preencher — duplicata é rejeitada com erro 30 documentado
  (`incluir-pedido.md:Metadados — errors`), o que o torna a única âncora de
  dedupe evidenciada. Se não trouxer, omitir (efeito combinado dos campos
  ecommerce é lacuna L-INC-1).

## 5. Fase 4 — Montar o payload e travar os defaults perigosos

Montar `pedido` JSON (formato=json aceito, `incluir-pedido.md:Parâmetros de
envelope`) com:

- `cliente.nome` (required) + `cliente.codigo` (resolvido na fase 1) — o codigo
  dispara o carregamento de dados do banco (`incluir-pedido.md:Metadados —
  side_effects`), cobrindo endereço/documentos sem o agente copiar 17 campos.
- **`cliente.atualizar_cliente = "N"`** — decisão de segurança: o default
  documentado é "S" e **atualiza o cadastro do cliente** como side effect
  (`incluir-pedido.md:Metadados — side_effects`; aresta `writes` 0.5 em
  `GRAFO.md:Arestas — doc-note`). Como o agente não está mandando o cadastro
  completo, deixar "S" arrisca sobrescrever dados com payload parcial
  **[SEM EVIDÊNCIA: o modelo não diz se a atualização é full-replace ou merge;
  "N" é a escolha conservadora diante da lacuna]**.
- `itens[]` da fase 3. `forma_pagamento`, `id_vendedor`, `id_lista_preco`,
  `numero_pedido_ecommerce` da fase 4, se resolvidos.
- `parcelas[]`: só se a frase as ditar — elas determinam os títulos de
  lancar-contas (aresta consumes 0.5, `lancar-contas.md:Arestas`), e o
  comportamento sem parcelas é lacuna (L-LCO-3).
- `marcadores[]`: omitir, salvo pedido explícito — descrição inexistente **cria
  marcador automaticamente** (side effect documentado, `incluir-pedido.md:Marcadores`).

## 6. Fase 5 — Confirmação humana única (HITL) e escrita

incluir-pedido é `risk: write`, `idempotent: unknown` (L-INC-5). Portanto:

1. **Resumo de confirmação única** ao humano: cliente (nome + código), itens
   (produto, qtd, valor unitário + origem do preço: "lista do cliente" vs
   "cadastro" vs "inferido"), total calculado pelo agente, forma de pagamento,
   vendedor, e os defaults travados (atualizar_cliente=N, sem marcadores, sem
   lançamentos automáticos). HITLs de resolução (fases 1–4) podem ser fundidos
   nesta única interação quando surgirem **[SEM EVIDÊNCIA: "confirmação única" é
   política de UX do agente; os modelos só sustentam *que* escrever exige
   confirmação, não o agrupamento]**.
2. `POST pedido.incluir.php`. Parse do retorno: `status` global **e**
   `registros[].registro.status` — o endpoint retorna lista de registros
   (`incluir-pedido.md:Campos (response)`) e o comportamento parcial/assíncrono
   é lacuna (L-INC-7); o padrão por-registro já é documentado em incluir-contato
   (`incluir-contato.md:Metadados — side_effects`).
3. Erros de negócio mapeados (todos de `incluir-pedido.md:Metadados — errors`):
   - **codigo_erro 2** (token inválido): parar tudo, credencial — não é
     retentável, escalar ao humano.
   - **31** (campo obrigatório faltando): preencher o campo nomeado na mensagem
     e reenviar — ação documentada ("preencher o campo indicado na mensagem").
   - **30 "Cliente ... não encontrado"**: voltar à fase 1 (pesquisar/incluir
     contato) — ação documentada.
   - **30 "sem estoque disponível"**: consultar obter-estoque (ação documentada)
     e HITL com o saldo real.
   - **30 "pedido duplicado"**: **não retentar**; `POST pedido.obter.php`… o id
     não vem no erro — resolver o pedido existente via `pedidos.pesquisa.php`
     com `numeroEcommerce` (parâmetro blocking-key, `pesquisar-pedidos.md:Parâmetros`)
     e devolver o pedido existente. Ação documentada: "obter o pedido existente
     em vez de re-incluir".
4. **Falhas de rede / timeout / 5xx:** nenhum modelo documenta rate limit,
   retry-after ou idempotência (L-GLOBAL-3, L-INC-5). Política: **não retentar
   cegamente**. Antes de qualquer reenvio, verificar se o pedido nasceu:
   `pedidos.pesquisa.php` por `numeroEcommerce` (se houver) ou por
   `cliente`+`dataInicial/dataFinal` (parâmetros em
   `pesquisar-pedidos.md:Parâmetros`; at-least-one é constraint documentada).
   Se havia `numero_pedido_ecommerce`, a re-submissão é segura pela rejeição de
   duplicata (erro 30 documentado). Sem ele, só reenviar após a pesquisa voltar
   vazia **[SEM EVIDÊNCIA: política de retry inteira — os modelos só fornecem as
   peças (dedupe por numero_ecommerce, pesquisa por cliente/data), não a
   estratégia]**.
5. Sucesso → capturar `registro.id` e `registro.numero`
   (`incluir-pedido.md:Campos (response)` — produces `pedido.id`, `pedido.numero`).

## 7. Fase 6 — Confirmação pós-escrita e lançamentos (fora do default)

1. `POST pedido.obter.php` com o `id` — "confirmação pós-inclusão" é o uso
   documentado (`obter-pedido.md:Metadados — when_to_use`). Conferir situação
   (vocab de 8 valores documentado, `obter-pedido.md:Campos (response) — Dados
   gerais`), itens e `total_pedido`. Divergências de schema obter↔incluir
   (`item.codigo` 20 vs 60, `info_adicional` vs `informacao_adicional` — L-OBP-2)
   não bloqueiam a leitura, mas proíbem reusar o payload de obter para reescrita
   sem mapeamento.
2. **lancar-estoque e lancar-contas NÃO fazem parte do fluxo default.**
   Justificativa: ambos são `risk: write`, `idempotent: unknown` com lacunas
   críticas explícitas — dupla baixa (L-LES-3) e dupla geração de títulos
   (L-LCO-4) — e erros totalmente indocumentados (L-LES-2, L-LCO-2). Executar só
   por pedido explícito do humano, como etapa separada, nesta ordem (sequence
   documentada: incluir → lançar estoque → lançar contas,
   `lancar-estoque.md:Metadados — when_to_use`):
   - `pedido.lancar.estoque.php` com `id`; `id_deposito` omitido (default
     "principal" documentado, `lancar-estoque.md:Parâmetros`) — não há endpoint
     para resolver depósito (L-LES-1). Antes, saldo já checado na fase 3.
   - `pedido.lancar.contas.php` com `id`; antes, confirmar parcelas via
     obter-pedido (ação recomendada em `lancar-contas.md:Metadados — errors`).
   - Em falha de rede após qualquer um dos dois: **nunca retentar** sem validação
     humana — não há leitura no escopo que prove o lançamento anterior (pesquisar
     contas-receber é stub, `GRAFO.md:Stubs externos`).
3. **alterar-pedido** entra só como rota de correção, nunca no caminho feliz:
   full-replace documentado ("substitui completamente os dados anteriores") e só
   em situação "aberto"/"aprovado" (`alterar-pedido.md:Metadados — side_effects`).
   Mitigação documentada: obter antes, reenviar tudo (`alterar-pedido.md:risk`).

## 8. Formato de saída (o que o agente devolve/consome)

**[SEM EVIDÊNCIA: formato inteiro é proposta de design; os modelos só sustentam
os campos individuais, citados abaixo]**

```json
{
  "resultado": "criado | pendente_hitl | falhou",
  "pedido": { "id": 0, "numero": 0, "situacao": "", "total_pedido": 0 },
  "resolucoes": [
    { "slot": "cliente", "valor": "Fabiana Silva", "origem": "contatos.pesquisa.php",
      "match": "unico | hitl | codigo_exato", "contato_id": 0, "codigo": "" },
    { "slot": "itens[0].produto", "valor": "SKU X", "origem": "produtos.pesquisa.php",
      "produto_id": 0, "match": "codigo_exato" },
    { "slot": "itens[0].valor_unitario", "valor": 0.0,
      "origem": "preco_promocional (lista do cliente) | preco (cadastro) | hitl",
      "provenance": "inferred (L-INC-4)" }
  ],
  "defaults_travados": { "atualizar_cliente": "N", "situacao": "omitida",
    "marcadores": "omitidos", "lancamentos": "nao_executados" },
  "hitl": [ { "pergunta": "...", "opcoes": ["..."], "status": "respondida | pendente" } ],
  "erros": [ { "endpoint": "...", "codigo_erro": 0, "acao_tomada": "..." } ],
  "pendencias": [ "lancar-estoque aguardando pedido explícito" ]
}
```

`pedido.id/numero` de incluir (`incluir-pedido.md:Campos (response)`);
`situacao`/`total_pedido` da confirmação em obter (`obter-pedido.md:Campos
(response)`). `provenance: inferred` reflete a regra dos modelos de marcar o que
não é `documented`.

## 9. Decisões tomadas SEM evidência nos modelos (consolidado)

1. **Ordem dos fallbacks de busca de contato** (afrouxar termo → CPF) — fase 1.
2. **`situacao = "A"` ao cadastrar contato novo** — o enum [A,I,S] não declara default.
3. **`item.descricao = produto.nome`** — composição natural, sem aresta nos modelos.
4. **`preco_promocional` antes de `preco`** como valor do item — default_source
   registrado é inferred (L-INC-4); a precedência é escolha minha.
5. **`cliente.atualizar_cliente = "N"`** — default documentado é "S"; inverti por
   segurança diante de side effect de escrita em cadastro (lacuna de escopo da
   atualização).
6. **Omitir `situacao` na criação** — vocabs divergentes (L-TPD-3) e nenhum
   modelo diz a situação de nascimento do pedido.
7. **Confirmação humana única agregada** — política de UX; os modelos só
   sustentam que writes pedem confirmação.
8. **Política de retry de rede inteira** (pesquisar antes de reenviar; dedupe
   via numero_pedido_ecommerce) — montada de peças documentadas, sem endosso
   direto (L-GLOBAL-3, L-INC-5).
9. **Excluir lancar-estoque/lancar-contas do default** — decisão de risco
   minha, ancorada nas lacunas críticas L-LES-3/L-LCO-4 (a decisão é minha; as
   lacunas são documentadas).
10. **Formato JSON de saída** — proposta de design integral.

## 10. Lacunas que bloqueiam ou condicionam este workflow

| Lacuna | Impacto no fluxo |
|---|---|
| L-GLOBAL-3 (rate limits) | Sem política de retry/backoff fundamentada — fase 5, item 4 |
| L-INC-5 / L-LES-3 / L-LCO-4 (idempotência) | HITL obrigatório antes de writes e veto a retentativa cega |
| L-INC-4 (default de valor_unitario) | Preço sempre marcado como inferido; HITL se sensível |
| L-PSC-3 / L-PSPR-3 / L-PVE-1 (semântica de busca) | Match automático restrito a código/CPF exato; resto → HITL |
| L-TFP-1/3, L-TPD-1/3 (tabelas indocumentadas) | forma_pagamento/situacao só com match inequívoco ou HITL |
| L-CON-5 (zero resultados = erro) | Steering de "não achou" ≠ falha de infra em todas as pesquisas |
| L-LES-1 (sem endpoint de depósitos) | lancar-estoque sempre com depósito default |
| L-INC-2 / L-INC-C-1/3 (cpf_cnpj e dedupe) | Não usar cpf_cnpj como chave implícita; dedupe de contato = pesquisa prévia |
