# Núcleo 1 · Etapa 1 — Grafo de dependências (ODG) em escala

> Transformar o inventário (Etapa 0) + a spec/doc num **grafo máquina-legível** de dependências entre endpoints, e renderizar dele os documentos por domínio para agentes.
> v3.4 — estudo N3 (2026-08-12): exemplo serializado de request obrigatório nos modelos de escrita (G-E-9); metadado opcional `papel` para endpoint nativo de validação/preview/match (ADR 0007); nota normativa da divisão de risco N1/N2 (ADR 0007). v3.3 — merge da experimental validada na bancada A/B: probe `.md` oficial + cobertura de llms.txt (Etapa 0), IDL `AtLeastOne`, lacunas `divergencia-intra-fonte`/`tabela-indocumentada`, estabilidade solo com distância de contexto. v3.2 — 8 achados da bancada de enriquecimento. v3.1 — QA normativo. v3 — modelo enriquecido (pesquisa 2026-08-11). v2 — auditoria de escala, ADR 0004, validação em 3 APIs. Substitui o formato prosa-por-domínio da v1.

## Princípio central

**Dois artefatos, duas audiências, uma fonte.** O grafo (`odg.yaml`) é a fonte única da verdade — máquina-legível, lintável, consultável. Os Markdowns por domínio são **renderizados** a partir dele — jamais editados à mão. (Estudo arXiv 2604.13108: acurácia idêntica entre formatos — logo, cada formato serve ao seu consumidor.)

## O grafo — schema

### Nó (endpoint)

```yaml
id: "tiny.v3.pedidos.obter"      # operationId ou "GET /pedidos/{id}" — estável, único
method: GET
path: /pedidos/{id}
domain: pedidos                   # partição MECE auditada pelo linter
source:
  kind: openapi                   # openapi | community | scrape | traffic | fuzz
  ref: specs/tiny-v3-swagger.json
summary: "Obtém um pedido pelo identificador"   # 1 linha, escrita para semantic matching
produces: [pedido.id, pedido.numero]            # campos da response
consumes: [pedido.id]                           # campos de input que referenciam recursos
```

### Aresta

```yaml
from: tiny.v3.pedidos.pesquisar   # produtor
to: tiny.v3.pedidos.obter         # consumidor
type: consumes                    # consumes | produces | writes | auth | sequence
field: pedido.id                  # o dado que flui
confidence: 0.9                   # 0..1 — ver regras abaixo
evidence:
  - kind: schema-match            # schema-match | naming-heuristic | embedding | llm-inference | doc-note | runtime-trace | manual
    ref: "pesquisar.responses.200.items[].id → obter.parameters.id"
validated: false                  # true só após confirmação dinâmica (fase 2)
validatedAt: null
```

### Regras de confidence (normativo)

| Origem da aresta (`evidence.kind`) | confidence |
|---|---|
| `schema-match` ($ref compartilhado) | 0.95 |
| `schema-match` (nome+tipo exato) | 0.85 |
| `naming-heuristic` (sufixo `_id`, path template) | 0.7 |
| `embedding` (similaridade ≥0.7) | 0.6 |
| `llm-inference` / `doc-note` (prosa da doc) | 0.5 |
| `runtime-trace` (validação dinâmica) | 1.0 + `validated: true` |

Toda aresta com `confidence < 1` gera entrada automática em lacunas até ser validada.

## O modelo enriquecido — metadados por campo e por endpoint (v3)

> Incorpora a pesquisa de 2026-08-11 (3 frentes: padrões de mercado agent-first, literatura acadêmica, engenharia reversa do caso `pedido.criar`). Motivação: grafo + tipos não bastam para um agente *operar* a API como tarefa de negócio — o que decide sucesso é semântica operacional, erros, constraints e ontologia de slots (evidência industrial: Hermes/EASE 2026 — 90% de planos corretos com doc enriquecida vs. ~70% de falha sem).
> **Proveniência é obrigatória em todo metadado:** `documented` (está na fonte, com citação), `inferred` (LLM/heurística, com evidência) ou `validated` (execução real). O que a fonte não diz vira **lacuna registrada — nunca suposição**.

### Por campo (de request e de response)

```yaml
- name: id_ecommerce
  type: integer
  required: false
  vocab: free                     # enum: [valores...] | free (com format: cpf_cnpj, data, sku...)
  slot: informable                # informable (restringe busca/identifica entidade) | requestable (dado recuperável do registro) | data (campo de payload de escrita, sem papel de busca)
  match_role: blocking-key        # blocking-key (busca exata: cpf_cnpj, email) | match-evidence (nome) | none | unknown (sem evidência para classificar — não confundir com none)
  default_source:                 # de onde o valor pode ser INFERIDO em vez de perguntado (novo tipo de aresta: não fluxo de dado, fonte de inferência)
    from: tiny.v3.pedidos.pesquisar   # endpoint que produz evidência de default (ex.: histórico do cliente → forma_pagamento)
    field: forma_pagamento
  provenance: documented          # documented | inferred | validated
  evidence: "nota 10 da página incluir-pedido"   # ver regra de citação abaixo
```

**Regra de citação (v3.2):** `evidence` cita por **âncora textual** — trecho literal curto da fonte entre aspas + localização (tabela/seção). Nunca "nota N" solto: fontes sem numeração quebram o esquema, e o auditor precisa localizar o trecho sem ambiguidade.
**Escopo de proveniência (v3.2):** proveniência por **tabela/grupo** é admitida quando todos os itens do grupo têm a mesma fonte; exceções individuais citam sua própria âncora.
**Arestas para nós fora de escopo (v3.2):** quando o grafo cobre um subconjunto da API, arestas para endpoints externos são permitidas com `evidence.kind: naming-heuristic` (máx. 0.7) tendo link de navegação da própria fonte como evidência de **existência** do nó — nunca de comportamento. O nó externo entra como stub (`external: true`).

### Por endpoint

```yaml
semantics:                        # semântica operacional — o que faz no negócio
  when_to_use: "..."
  when_not_to_use: "..."
  side_effects: ["cria marcador se descrição inexistente (nota 13)"]
risk: write                       # read | write | destructive — granulação BINÁRIA da API. As bandas finas de risco (helland + gates) vivem no contrato da tarefa (N2), porque dependem do contexto do workflow — divisão normativa: ADR 0007
papel: null                       # null | validacao | preview | match — endpoint NATIVO de validação/preview/fuzzy-match (ex.: /validate, /simulate, /preview). Só marcar com evidência documented; o N2 prefere o nativo à emulação (ADR 0007)
idempotent: unknown               # true | false | unknown (unknown → lacuna)
auth: "token estático por request (form-encoded)"
errors:                           # semântica de erro: steering do agente (Stripe/Vercel/Hermes)
  - status: "retorno.status = Erro"
    condition: "produto não localizado"
    action: "pesquisar produto antes (nota 8)"
constraints:                      # inter-parâmetro, taxonomia IDL (RESTest + extensão v3.3)
  - type: Requires                # Requires | OnlyOne | AllOrNone | ZeroOrOne | AtLeastOne (≥1 do grupo obrigatório) | relational
    fields: [id_ecommerce, numero_pedido_ecommerce]
    evidence: "nota 10"
examples:                         # exemplos REAIS da fonte, nunca placeholders
  - ref: "exemplo XML da página incluir-pedido"
```

**Exemplo serializado de request (v3.4 — normativo):** todo endpoint de escrita (`risk: write|destructive`) DEVE ter em `examples` a **forma serializada concreta do request** (ex.: o JSON aninhado `{"contatos":[{"contato":{...}}]}` ou o corpo form-encoded exato), com proveniência. Notação de path (`itens[].item.*`) documenta a estrutura, mas não substitui o exemplo serializado — quem monta o payload (N2/runtime) não pode ter de deduzir o envelopamento. Fonte não mostra a forma serializada → lacuna registrada, nunca exemplo inventado.

### Quando capturar cada coisa (acoplamento às 4 passadas)

| Metadado | Fonte | Passada |
|---|---|---|
| tipos, required, enums declarados | spec/HTML estruturado | 1 (estrutural) |
| papel (validacao/preview/match nativo) | spec/HTML estruturado | 1 (estrutural) — só `documented` |
| arestas consumes/produces | grafo | 1–3 (existente) |
| slot, match_role, vocab livre | heurística sobre nome/tipo/param | 2 (naming) |
| side_effects, constraints IDL, errors de prosa, default_source | **prosa da doc** (notas de rodapé) | 4 (LLM) — disparo obrigatório para todo endpoint de escrita |
| idempotent, errors não documentados | execução real | fase 2 (validação dinâmica) |

Endpoint de escrita **sempre** dispara leitura de prosa (passada 4), mesmo com arestas suficientes — side effects e constraints não aparecem em campo nenhum (achado do piloto: as 3 descobertas mais importantes vieram das notas).

## QA do modelo enriquecido (v3.2 — normativo)

O enriquecimento é feito por agente; agente alucina e omite. Quatro mecanismos obrigatórios:

1. **Checklist enforced pelo linter.** Todo endpoint de escrita DEVE ter `risk`, `semantics`, `errors`, `constraints` e **exemplo serializado de request** (v3.4) — cada um preenchido **ou** com lacuna registrada. Metadado faltando sem lacuna = lint falha. Métrica do pipeline: % de completude por endpoint (preenchido + lacuna = completo).
2. **Estabilidade da extração de prosa — procedimento (v3.2, variante solo v3.3).** Para cada afirmação vinda de prosa: (a) extrair e registrar com a âncora textual; (b) **sem olhar o que escreveu**, re-ler o trecho da fonte e re-escrever a afirmação do zero; (c) confrontar as duas versões; (d) repetir (b)–(c) uma terceira vez. Só entra como `inferred` o que for estável nas 3 versões; o que oscilar → lacuna. Em pipeline multiagente: 3 extrações independentes no mesmo input, mediana. **Executor solo (1 agente):** estabilidade com **distância de contexto** — extrair as afirmações de prosa de todos os endpoints primeiro (com âncoras); só depois re-derivar cada uma re-lendo **a âncora na fonte congelada**, nunca o próprio modelo; divergência → lacuna (validado na bancada A/B: 100% localizáveis, 0 oscilações).
3. **Auditoria adversarial — quem dispara (v3.2): o orquestrador, nunca o executor.** O agente principal (ou o pipeline) dispara um segundo agente **sem acesso ao raciocínio do executor**: toda afirmação precisa de `evidence` cuja âncora textual ele consegue localizar na fonte. Afirmação sem evidência localizável = removida e vira lacuna. O executor registra no artefato que a auditoria é pendente externa.
4. **Revisão amostral contra a fonte.** ~10% dos endpoints (mínimo 3) re-lidos na página raw por humano ou agente independente — mesma régua da Etapa 0.

**Escopo do artefato (v3.2):** modelando um endpoint isolado, o artefato é um único `.md` com a estrutura do ODG embutida (nó + arestas + metadados) — a exigência "fonte única em `odg.yaml` + render" vale para o pipeline em escala, que é onde o YAML e o render existem.

**Classificações de lacuna (v3.3 — normativo):**
- `divergencia-intra-fonte` — valores de vocab ou tamanhos de campo divergentes **entre páginas da mesma fonte** (ex.: `situacao` com 3+ grafias; incluir vs obter). Registrar com as variantes e a âncora de cada página; nunca escolher uma variante silenciosamente.
- `tabela-indocumentada` — o endpoint da tabela de domínio existe mas não tem schema de retorno documentado; o vocab vira lacuna desta classe e o endpoint da tabela entra como candidato a validação dinâmica (a chamada real revela o enum). **Antes de declarar esta lacuna, buscar o dado em TODAS as fontes congeladas** — vocab documentado numa página irmã (ex.: notas do `obter`) não é lacuna (falha encontrada na bancada A/B).

## O pipeline — 4 passadas de custo crescente

Cada passada só processa os pares **não resolvidos** pelas anteriores:

1. **Passada 1 — estrutural (grátis):** OpenAPI `links` explícitos + `$ref` de schema compartilhado + match exato nome+tipo (algoritmo RestTestGen, ~200 linhas).
2. **Passada 2 — naming (barato):** sufixos `_id`/`Id`, path template `/pedidos/{id}` ↔ campo `id`, singular/plural (heurísticas RESTler).
3. **Passada 3 — embeddings (médio):** sentence-transformers sobre nomes de parâmetros/campos, similaridade ≥0.7, top-3 por operação (AutoRestTest).
4. **Passada 4 — LLM (caro, <5% dos pares):** confirma/refuta arestas de confidence <0.7 e lê **prosa da doc** (notas de rodapé) — única fonte das arestas `writes` (escrita fantasma) e dos acoplamentos entre campos.

**Disparo da passada 4 (normativo):** endpoint de escrita (POST/PUT/PATCH/DELETE) com <2 arestas após passada 3, OU doc com notas de rodapé não mapeadas, OU par com confidence na zona 0.5–0.7.

## O linter (integridade — roda em CI/pre-commit)

- [ ] Toda aresta aponta para nó existente no grafo
- [ ] Todo endpoint em exatamente um domínio (partição MECE), zero órfãos
- [ ] `confidence` respeita a tabela por `evidence.kind`
- [ ] `validated: true` exige `validatedAt` e `evidence.kind: runtime-trace`
- [ ] Renomear `id` quebra o build (prova de integridade referencial — critério do bench)

Ferramentas: JSON Schema + ajv/check-jsonschema para estrutura; script próprio para regras referenciais.

## O render (YAML → Markdown por domínio)

Template Nunjucks gera `docs/dominios/<dominio>.md` (2–10K tokens) no formato canônico: `Instructions` (regras imperativas e armadilhas), `Endpoints` com propósito + params enxutos + arestas inline (`Produz:` / `Consumido por:` / **Escreve em:**), `Optional` para edge cases. Idempotente: dois renders seguidos produzem diff vazio (critério do bench).

## Fronteira com a Etapa 2

Esta etapa entrega o grafo e os docs. **Orquestração** (sequências de chamadas para um outcome, ex.: `pedido.criar`) é Etapa 2 — que exporta workflows em **Arazzo** usando os ids e arestas daqui (ADR 0004).

## Bancada de validação

`tests/bench/2026-08-11-nucleo1-escala/cenario.md` — primeiro alvo: Tiny v3 (197 endpoints, spec pronta); reproduzir ≥7 das 8 arestas estáticas do piloto artesanal `pedido.incluir`; LLM em <5% dos ~19k pares.
