---
name: modelar-api-agent-first
description: Use quando precisar transformar documentação raw de uma API (spec, HTML, portal) em um modelo máquina-legível para agentes — inventário, grafo de dependências, metadados por campo/endpoint — ou quando o usuário disser "levanta essa API", "modela essa API", "executa o Núcleo 1"
---

# Modelar API agent-first (Núcleo 1)

## Overview

Transformar documentação raw de API em um **modelo da API**: inventário reconciliado + grafo de dependências + metadados enriquecidos por campo/endpoint, tudo com proveniência. O modelo é o que permite a um agente *operar* a API como tarefa de negócio depois.

**Referência normativa (ler antes de executar):** `metodologia/nucleo-1/etapa-0-inventario.md` e `metodologia/nucleo-1/etapa-1-grafo-dependencias.md` (v3.1+). A spec manda; esta skill é o roteiro operacional.

## Regras inegociáveis

- **Lacuna se registra, nunca se inventa.** A fonte não diz → `lacunas`, com o que falta. Suposição sem evidência reprova o trabalho inteiro.
- **Toda afirmação tem proveniência:** `documented` (com citação localizável na fonte), `inferred` (com evidência, estável em ≥3 rodadas) ou `validated` (execução real).
- **Fonte primária prevalece.** Spec oficial > catálogo comunitário > scraping > tráfego. Divergência entre fontes é dado (zombie/shadow), não ruído.
- **Markdown de domínio é render.** Edita-se o YAML, re-renderiza.

## Roteiro

### 1. Inventário (Etapa 0)

1. Checar superfície agent-first existente (MCP oficial, llms.txt, spec indexada) — não raspar o que já está servido.
2. Probes nas fontes (spec baixável? SSR ou shell SPA? login?) — **probe antes de assumir**; scraper cego falha em silêncio.
3. Reconciliar fontes em inventário único: todo endpoint com `id` estável, `method`, `path`, `domain`, `x-source`, `x-confidence`.
4. Registrar lacunas de inventário (rate limits, webhooks, deprecações, exemplos).

### 2. Grafo de dependências (Etapa 1, 4 passadas de custo crescente)

Cada passada só processa pares **não resolvidos** pelas anteriores:

1. **Estrutural:** `$ref` compartilhado (0.95) + match exato nome+tipo (0.85).
2. **Naming:** sufixos `Id`/`_id`, path template ↔ campo, singular/plural (0.7).
3. **Embeddings:** similaridade ≥0.7, top-3 por operação (0.6).
4. **LLM na prosa:** notas de rodapé — única fonte de `writes` e acoplamentos (0.5). **Obrigatória para todo endpoint de escrita**, mesmo com arestas suficientes: side effects não aparecem em campos.

Arestas com `confidence < 1` → entrada automática em lacunas até validação dinâmica.

### 3. Metadados enriquecidos (Etapa 1, v3)

Por **campo**: `type`, `required`, `vocab` (enum fechado com valores | livre com formato), `slot` (informable | requestable), `match_role` (blocking-key | match-evidence | none), `default_source` (de qual endpoint/campo o valor se infere em vez de perguntar).

Por **endpoint**: `semantics` (when_to_use, when_not_to_use, side_effects), `risk` (read | write | destructive), `idempotent` (true|false|unknown), `auth`, `errors` (status → condição → ação corretiva), `constraints` (IDL: Requires | OnlyOne | AllOrNone | ZeroOrOne | relational), `examples` (reais da fonte, nunca placeholders).

### 4. QA obrigatório (v3.1)

- **Checklist enforced:** endpoint de escrita sem `risk`/`semantics`/`errors`/`constraints` (preenchido **ou** lacuna) = falha de lint.
- **Estabilidade:** extração LLM roda ≥3×; só o estável entra como `inferred`; divergente → lacuna.
- **Auditoria adversarial:** segundo agente, sem o raciocínio do primeiro, verifica que toda `evidence` é localizável na fonte. O que não se localiza sai e vira lacuna.
- **Amostragem:** ~10% dos endpoints (mín. 3) re-lidos contra a fonte.

## Erros comuns

- **Responder o que a doc não diz** — a pergunta certa produz lacuna, não resposta criativa.
- **Pular a prosa** — no piloto, as 3 descobertas mais importantes (escrita fantasma em cliente, criação implícita de marcador/intermediador, acoplamento id_ecommerce) estavam só nas notas de rodapé.
- **Confiar em catálogo comunitário sem reconciliar** — apodrece; ground truth é a fonte primária ou o tráfego.
- **Placeholder em exemplo** — exemplo inventado ensina errado; só vale exemplo real da fonte.

## Saída

`odg.yaml` (fonte única) + docs de domínio renderizados + lacunas registradas + métricas (% completude, arestas por passada, % pares na fila LLM).
