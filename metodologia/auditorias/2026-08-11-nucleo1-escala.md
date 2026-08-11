# Auditoria — CLI AGENT-FIRST / Núcleo 1

Li os dois documentos-alvo, os 3 relatórios brutos de pesquisa e o `pedido.criar.md` (contexto extra). Veredito primeiro, problemas depois, recomendações no fim.

## Veredito geral

**A pesquisa é sólida; a engenharia de escala ainda não existe.** A destilação da metodologia é fiel aos relatórios brutos (chequei item a item — nada inventado, caveats de evidência preservados), e a análise do `pedido.incluir` é tecnicamente boa — as arestas por nota de rodapé (escrita fantasma em cliente, criação implícita de marcador/intermediador) são exatamente o tipo de achado que justifica o fallback LLM estilo KAT. Mas o que existe hoje é um **exercício artesanal de um endpoint**, não um pipeline. Para 300+ endpoints, na forma atual, **não escala** — por três razões estruturais: (1) o grafo vive em prosa dentro de markdowns por-endpoint, sem fonte máquina-legível; (2) não há método de descoberta do grafo global, só análise local; (3) não há nada automatizado ainda, e a própria metodologia manda "gerar, nunca escrever à mão" — regra que o primeiro caso real já violou.

## A) Conteúdo

**O que está correto:**
- Destilação fiel às pesquisas. As referências (RESTler, KAT, ODG, arXiv 2604.13108, MCPGauge) batem com os relatórios brutos, incluindo os caveats de força de evidência. Isso é raro e bom.
- A análise do `pedido.incluir`: as 8 arestas consumidas fazem sentido, confiança anotada com critério declarado, lacunas registradas sem inventar resposta (nota 2 contraditória sinalizada corretamente como "validar com chamada real"). Coerente com a regra "não inventar" da metodologia.
- A detecção de arestas de **escrita fantasma** (`pedido.incluir → contato.alterar`) é o achado mais valioso do exercício — RESTler puro não pegaria isso, valida a camada 2 do pipeline.

**Problemas de conteúdo:**

**Crítico — a metodologia não responde "de onde vêm os endpoints produtores".** O caso aplicado lista "produtor provável: `produto.incluir` → `produto.pesquisa`" — mas isso só foi possível porque o autor já conhecia a API do Tiny. Não há etapa de **inventário**: como, a partir de HTML solto sem índice máquina-legível (a pesquisa 3 confirma: URL raiz quebrada), o pipeline descobre que `produto.pesquisa` existe? Sem um catálogo de endpoints como artefato prévio, "matching produtor–consumidor" é matching contra o nada. O passo 0 (inventário exaustivo de endpoints) está ausente dos dois documentos.

**Crítico — resolução de referências cruzadas não especificada.** Arestas apontam para nomes (`pedido.alterar.situacao`, "endpoints de estoque/faturamento") sem identificador estável, sem documento de destino, sem verificação de que o alvo existe. Em 300 endpoints isso vira link rot em massa: renomeou um doc, quebrou N arestas, e nada detecta.

**Importante — arestas produzidas incompletas.** `registro.numero` é listado como produzido mas sem consumidor; na prática `pedido.pesquisa` (v2) filtra por número — a análise não cruza isso. Mais grave: as arestas de **escrita fantasma** (o achado principal!) não entram na tabela do passo 2 nem nas "produzidas" do passo 4 — ficam só na prosa do passo 3. O formato não tem lugar normativo para arestas de escrita, só de dados. Num grafo ODG de verdade, `pedido.incluir --writes--> contato` é aresta de primeira classe.

**Importante — fidelidade parcial da destilação no formato.** A metodologia (linha 50-67 do núcleo) define estrutura canônica **por domínio** com seções `Instructions` e `Optional`. O caso aplicado saiu **por endpoint**, sem `Instructions`, sem `Optional`, sem resumo de domínio. Os 5 "passos" do ODG não batem com as "3 camadas" do pipeline (categorização nem aparece — `pedido.incluir` nunca é atribuído a um domínio). Ou o caso está errado, ou a estrutura canônica está; os dois documentos convivem sem reconciliação.

**Menor:**
- A pesquisa 3 nunca baixou o `swagger.json` (limitação declarada) — a tabela de "matéria-prima real" no núcleo apresenta como fato coisas parcialmente inferidas (ex.: "quase sem exemplos"). Aceitável porque sinalizado, mas a etapa 1 deveria ter como primeiro passo executável "baixar e parsear a spec", que continua pendente.
- `pedido.criar.md` cita `contatos.pesquisa` / `pedido.pesquisa` e o ODG cita `pedido.pesquisa` vs. "contato.pesquisa" — nomenclatura de endpoints inconsistente entre os dois casos. Trivial num endpoint, corrosivo em 300.
- "Confiança: média/baixa" sem critério de threshold — quando uma aresta média vira alta? Só na fase 2? Não diz.

## B) Forma e escala

**(1) Por-endpoint vs por-domínio — sim, é inconsistência real, e reveladora.** A metodologia manda por-domínio; a primeira aplicação saiu por-endpoint porque a análise ODG é naturalmente por-endpoint. As duas granularidades são de **artefatos diferentes**: o grafo é por-endpoint, o documento de consumo é por-domínio. A metodologia misturou os dois num "formato canônico" só. Correto: ODG por-endpoint (máquina) → docs por-domínio (render para agente). Hoje isso não está separado.

**(2) Grafo em prosa/tabelas markdown não escala.** Com 300 endpoints e estimativa conservadora de 3–6 arestas cada, são 1.000–2.000 arestas espalhadas em ~30 arquivos markdown, escritas em linguagem natural, sem checagem de integridade referencial. Impossível responder "quem consome `produto.id`?", "há ciclos?", "qual o caminho mínimo de cadastro-zero até pedido faturado?" — que são exatamente as perguntas que um CLI agent-first precisa responder para orquestrar fluxos como o `pedido.criar`. A própria pesquisa 1 cita WuppieFuzz exportando o grafo como artefato separado — a destilação ignorou essa parte.

**(3) Automatizável vs julgamento — a metodologia não separa.** Separação necessária:
- **Automatizável (determinístico):** inventário de endpoints (parse de spec / scraping), matching estático `id_*`/schema (passo 2 inteiro), extração de arestas produzidas do response schema, detecção de órfãos/MECE, validação de integridade referencial do grafo, render dos markdowns, contagem de tokens por doc.
- **LLM com revisão:** fallback semântico (passo 3), propósito de 1 linha para semantic matching, seção Instructions, classificação de confiança em prosa.
- **Humano:** resolver lacunas marcadas, decidir partições de domínio ambíguas, aprovar arestas de escrita fantasma.
Hoje o caso `pedido.incluir` foi 100% LLM/humano, inclusive a parte automatizável.

**(4) Custo de tokens.** Números que a metodologia dá: 2–10K tokens/doc de domínio × ~28 tags (Tiny v3) = 60–280K tokens no corpus — ok para retrieval por domínio. Mas o custo de **produção** não é estimado em lugar nenhum: análise estilo `pedido.incluir` custa uma sessão de agente por endpoint (o doc final tem ~1,2K tokens, mas a análise que o gerou lê ~80 campos + 15 notas + exemplos). ×300 endpoints = custo de LLM não trivial que deveria estar orçado na metodologia, com a regra óbvia: matching estático é grátis (script), LLM só nos endpoints onde a heurística falha — que é exatamente o desenho do KAT, mas o documento não operacionaliza ("fallback" não diz quem decide que a heurística falhou).

**(5) Consistência entre 300 análises — inexistente.** Não há template, schema, nem linter. O caso piloto já divergiu da estrutura canônica na primeira aplicação. Sem validação automática (cada endpoint em exatamente um domínio? toda aresta aponta para endpoint existente no inventário? confiança ∈ {alta,média,baixa}? toda aresta média/baixa tem item correspondente em Lacunas?), cada análise será um dialeto.

## Recomendações concretas

1. **Fonte única da verdade: grafo em YAML/JSON máquina-legível, markdown como render.** Um `odg.yaml` (ou um por domínio) com nós = endpoints (id estável, domínio, fonte/URL) e arestas tipadas (`consumes`, `produces`, `writes` — esta última ausente hoje), cada uma com `confidence`, `evidence` (nota N, campo X), `validated: false`. Markdowns de domínio **gerados** a partir dele + spec enriquecida. Isso resolve (2), (5) e a inconsistência por-endpoint/por-domínio de uma vez. O próprio estudo citado (arXiv 2604.13108: acurácia idêntica entre formatos) remove qualquer argumento contra — o YAML é para a máquina, o markdown para o agente.
2. **Adicionar Passo 0 à metodologia: inventário.** Artefato `endpoints.csv/yaml` exaustivo (da spec, ou do scraping, ou do catálogo olist-mcp para v2) antes de qualquer análise de arestas. Sem isso o matching não tem contra o quê matchear.
3. **Identificadores estáveis de endpoint** (`tiny.v2.pedido.incluir`) usados em todas as arestas; linter que falha em aresta para nó inexistente. Mata a link rot e a inconsistência de nomenclatura.
4. **Template + linter obrigatórios antes do segundo caso.** JSON Schema para o YAML do grafo; script de validação: partição MECE, integridade referencial, confiança controlada por vocabulário, toda aresta não-validada gera checkbox em Lacunas. Rodar em CI/pre-commit.
5. **Operacionalizar o fallback:** regra explícita de quando o LLM entra (ex.: matching estático produziu <N arestas para um endpoint de escrita, ou campo sem `id_*`/schema match). Sem isso, ou tudo vira LLM (caro) ou nada vira (perde os achados do passo 3).
6. **Corrigir o formato canônico para arestas de escrita.** Adicionar "Escreve em:" (writes) ao lado de "Produz/Consumido por" na estrutura — o achado mais valioso do piloto não pode continuar só na prosa.
7. **Baixar o swagger.json da v3 e refazer o levantamento da tabela "matéria-prima real"** com dados primários — hoje é o elo mais fraco da cadeia factual.
8. **Orçar tokens de produção** na metodologia: estimativa por endpoint por camada (estático ≈ 0, LLM ≈ XK), para que "300 endpoints" seja uma decisão de custo consciente, não uma surpresa.

**Pendência que só o autor resolve:** as duas "decisões pendentes" do núcleo (sigla DARAP; escopo v1 = só OpenAPI ou já inclui scraper) bloqueiam o desenho do Passo 0. Recomendo: v1 só OpenAPI (Tiny v3) — o caso v2 já provou que o caminho HTML funciona mas é 5–10× mais caro por endpoint; scraper entra como núcleo separado.