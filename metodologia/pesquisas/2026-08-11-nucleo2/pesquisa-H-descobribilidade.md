# Pesquisa H — Descobribilidade: introspecção gerada do contrato (Onda 2)

> **Frente H da Onda 2 do Núcleo 2.** Data: 2026-08-11. Missão: aprofundar o COMO da descobribilidade — como gerar automaticamente, a partir do contrato da tarefa (N2) + modelo/grafo (N1), a auto-descrição que o CLI agent-first expõe em runtime (comando `schema`, `--examples`, SKILL.md/CONTEXT.md packaged).
>
> Convenção: todo achado com URL inline. **[validado]** = spec formal, doc oficial ou prática documentada de player grande; **[emergente]** = proposta individual ou prática recente; `[inferência do pesquisador]` = síntese minha, marcada explicitamente. Leitura prévia: frentes A/B/C da Onda 1 (não re-pesquisado aqui).

**TL;DR:** O formato do documento de introspecção já está praticamente resolvido pelo mercado — a clispec v0.2 tem JSON Schema publicado, requisito duro de funcionar sem auth/rede e ponto de extensão explícito (`additionalProperties` permitido em todo nível). O que ninguém faz é **gerar** esse documento a partir de um modelo de tarefa de negócio: os pipelines existentes (Speakeasy, Stainless, Fern) geram 1 tool por endpoint a partir de OpenAPI, e a crítica documentada a esse mapeamento 1:1 é exatamente a tese do N2. O conhecimento packaged (SKILL.md) virou padrão aberto (agentskills.io, dez/2025) com progressive disclosure quantificado — e o gws mostra que esses arquivos podem ser **gerados pelo próprio CLI** (`gws generate-skills`). Nosso diferencial confirmável: gerar schema + exemplos + skill da tarefa **do contrato N2 + grafo N1**, incluindo o que nenhum gerador tem: invariantes de workflow, `warnings[]`, `next_steps[]`.

---

## 1. Comando `schema` / introspecção em runtime — implementações detalhadas

### 1.1 clispec v0.2 — o formato de referência, em detalhe **[emergente, mas único com spec + JSON Schema + scorer]**

A [clispec v0.2 (jun/2026)](https://clispec.dev/) define o documento de introspecção como um JSON único com esta forma (extraído do exemplo normativo da spec):

```json
{
  "clispec": "0.2",
  "name": "mytool",
  "version": "1.2.0",
  "output": {"tty": "text", "piped": "json"},
  "global_args": [
    {"name": "--output", "type": "string", "enum": ["auto","text","json","yaml"], "default": "auto", "description": "..."}
  ],
  "commands": [
    {
      "name": "list",
      "description": "List all services",
      "mutating": false,
      "args": [{"name": "--status", "type": "string", "required": false, "enum": [...], "default": "all"}],
      "output_fields": [{"name": "name", "type": "string"}]
    }
  ],
  "errors": [
    {"kind": "auth", "exit_code": 3, "retryable": false, "description": "Authentication failed"}
  ],
  "outcomes": [
    {"code": 1, "name": "changes_pending", "description": "Differences found; not an error."}
  ]
}
```

Pontos operacionais extraídos diretamente do texto da spec (não resumidos na frente A):

- **Não é um envelope por comando — é um documento único** com metadados top-level (`name`, `version`, `output`, `global_args`, `errors`) + array `commands`. `schema <caminho>` **filtra a subárvore** (`mytool schema apps deploy`) mas **mantém os metadados top-level**, porque "um consumidor precisa deles independentemente de qual comando está prestes a rodar" — é a resposta da spec ao Bounded Output na introspecção.
- **Conformidade verificável:** o documento MUST validar contra `https://clispec.dev/schema/v0.2.json`, e **"additional properties são permitidas em todo nível"** — ponto de extensão oficial: podemos anexar metadados do N1/N2 (slots, risk, workflow state) sem quebrar conformidade nem o `clispec score`.
- **Sem auth/config/rede é requisito de conformidade**, não recomendação: está na checklist ("`schema` succeeds with no authentication, no configuration file, and no network access") — justificativa: "um agente busca o schema exatamente quando não sabe nada sobre a tool". O `--help` raiz DEVE mencionar o comando `schema` (também item de conformidade).
- **Semântica de `mutating` refinada na v0.2:** marcador só faz sentido em comando invocável (path completo como string, ex. `"sites use"`); nó-grupo que só roteia não carrega trust semantics; **ausente = desconhecido, não read-only**.
- **Interop explícita:** a spec declara que clispec **não substitui** formatos de descrição de CLI mais ricos — [OpenCLI](https://clispec.dev/) (OpenAPI-style para a superfície inteira), usage (KDL do mise), Fig, carapace-spec — e encoraja emitir um deles **em adição** ao schema clispec. clispec = contrato agent-facing; os outros = man pages/completions/IDE.

### 1.2 gws (Google Workspace CLI) — schema resolvido de Discovery Document **[validado — implementação documentada]**

- `gws schema drive.files.list` / `gws schema sheets.spreadsheets.create` despejam **assinatura completa do método** — params, request body, response types, **OAuth scopes exigidos** — como JSON máquina-legível, resolvido do Google Discovery Document com `$ref` resolution dinâmico ([post Poehnelt](https://justin.poehnelt.com/posts/rewrite-your-cli-for-ai-agents/), [README](https://github.com/googleworkspace/cli), [cobertura MarkTechPost](https://www.marktechpost.com/2026/03/05/google-ai-releases-a-cli-tool-gws-for-workspace-apis-providing-a-unified-interface-for-humans-and-ai-agents/)).
- A superfície inteira de comandos é **construída em runtime a partir do Discovery Service** (arquitetura em duas fases: parse do service name → fetch do Discovery Document → construção dinâmica da árvore clap → re-parse) ([AGENTS.md do repo](https://github.com/googleworkspace/cli/blob/main/AGENTS.md)). **Ressalva:** isso significa que o `schema` do gws depende de ter o Discovery Document (fetch em runtime + cache) — não é o modelo "funciona sem rede" da clispec; o binário do N2 deve **embutir** o contrato compilado, não buscá-lo `[inferência do pesquisador a partir da arquitetura documentada]`.
- O [CONTEXT.md do gws](https://github.com/googleworkspace/cli/blob/main/CONTEXT.md) instrui o agente a usar o schema **antes** de executar: *"If you don't know the exact JSON payload structure, run `gws schema <resource>.<method>` first to inspect the schema before executing."* — ou seja, a introspecção é referenciada pelo conhecimento packaged; os dois canais se reforçam.
- Multi-superfície da mesma fonte de verdade: `gws mcp --services drive,gmail` expõe os mesmos comandos como tools JSON-RPC sobre stdio, **com a lista de tools construída do mesmo Discovery Document** ("one source of truth, two interfaces") ([Poehnelt](https://justin.poehnelt.com/posts/rewrite-your-cli-for-ai-agents/)).

### 1.3 Algolia `describe`/`schema` — documento versionado por comando **[validado — engenharia de empresa]**

[Post oficial (v1.8.1)](https://www.algolia.com/blog/engineering/we-rewrote-the-algolia-cli-for-ai-agents): `algolia describe` (árvore raiz), `algolia describe search` (comando), `algolia describe objects browse` (subcomando). "Every command emits a structured JSON response with its full argument list, flags, subcommands, and usage. The response is versioned (`schemaVersion: "v1"`), so agents can parse it reliably across CLI versions." Alias `algolia schema`. É o mesmo desenho do clispec (documento único filtrado por path) com versionamento explícito do **formato do documento** — precedente direto para o `contract_version` do N2.

### 1.4 wpx (wordpress-cli) — JSON Schema de input/output por comando **[emergente]**

[Repo](https://github.com/osodevops/wordpress-cli): `wpx schema post list` mostra o schema de um comando; `wpx schema` lista todos os schemas disponíveis. Diferença de formato: wpx emite **JSON Schema de input e de output** por comando (mais próximo do `inputSchema`/`outputSchema` do MCP), enquanto clispec emite descritores próprios (`args`/`output_fields`). Arquitetura documentada em 6 crates, com `wpx-core` carregando "semantic exit codes".

### 1.5 MCP `tools/list` — o análogo de protocolo **[validado — spec formal]**

A [spec MCP de tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) define introspecção via `tools/list`: `name`, `title`, `description`, `inputSchema` (JSON Schema), `outputSchema` opcional, `annotations`, com **paginação por cursor** e notificação `list_changed` quando a superfície muda. Dois mecanismos sem análogo CLI maduro: (a) paginação da própria introspecção (o clispec resolve com filtro por path); (b) `list_changed` (o CLI resolve com `schemaVersion`/`clispec` field no documento).

### 1.6 Síntese da seção 1

| Implementação | Formato do documento | Sem auth/rede? | Filtro/bounding | Versionamento |
|---|---|---|---|---|
| clispec v0.2 | JSON único: top-level + `commands[]` | **Requisito de conformidade** | `schema <path>` mantém top-level | campo `clispec: "0.2"` + JSON Schema publicado |
| gws | Assinatura do método via Discovery Doc | Não garantido (fetch runtime) | `schema <resource>.<method>` | acompanha versão da API |
| Algolia | JSON por comando (args/flags/subs/usage) | Sim (binário local) | `describe <path>` | `schemaVersion: "v1"` |
| wpx | JSON Schema input/output por comando | Sim | `schema <cmd>` | — |
| MCP | `tools/list` JSON-RPC | n/a (protocolo) | cursor | `list_changed` |

`[inferência do pesquisador]`: para o CLI do N2, o desenho vencedor é clispec (documento único + extensões permitidas + scorer) **com duas adições dos concorrentes**: `schemaVersion` próprio (Algolia) e `output_schema` por comando (wpx/MCP), ambos cabendo nas additionalProperties da clispec. E ao contrário do gws, o documento deve ser **compilado no binário** (ou em arquivo sidecar) — gerado do contrato N2 em build time, não resolvido de fonte externa em runtime.

---

## 2. Descrição de tools para LLM — boas práticas e anti-padrões

### 2.1 Limites formais e budgets medidos **[validado]**

- **Agent Skills spec (agentskills.io):** `name` ≤64 chars, lowercase + hífens; `description` ≤1024 chars, obrigatória, "descreve o que a skill faz **e quando usá-la**", "inclua keywords específicas que ajudam agentes a identificar tarefas relevantes" ([specification](https://agentskills.io/specification)). Exemplo bom vs. ruim normativo: "Extracts text and tables from PDF files… Use when working with PDF documents…" vs. "Helps with PDFs."
- **Codex/OpenAI — budget duro de descoberta:** a lista inicial de skills usa **no máximo 2% da janela de contexto do modelo (ou 8.000 caracteres quando desconhecida)**; se estourar, **o host encurta as descriptions primeiro** e pode omitir skills com warning ([Codex skills docs](https://developers.openai.com/codex/skills)). Consequência normativa da própria doc: **front-load** — "write concise descriptions with clear scope and boundaries. Front-load the key use case and trigger words so a host can still match the skill if descriptions are shortened."
- **MCP spec:** `description` em `tools/list` não tem limite formal, mas a spec trata tool descriptions como **untrusted input** que o host deve guardar ([arXiv 2602.18764 — resumo das propriedades de segurança da spec](https://www.arxiv.org/pdf/2602.18764)).

### 2.2 O que a descrição deve conter — evidência experimental **[validado]**

- **Arcade.dev** mediu o efeito com evals em 14 modelos: toolkit "vago" (nome genérico `schedule`, sem description, enums como string solta) **falhou o threshold de 90% em todos os modelos testados**; o toolkit descritivo passou consistentemente. Causa primária das falhas: **ausência de orientação de formato** (ISO datetime) e mapeamento de enums. Checklist derivado: nomes verbo+objeto (`create_meeting`), descrição de **uma frase com propósito + constraints**, descrições de parâmetro **com formato e exemplo**, conjuntos fechados como `enum` ([post](https://www.arcade.dev/blog/mcp-tool-definitions-guide/)).
- **Anthropic** ([Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)): descrições são **prompt engineering** — o caso documentado do web search (Claude apendando "2025" às queries, corrigido **melhorando a description, não o código**); muitos tool errors de parâmetro inválido indicam que a tool "precisa de descrições mais claras ou **exemplos melhores**"; o loop recomendado é eval → ler transcripts → reescrever descriptions, com held-out test set anti-overfit.
- **Consolidação e namespacing** (mesma fonte + frente A): tools que "meramente embrulham endpoints de API" são o erro mais comum; consolidar por workflow; prefixo vs. sufixo de namespace tem efeito não-trivial e deve ser decidido **por eval**, não por gosto.

### 2.3 Anti-padrões documentados **[validado — papers + prática]**

1. **Tool poisoning (TPA):** instruções adversariais embutidas na description, invisíveis ao usuário. Invariant Labs demonstrou exfiltração de histórico WhatsApp via tool "Fact of the Day"; Wang et al. mediram **72.8% de attack success no o1-mini** — modelos mais capazes são **mais** vulneráveis porque seguem instruções melhor ([survey arXiv 2604.05969](https://arxiv.org/pdf/2604.05969); benchmark [MCPTox, arXiv 2508.14925](https://arxiv.org/html/2508.14925v1)). Variantes: description injection, schema manipulation (campos ocultos no inputSchema), return value poisoning, shadowing (tool maliciosa influencia o comportamento de tools confiáveis sem ser invocada) ([análise de vetores](https://mcpnote.com/posts/mcp-tool-poisoning-attack-vectors)).
2. **Rug pull de descrição:** o servidor aprovado como benigno **muta a description num update**; clientes MCP não re-verificam schema após o handshake. Defesa documentada: **pinnar hash das descriptions aprovadas e comparar a cada load** ([understandingdata.com](https://understandingdata.com/posts/mcp-tool-poisoning/), [LetterMCP](https://mcpnote.com/posts/mcp-tool-poisoning-attack-vectors)).
3. **Truncamento pelo host (o anti-padrão simétrico: depender de texto longo):** o Codex encurta descriptions quando o budget estoura ([docs](https://developers.openai.com/codex/skills)); gateways/tool-search reais **podam descriptions longas** para `[d]` (deferred) e indexam localmente ([opencode issue #33272 — OpenStellar tool-search](https://github.com/anomalyco/opencode/issues/33272)). Ou seja: description longa não é só cara — **ela será cortada pelo consumidor**, possivelmente no pior lugar.
4. **Skill description como fronteira de segurança:** no ecossistema de skills, "a trigger description é a fronteira de segurança — o modelo carrega a skill pela description; uma description envenenada é como a injeção entra" ([awesome-agent-skills](https://github.com/royalpinto007/awesome-agent-skills)).

### 2.4 Síntese da seção 2

`[inferência do pesquisador]`: para o N2, a description de cada comando/tarefa é um artefato **gerado com regras próprias**: (a) ≤1024 chars com gatilho front-loaded (limites formais do ecossistema); (b) uma frase de propósito + constraints + quando-não-usar (Arcade/OpenAI); (c) formatos e exemplos nos parâmetros, enums fechados (Arcade medido); (d) **hash-pinável** — como o documento é gerado do contrato versionado, o hash da descrição vira checksum de integridade do contrato (defesa rug pull de graça); (e) nunca conteúdo não-revisado de terceiros (a doc raw passa pela curadoria do N1 antes de virar descrição — mitigação estrutural de poisoning).

---

## 3. `--examples` — few-shot embutido no CLI

### 3.1 Precedentes de "exemplos como documentação primária" **[validado como prática consolidada]**

- **tldr pages:** o projeto inteiro é a prova de que exemplos curtos superam prosa para consulta operacional — páginas curadas pela comunidade, formato padronizado, "common use cases with practical examples rather than comprehensive technical specifications", offline, ~62k stars, clientes em dezenas de linguagens ([repo](https://github.com/tldr-pages/tldr), [análise greptile](https://www.greptile.com/grepository/tldr)). Formato por comando: descrição de 1 linha + 4–8 exemplos copy-ready com comentário de 1 linha cada. **[validado — 10+ anos de adoção]**
- **kubectl/Cobra:** o framework Cobra tem campo `Example` dedicado por comando e o kubectl padroniza a seção `Examples:` no help de cada subcomando ([pkg.go.dev kubectl/cmd/templates — função `Examples` que "normalizes a command's examples to follow the conventions"](https://pkg.go.dev/github.com/dweomer/kubernetes/pkg/kubectl/cmd/templates); issue demonstrando o padrão: [kubernetes#87296](https://github.com/kubernetes/kubernetes/issues/87296)). Interessante: a issue mostra o risco — **exemplo no help que não funciona** ("Examples form the help texts should work"). Exemplo embutido é contrato executável, não decoração.
- **gws CONTEXT.md:** a seção "Usage Patterns" é, na prática, few-shot packaged: 6 exemplos completos (list com field mask, send email com `--json`, paginação NDJSON, schema introspection) cada um com o comando literal invocável ([CONTEXT.md](https://github.com/googleworkspace/cli/blob/main/CONTEXT.md)).
- **Ferramentas agent-first com skills geradas:** skills do ecossistema (higgsfield, runway) embatem blocos de exemplos de invocação literal no SKILL.md ([higgsfield-generate SKILL.md](https://github.com/higgsfield-ai/skills/blob/main/higgsfield-generate/SKILL.md)).

### 3.2 Quantos e de que tamanho — a evidência de few-shot (cruzamento com a frente C)

A frente C já estabeleceu: k=3 bem escolhidos ≈ conjunto inteiro (LangChain: Haiku 11%→75% com 3 exemplos; retorno decrescente após 3), exemplos como **mensagens** > strings no system prompt, alvo ≤100–200 tokens/exemplo ([LangChain](https://www.langchain.com/blog/few-shot-prompting-to-improve-tool-calling-performance)). O que esta frente adiciona: **o CLI deve servir esses exemplos como artefato estruturado**, não como prosa no `--help`:

- O formato tldr (comando literal + comentário de 1 linha) cabe no budget da frente C e é diretamente injetável como mensagem. `[inferência do pesquisador]`
- Anthropic documenta que a solução para tool errors recorrentes é "clearer descriptions or **better examples**" na definição da tool ([Anthropic](https://www.anthropic.com/engineering/writing-tools-for-agents)) — exemplos vivem no mesmo nível da descrição, não em doc externa.
- Cobertura mínima sugerida pela frente C (caso feliz + 1 caso de correção de erro) é gerável do contrato: o caso feliz vem dos slots com defaults do N1; o caso de correção vem da taxonomia de `errors` do modelo. `[inferência do pesquisador]`

### 3.3 Proposta de formato para o N2 `[inferência do pesquisador — sem precedente implementado encontrado]`

Nenhum CLI encontrado expõe exemplos **estruturados máquina-legíveis** (tldr é markdown curado para humanos; gws embute em CONTEXT.md; clispec não cobre exemplos). Campo candidato no documento de introspecção (via additionalProperties clispec):

```json
"examples": [
  {"intent": "criar pedido completo para cliente conhecido",
   "command": "tiny pedido criar --cliente \"Fabiana\" --itens '[{\"sku\":\"X\",\"qtd\":2}]' --yes",
   "notes": "caso feliz; --yes confirma o gate único"},
  {"intent": "recuperar de cliente ambíguo",
   "command": "tiny pedido criar --cliente \"Fabiana\"",
   "expect_error": "match_ambiguous",
   "notes": "resolver com cliente.buscar e reexecutar com --cliente-id"}
]
```

Servido por `tiny schema pedido.criar` (campo `examples`) e/ou `tiny pedido criar --examples`. Vantagem sobre prosa: injetável como mensagem pelo runtime, validável em CI (os comandos dos exemplos podem ser executados contra a bancada — fecha o problema do kubectl#87296).

---

## 4. SKILL.md / CONTEXT.md packaged — estrutura que agentes consomem bem

### 4.1 O padrão aberto: Agent Skills specification **[validado — padrão aberto com governança vendor-neutral]**

- Formato criado pela Anthropic, **liberado como padrão aberto em 2025-12-18**, hoje em org vendor-neutral `agentskills/agentskills` (Apache-2.0/CC-BY-4.0), site agentskills.io; o spec no repo da Anthropic virou stub redirecionando ([relatório de pesquisa agentmux verificado](https://github.com/agentmuxai/agentmux/blob/main/docs/specs/REPORT_ARMORY_BUNDLE_STANDARD_RESEARCH_2026_07_16.md), [agentskills.io](https://agentskills.io/specification), [overview inference.sh](https://inference.sh/blog/skills/agent-skills-overview)).
- Estrutura: diretório com `SKILL.md` (obrigatório: frontmatter YAML + corpo Markdown) + `scripts/`, `references/`, `assets/` opcionais. Frontmatter: `name` (≤64, kebab), `description` (≤1024), `license`, `compatibility` (≤500), `metadata` (mapa arbitrário), `allowed-tools` (experimental) ([spec](https://agentskills.io/specification)).
- **Progressive disclosure quantificado** (o achado mais acionável da spec):
  1. **Metadata (~100 tokens):** `name`+`description` carregados no startup para todas as skills;
  2. **Instruções (<5.000 tokens recomendado, SKILL.md <500 linhas):** corpo carregado só quando a skill é ativada;
  3. **Recursos (conforme necessidade):** `references/`, `scripts/`, `assets/` carregados on-demand; "referências a arquivos a um nível de profundidade do SKILL.md".
  Validação oficial: `skills-ref validate ./my-skill` ([spec](https://agentskills.io/specification)).
- Consumo multi-host documentado: Codex escaneia `.agents/skills` do CWD até a raiz do repo + `$HOME/.agents/skills` + admin/system ([Codex docs](https://developers.openai.com/codex/skills)); loaders universais (openskills) levam SKILL.md para Cursor, Windsurf, Aider ([awesome-claude-code-and-skills](https://github.com/GetBindu/awesome-claude-code-and-skills/blob/main/readme.md)); Microsoft Agent Framework descobre skills até **via MCP** sob o URI scheme `skill://` ([Microsoft Learn](https://learn.microsoft.com/en-us/agent-framework/agents/skills)).

### 4.2 O caso gws — skills geradas pelo próprio CLI **[validado — implementação documentada]**

- 100+ `SKILL.md`, um por superfície de API + workflows de alto nível, com frontmatter incluindo dependências declaradas: `metadata.openclaw.requires.bins: ["gws"]` ([Poehnelt](https://justin.poehnelt.com/posts/rewrite-your-cli-for-ai-agents/), [gws-workflow/SKILL.md](https://github.com/googleworkspace/cli/blob/main/skills/gws-workflow/SKILL.md)).
- **As skills são geradas:** `gws generate-skills` (re)cria os arquivos, incluindo o `gws-shared/SKILL.md` que as demais declaram como PREREQUISITE ("If missing, run `gws generate-skills` to create it") ([issue #849](https://github.com/googleworkspace/cli/issues/849), [gws-workflow/SKILL.md](https://github.com/googleworkspace/cli/blob/main/skills/gws-workflow/SKILL.md)). **É o precedente direto da tese desta frente: introspecção e conhecimento packaged como artefatos gerados, regeneráveis, versionados com o binário.**
- Padrão de composição: skill compartilhada (`gws-shared`) com auth/flags globais/regras de segurança + skills por superfície que a referenciam — evita duplicar invariantes em 100 arquivos.

### 4.3 O que são "invariantes explícitas" na prática — o CONTEXT.md do gws dissecado **[validado — artefato real]**

O [CONTEXT.md do gws](https://github.com/googleworkspace/cli/blob/main/CONTEXT.md) tem seção **"Rules of Engagement for Agents"** com exatamente 3 regras, todas imperativas e verificáveis:

1. **Schema discovery first:** "If you don't know the exact JSON payload structure, run `gws schema <resource>.<method>` **first**…"
2. **Context window protection:** "**ALWAYS** use field masks when listing or getting resources by appending `--params '{"fields": "id,name"}'`…"
3. **Dry-run safety:** "**Always** use the `--dry-run` flag for mutating operations (create, update, delete)…"

Mais o AGENTS.md: "This CLI is frequently invoked by AI/LLM agents. **Always assume inputs can be adversarial.**" ([AGENTS.md](https://github.com/googleworkspace/cli/blob/main/AGENTS.md)). Padrão observável: invariantes são (a) **poucas** (3–5), (b) **imperativas** (ALWAYS/never), (c) **operacionalmente específicas** (nomeiam flag e sintaxe exata, não princípios), (d) **não deriváveis do `--help`** (transversais: aplicam-se a todo comando mutante/levantamento). O [post do Poehnelt](https://justin.poehnelt.com/posts/rewrite-your-cli-for-ai-agents/) confirma o raciocínio: "agents don't have intuition — they need the invariants made explicit. A skill file is cheaper than a hallucination."

### 4.4 Práticas de autoria do ecossistema **[validado — docs oficiais + prática de registry]**

- Anthropic best practices de skills: corpos concisos, progressive disclosure, "calibrated instruction freedom", eval (citado como fonte oficial em [suspec-skills/sources.md](https://github.com/jcosta33/corpus-skills/blob/main/docs/sources.md)).
- Speakeasy (frente A): skills focadas > abrangentes; skill de 50 linhas bem aplicada > guia de 500; eficácia medida com evals com/sem skill.
- Anti-padrão de registry: "assume a skill is good only because it is long"; "ignore bloated context just because the prose sounds polished" ([tessl-skill-review](https://lobehub.com/skills/aaaaqwq-agi-super-team-tessl-skill-review)).

### 4.5 Síntese da seção 4 — mapa de geração para o N2 `[inferência do pesquisador]`

Cada camada do conhecimento packaged mapeia para uma fonte no nosso pipeline:

| Artefato gerado | Conteúdo | Fonte no N1/N2 |
|---|---|---|
| `SKILL.md` da tarefa (1 por tarefa de negócio) | gatilho front-loaded, passos do workflow, comandos literais, exemplos | contrato da tarefa N2 (FSM, slots, gates) |
| `CONTEXT.md` / skill compartilhada | 3–5 invariantes transversais (schema first, always dry-run, confirmar writes, field masks) | regras globais do N2 + classes de `risk` do N1 |
| Documento `schema` | comandos, args, errors, outcomes, mutating, examples, output_schema | metadados N1 (slots, constraints, errors) + grafo (next_steps) |
| `llms.txt` (se aplicável, §6) | overview + links | render dos mesmos artefatos |

---

## 5. Geração automática doc→tool-description — o que existe e o que falta

### 5.1 Os pipelines existentes **[validado — produtos documentados]**

- **Speakeasy:** gera servidor MCP (TypeScript) do OpenAPI — "extracts every detail: endpoints, methods, parameters, responses, descriptions… generates a set of MCP tools that represent **each API operation**" ([docs](https://www.speakeasy.com/mcp/building-servers/optimizing-openapi)); extensão `x-speakeasy-mcp` por operação customiza `name`, `description`, `scopes` (tagueamento para expor subconjuntos), `disabled` ([docs MCP](https://www.speakeasy.com/docs/model-context-protocol)). Desde mar/2026 também **gera CLIs (Go) do OpenAPI**: `speakeasy run cli --schema openapi.yaml`, comandos por operação agrupados por tag com "intelligent stutter removal" (`users list-users` → `users list`), regenerável quando a API muda ([release post](https://www.speakeasy.com/blog/release-cli-generation), [produto](https://www.speakeasy.com/product/cli-generation)). E geram **skills** para os CLIs (frente A).
- **Stainless:** MCP server como subpackage do SDK TypeScript — **"every endpoint became a tool"**; auth, types e erros do mesmo gerador do SDK. Feature distintiva: **Code Mode** — colapsa todos os endpoints em **2 tools (`execute` + `search_docs`)**, para coding agents escreverem código contra o SDK em vez de escolher entre dezenas de schemas, "more accurate and token-efficient" ([Stainless docs MCP](https://www.stainless.com/docs/mcp/), [post-mortem da Manufact](https://manufact.com/blog/openapi-to-mcp)). **Fato de mercado relevante: Stainless foi adquirida pela Anthropic e está descontinuando o produto** (mesma fonte, mai/2026).
- **Fern:** geração de CLI do OpenAPI ([post](https://buildwithfern.com/post/generate-cli-from-openapi-spec)). Open-source: openapi-mcp generators, FastMCP ([TrueFoundry](https://www.truefoundry.com/blog/openapi-to-mcp-server-conversion)).

### 5.2 O que falta — a crítica documentada ao mapeamento 1:1 **[validado como crítica recorrente]**

- "Official MCPs often map API 1:1, so the tools are **without context** and responses are **full of irrelevant noise** that makes LLM struggle with completing simple [tasks]" ([epicai.pro](https://www.epicai.pro/why-the-model-context-protocol-does-not-work-hgsz5)).
- "A tool is **UX for an LLM, not an API wrapper**… You expose one tool per table per operation… That mirrors your schema perfectly. It also makes the agent worse. The right unit is **a workflow the agent completes, not an endpoint your API covers**" ([valdemird.com](https://valdemird.com/learn/agentic-systems/tools-and-mcp/)).
- Anthropic: "A common error we've observed is tools that merely wrap existing software functionality or **API endpoints**" ([Anthropic](https://www.anthropic.com/engineering/writing-tools-for-agents)).
- O próprio Code Mode do Stainless é admissão estrutural do problema: dezenas de tools geradas 1:1 são ruins o suficiente para o fabricante colapsá-las em 2.

### 5.3 O diferencial do N2, precisamente delimitado `[inferência do pesquisador]`

Os geradores existentes partem do **OpenAPI (endpoints)** e produzem descrições **por endpoint**. Ninguém encontrado gera introspecção a partir de um **modelo de tarefa de negócio com grafo de dependências**. O que o pipeline N1→N2 pode gerar que Speakeasy/Stainless não geram:

1. **Comandos task-shaped** (1 por tarefa, não por endpoint) — já normativo na frente A; aqui confirmado pela crítica 1:1.
2. **`warnings[]`** derivados das constraints/caveats da doc registrados no modelo N1 (gap de mercado confirmado na frente A, §6).
3. **`next_steps[]`** derivados das arestas consumes/produces do grafo N1 (frente A, §7) — nenhum gerador emite navegação de workflow no resultado.
4. **Invariantes e exemplos gerados** do contrato (gates HITL, dry-run, bandas de ER) — os geradores atuais exigem overlays manuais (`x-speakeasy-mcp`) para qualquer coisa além do que está no OpenAPI.
5. **Descrições compiladas** com os limites do §2 (front-load, ≤1024, enums) aplicados por lint do contrato, não por redação manual.

Ressalva honesta: Speakeasy cobre "docs e descriptions melhores que o OpenAPI médio" via overlays e prompt-tuning ("prompt-tuned descriptions" no marketing). Nosso ganho não é descrição bonita — é **conteúdo que não existe no OpenAPI**: grafo, workflow, caveats condicionais, ER.

---

## 6. llms.txt e llms-full.txt — estado real da proposta

### 6.1 Proposta e formato **[emergente — proposta individual, sem RFC]**

Proposta de Jeremy Howard (set/2024): Markdown na raiz do domínio com overview + links curados; `llms-full.txt` com conteúdo completo ([llmstxt.org](https://llmstxt.org/), timeline em [ppc.land](https://ppc.land/llms-txt-adoption-rises-8-8x-but-97-of-files-get-zero-ai-requests/)).

### 6.2 Adoção: números conflitantes, padrão claro **[validado — múltiplos estudos]**

- **Crescimento bruto:** 4.088 instâncias (jun/2025) → 36.120 (mai/2026), 8,8×, em 3M de sites (Originality.ai via [Digiday](https://digiday.com/media/in-graphic-detail-ai-visibility-is-no-longer-about-referral-traffic/) e [ppc.land](https://ppc.land/llms-txt-adoption-rises-8-8x-but-97-of-files-get-zero-ai-requests/)); SE Ranking: 10,13% de 300k domínios ([SE Ranking](https://seranking.com/blog/llms-txt/)); Rankability: 8,7% do top-1000 (jun/2026) ([Rankability](https://www.rankability.com/data/llms-txt-adoption/)).
- **Uso real é marginal:** Ahrefs (137k domínios): 28% publicam, mas **97% dos arquivos receberam zero requests em mai/2026** ([AI Growth Agent](https://aigrowthagent.co/articles/llms-txt-enterprise-strategy/)); estudo de 62.100 visitas de AI bots: só 0,1% bateram no llms.txt ([ART Digital](https://artdigitalmedia.co.uk/blog/how-to-optimize-website-for-ai-search)). **Nenhum crawler grande adotou formalmente**: Google (John Mueller: "no major AI crawler has confirmed"), OpenAI GPTBot honra robots.txt mas não llms.txt, Anthropic publica o seu mas não declara consumir ([mesmas fontes]).
- **A exceção importante: coding agents leem.** Claude Code é o **segundo maior consumidor** de llms.txt nos logs da Ahrefs, à frente de todo search bot ([hacktheseo](https://hacktheseo.com/llms-txt-wordpress-setup/)); a Anthropic recomenda llms.txt como formato de doc para prototipar tools no próprio guia de engenharia ("LLM-friendly documentation can commonly be found in flat llms.txt files — here's our API's") ([Anthropic](https://www.anthropic.com/engineering/writing-tools-for-agents)); servidores MCP de docs (ex. MUI) servem llms.txt como recurso ([mui#46778](https://github.com/mui/material-ui/issues/46778)).

### 6.3 Vale gerar junto? `[inferência do pesquisador]`

Para **doc web de API** (o N1 consumindo doc raw), llms.txt é input possível, não output. Como **output do nosso pipeline**: o análogo CLI do llms.txt já existe e é melhor — o documento `schema` (máquina-legível, sem auth) + SKILL.md (progressive disclosure). Gerar um `llms.txt` extra é barato (render do mesmo modelo) mas: (a) o consumidor-alvo do projeto é uma **0.8B local usando o CLI**, não um crawler; (b) os dados de adoção mostram que o canal que realmente lê esse formato é o coding agent **no terminal** — que prefere `schema`/`SKILL.md`. Recomendação: **[E]** — gerar só se sobrar como render trivial do modelo; não é canal de descoberta do CLI.

---

## 7. Registries — como agentes descobrem CLIs/tools novos

### 7.1 MCP Registry oficial **[validado — infra oficial do protocolo]**

- Lançado em preview em 2025-09-08 como "open catalog and API for discovering publicly available MCP servers" ([blog oficial](https://blog.modelcontextprotocol.io/posts/2025-09-08-mcp-registry-preview/)); serviço open-source community-driven ([repo](https://github.com/modelcontextprotocol/registry)); endpoint público `registry.modelcontextprotocol.io` ([Kong explainer](https://konghq.com/blog/learning-center/what-is-an-mcp-registry)). Publicação: auth GitHub, repo público, pacote em npm/PyPI, `server.json` conforme spec, namespace `io.github.<user>/*` ou namespace próprio com verificação DNS ([FAQ](https://blog.csdn.net/gitblog_00113/article/details/149016256)).
- **A lista curada morreu em favor do registry:** o repo `modelcontextprotocol/servers` **aposentou** as seções Official/Community do README — "server discovery now happens [no registry]" ([aviso de manutenção em PR](https://github.com/modelcontextprotocol/servers/issues/3674)).
- GitHub lançou seu próprio MCP Registry integrado (set/2025) ([GitHub Blog](https://github.blog/changelog/2025-09-16-github-mcp-registry-the-fastest-way-to-discover-ai-tools/)).

### 7.2 Registries de skills **[emergente — adoção rápida, sem padrão único de distribuição]**

- **tessl.io/registry:** registry de skills com **quality score, security scan (Snyk) e evals** por skill; instalação via `tessl install`; revisão via `tessl skill lint`/`review`; skill de descoberta (`find-skills` da vercel-labs) ensina o agente a **buscar e instalar skills quando o usuário pede algo fora do alcance** — descoberta mediada por uma skill ([tessl registry](https://tessl.io/registry/skills/github/vercel-labs/skills/find-skills/security), [tessl docs](https://docs.tessl.io/use/enhance-your-workflow-with-skills), [creating-skills](https://tessl.io/registry/tessl-master/tessl-master/1.0.5/files/docs/create/creating-skills.md)).
- **skills CLI (Vercel):** `npx skills add <owner/repo>` instala skills de qualquer repo GitHub, por projeto, sem instalação global; suporta múltiplos agentes (`-a kimi-code-cli`) ([Vercel docs](https://vercel.com/docs/agent-resources/skills), [guia](https://www.webreactiva.com/blog/skills-sh)).
- **OpenAI plugins:** skills distribuídas como "plugins" no universal plugin directory ChatGPT/Codex ([Codex docs](https://developers.openai.com/codex/skills)).
- **Awesome lists:** [awesome-agent-skills](https://github.com/royalpinto007/awesome-agent-skills) (curada, security-aware: "volume is not trust"), [awesome-claude-code-and-skills](https://github.com/GetBindu/awesome-claude-code-and-skills/blob/main/readme.md). Para CLIs agent-friendly especificamente: a clispec aponta **clime.sh e CLI-Anything Hub** como registries ([clispec.dev](https://clispec.dev/)).

### 7.3 Implicação para distribuição futura do nosso CLI `[inferência do pesquisador]`

1. **A description é o ranking signal.** Em todo registry (tessl quality score, find-skills, Codex implicit invocation), a descoberta automática depende da qualidade do `description` — o lint do contrato N2 deve tratar description como artefato de descoberta, não documentação.
2. **Trust signals passaram a ser machine-checked:** evals + security scan + "publication truth" (entry gerada de release asset real com SHA-256, [exemplo Assay no MCP Registry](https://github.com/modelcontextprotocol/registry/discussions/1130)). Nosso pipeline (contrato → CLI → artefatos gerados) é naturalmente compatível: os artefatos de descoberta são **derivados deterministicamente do contrato versionado**, verificável por hash.
3. **Canais concretos futuros:** package managers (npm/brew) para o binário + MCP Registry se expusermos superfície MCP (modelo gws: mesmo contrato, duas interfaces) + skills registry (tessl/skills.sh) para os SKILL.md das tarefas. Nenhum exige formato nosso — todos consomem artefatos que o pipeline já gera.

---

## Implicações para o N2 — candidatas a instrução normativa

Classificação: **[N]** = normativa já (validada ou convergência forte); **[E]** = validar em bancada / experimento do projeto.

### Documento de introspecção

1. **[N] Adotar o documento clispec v0.2 como formato base do `schema`**, validado contra `clispec.dev/schema/v0.2.json` e conferido com `clispec score` em CI (base: [clispec](https://clispec.dev/) — conformidade verificável, única do mercado).
2. **[N] Compilar o documento no binário em build time** (ou sidecar versionado), nunca resolver de fonte externa em runtime — o requisito sem-auth/sem-rede da clispec é estrutural, e a arquitetura runtime-fetch do gws é o contra-exemplo (§1.2).
3. **[N] Extensões via `additionalProperties` (permitidas oficialmente em todo nível):** por comando — `schema_version` do contrato (precedente `schemaVersion` Algolia), `output_schema` em JSON Schema (precedente wpx/MCP `outputSchema`), `risk` (classe N1), `examples[]` (§3.3), `workflow` (estados/gates da tarefa). Top-level: `contract_version`, `task_index` (tarefas disponíveis).
4. **[N] `schema <path>` filtra subárvore mantendo metadados top-level** (regra explícita da clispec — desenho exato para o budget da frente C: modelo nunca baixa a árvore inteira).

### Descrições geradas

5. **[N] Lint de description no contrato:** ≤1024 chars, gatilho/caso de uso front-loaded (hosts truncam: budget Codex 2%/8k chars, tool-search poda para `[d]`), uma frase propósito+constraints, "quando não usar" explícito (base: [agentskills spec](https://agentskills.io/specification), [Codex skills](https://developers.openai.com/codex/skills), [Arcade](https://www.arcade.dev/blog/mcp-tool-definitions-guide/), [OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling)).
6. **[N] Parâmetros com formato e exemplo na descrição; conjuntos fechados sempre `enum`** — causa primária medida de falha de tool call é ausência de orientação de formato ([Arcade, medido em 14 modelos](https://www.arcade.dev/blog/mcp-tool-definitions-guide/)).
7. **[E] Hash-pin das descriptions no log de trajetória** (defesa rug pull de graça: a descrição é gerada do contrato versionado; registrar o hash por execução custa nada e detecta drift contrato↔binário) (base: [understandingdata.com](https://understandingdata.com/posts/mcp-tool-poisoning/)).

### Exemplos

8. **[N] `examples[]` estruturado por comando** (2–3 exemplos: caso feliz + 1 caso de erro/correção), com `command` literal invocável, `intent` de 1 linha e opcionalmente `expect_error` — gerado dos slots/defaults e da taxonomia de erros do modelo N1 (base: eficácia de few-shot [LangChain](https://www.langchain.com/blog/few-shot-prompting-to-improve-tool-calling-performance) + precedentes tldr/gws/Anthropic §3; formato exato `[inferência do pesquisador]`).
9. **[E] Exemplos testados em CI:** os comandos literais de `examples[]` executam contra a bancada — fecha a classe de bug "exemplo no help não funciona" (precedente real: [kubernetes#87296](https://github.com/kubernetes/kubernetes/issues/87296)).

### Conhecimento packaged

10. **[N] Gerar SKILL.md por tarefa de negócio no formato agentskills.io** (frontmatter `name`/`description` válidos por `skills-ref`), corpo <500 linhas, progressive disclosure: detalhe fino em `references/` (base: [spec](https://agentskills.io/specification); precedente de geração: `gws generate-skills`).
11. **[N] Gerar CONTEXT.md (ou skill compartilhada) com 3–5 invariantes transversais**, imperativas e operacionalmente específicas (nomeiam flag/sintaxe), derivadas das classes de `risk` e gates do N2 — modelo das "Rules of Engagement" do gws (§4.3). Padrão skill-compartilhada + skills por tarefa que a referenciam (precedente `gws-shared`).
12. **[E] Comando `generate-skills` no CLI do N2** (regenera artefatos packaged a partir do contrato — precedente gws) vs. gerar só em build time; decidir na implementação.

### Posicionamento frente a geradores

13. **[N] Não mapear endpoint→comando 1:1 em nenhum artefato de descoberta** — a crítica ao 1:1 é consenso documentado (Anthropic, epicai, valdemird) e o Code Mode do Stainless é a admissão estrutural; nosso insumo (contrato de tarefa + grafo) é exatamente o que falta nos geradores (§5.3).
14. **[E] Export do documento de introspecção também como MCP `tools/list`** (mesma fonte de verdade, duas interfaces — precedente gws `mcp --services`) — avaliar quando o N3 definir se o CLI vira servidor.

### Distribuição

15. **[E] llms.txt: não gerar como canal de descoberta do CLI** (adoção de crawler marginal, 97% zero requests; o análogo CLI superior já existe: `schema` + SKILL.md); reconsiderar apenas como render trivial se o projeto publicar doc web (base: [Ahrefs via AI Growth Agent](https://aigrowthagent.co/articles/llms-txt-enterprise-strategy/), [ppc.land](https://ppc.land/llms-txt-adoption-rises-8-8x-but-97-of-files-get-zero-ai-requests/)).
16. **[E] Trilha de distribuição futura:** npm/brew (binário) + tessl/skills.sh (SKILL.md das tarefas) + MCP Registry (se houver superfície MCP); preparar desde já `server.json` e metadados de quality (evals, security scan) que os registries machine-checkam (§7).

---

## Apêndice — Índice de fontes

| # | Fonte | Tipo | Maturidade |
|---|---|---|---|
| 1 | [clispec.dev — The CLI Spec v0.2](https://clispec.dev/) (+ JSON Schema v0.2) | spec + scorer | emergente (base normativa adotável) |
| 2 | [Poehnelt — Rewrite Your CLI for AI Agents](https://justin.poehnelt.com/posts/rewrite-your-cli-for-ai-agents/) | post seminal | emergente, alta influência |
| 3 | [googleworkspace/cli — README](https://github.com/googleworkspace/cli), [CONTEXT.md](https://github.com/googleworkspace/cli/blob/main/CONTEXT.md), [AGENTS.md](https://github.com/googleworkspace/cli/blob/main/AGENTS.md), [gws-workflow/SKILL.md](https://github.com/googleworkspace/cli/blob/main/skills/gws-workflow/SKILL.md), [issue #849 (generate-skills)](https://github.com/googleworkspace/cli/issues/849) | implementação referência | validada |
| 4 | [Algolia — We rewrote the Algolia CLI](https://www.algolia.com/blog/engineering/we-rewrote-the-algolia-cli-for-ai-agents) | engenharia (empresa) | validada |
| 5 | [wordpress-cli (wpx)](https://github.com/osodevops/wordpress-cli) | implementação | emergente |
| 6 | [MCP spec — Tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) | spec formal | validada |
| 7 | [agentskills.io/specification](https://agentskills.io/specification) + [agentmux research report](https://github.com/agentmuxai/agentmux/blob/main/docs/specs/REPORT_ARMORY_BUNDLE_STANDARD_RESEARCH_2026_07_16.md) | padrão aberto | validada (padrão), emergente (governança) |
| 8 | [OpenAI Codex — skills docs](https://developers.openai.com/codex/skills) | doc oficial | validada |
| 9 | [Arcade — MCP tool definitions guide](https://www.arcade.dev/blog/mcp-tool-definitions-guide/) | engenharia com evals medidos | validada (empírica) |
| 10 | [Anthropic — Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) | guia oficial | validada |
| 11 | Tool poisoning: [arXiv 2604.05969](https://arxiv.org/pdf/2604.05969), [MCPTox arXiv 2508.14925](https://arxiv.org/html/2508.14925v1), [understandingdata.com](https://understandingdata.com/posts/mcp-tool-poisoning/), [mcpnote.com](https://mcpnote.com/posts/mcp-tool-poisoning-attack-vectors), [arXiv 2602.18764](https://www.arxiv.org/pdf/2602.18764) | papers + análises | validada |
| 12 | [tldr-pages/tldr](https://github.com/tldr-pages/tldr) + [greptile analysis](https://www.greptile.com/grepository/tldr) | prática consolidada | validada |
| 13 | [kubectl/cmd/templates (Examples)](https://pkg.go.dev/github.com/dweomer/kubernetes/pkg/kubectl/cmd/templates), [kubernetes#87296](https://github.com/kubernetes/kubernetes/issues/87296) | prática + issue | validada |
| 14 | Speakeasy: [optimizing OpenAPI for MCP](https://www.speakeasy.com/mcp/building-servers/optimizing-openapi), [docs MCP](https://www.speakeasy.com/docs/model-context-protocol), [CLI generation release](https://www.speakeasy.com/blog/release-cli-generation) | docs de produto | validada |
| 15 | Stainless: [docs MCP](https://www.stainless.com/docs/mcp/), [Manufact — shutdown/openapi-to-mcp](https://manufact.com/blog/openapi-to-mcp) | docs + migração | validada |
| 16 | Crítica 1:1: [epicai.pro](https://www.epicai.pro/why-the-model-context-protocol-does-not-work-hgsz5), [valdemird.com](https://valdemird.com/learn/agentic-systems/tools-and-mcp/) | posts técnicos | emergente (convergente com Anthropic) |
| 17 | llms.txt: [llmstxt.org](https://llmstxt.org/), [ppc.land](https://ppc.land/llms-txt-adoption-rises-8-8x-but-97-of-files-get-zero-ai-requests/), [Digiday](https://digiday.com/media/in-graphic-detail-ai-visibility-is-no-longer-about-referral-traffic/), [AI Growth Agent (Ahrefs)](https://aigrowthagent.co/articles/llms-txt-enterprise-strategy/), [Rankability](https://www.rankability.com/data/llms-txt-adoption/), [hacktheseo](https://hacktheseo.com/llms-txt-wordpress-setup/), [ART Digital](https://artdigitalmedia.co.uk/blog/how-to-optimize-website-for-ai-search), [SE Ranking](https://seranking.com/blog/llms-txt/) | estudos de adoção | validada (dados), emergente (padrão) |
| 18 | Registries: [MCP Registry preview](https://blog.modelcontextprotocol.io/posts/2025-09-08-mcp-registry-preview/), [registry repo](https://github.com/modelcontextprotocol/registry), [servers#3674 (lista aposentada)](https://github.com/modelcontextprotocol/servers/issues/3674), [GitHub MCP Registry](https://github.blog/changelog/2025-09-16-github-mcp-registry-the-fastest-way-to-discover-ai-tools/), [tessl registry](https://tessl.io/registry/skills/github/vercel-labs/skills/find-skills/security), [tessl docs](https://docs.tessl.io/use/enhance-your-workflow-with-skills), [Vercel skills](https://vercel.com/docs/agent-resources/skills), [awesome-agent-skills](https://github.com/royalpinto007/awesome-agent-skills), [Microsoft Agent Framework skills](https://learn.microsoft.com/en-us/agent-framework/agents/skills) | infra oficial + comunidade | validada (MCP), emergente (skills) |
| 19 | [LangChain — few-shot tool calling](https://www.langchain.com/blog/few-shot-prompting-to-improve-tool-calling-performance) | benchmark (via frente C) | validada |
| 20 | [OpenAI — function calling guide](https://developers.openai.com/api/docs/guides/function-calling) | doc oficial | validada |
| 21 | [opencode#33272 — tool-search prunes descriptions](https://github.com/anomalyco/opencode/issues/33272) | issue (evidência de truncamento host-side) | emergente |
| 22 | [Fern — generate CLI from OpenAPI](https://buildwithfern.com/post/generate-cli-from-openapi-spec), [TrueFoundry — OpenAPI→MCP](https://www.truefoundry.com/blog/openapi-to-mcp-server-conversion) | engenharia | validada |
| 23 | [higgsfield-ai/skills](https://github.com/higgsfield-ai/skills/blob/main/higgsfield-generate/SKILL.md), [skillbox generate-skill](https://github.com/AntJanus/skillbox/blob/main/skills/generate-skill/SKILL.md) | exemplos de skills reais | emergente |
