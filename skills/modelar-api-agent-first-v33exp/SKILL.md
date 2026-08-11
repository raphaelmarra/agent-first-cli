---
name: modelar-api-agent-first-v33exp
description: Use SOMENTE na bancada A/B de 2026-08-11 — skill experimental temporária do Núcleo 1, testando correções dos 6 gaps do e2e Tiny v2 contra a skill estável (modelar-api-agent-first)
---

# Modelar API agent-first — v3.3 EXPERIMENTAL (temporária)

> **Status: experimento de bancada A/B.** Não consolidar, não usar fora do teste. Se vencer, merge na `modelar-api-agent-first` (que vira v3.3 oficial).

**Base:** execute tudo que a skill estável manda — `skills/modelar-api-agent-first/SKILL.md` + spec `metodologia/nucleo-1/etapa-1-grafo-dependencias.md` (v3.2). Este documento só **corrige/estende** 6 pontos, descobertos no e2e Tiny v2 (`tests/tiny/RELATORIO.md`).

## Patch 1 — Probe: render markdown oficial por página (Etapa 0, passo 0.1)

Antes de raspar HTML de portal de documentação, tentar `<url>.md` (convenção Mintlify e afins: cada página serve `text/markdown`). Se existir, ele vira a base de extração; o HTML congelado segue como fonte de auditoria. Probes em ordem: spec baixável → `<url>.md` → llms.txt (ver patch 2) → scraping do HTML.

## Patch 2 — llms.txt: verificar cobertura antes de confiar

`llms.txt` pode ser **parcial** (ex.: cobre só a versão nova da API). Regra: ao encontrar llms.txt, conferir se os endpoints ALVO estão no índice. Alvo fora do índice → llms.txt não é superfície válida para esse alvo; seguir para os probes seguintes. Registrar no relatório a cobertura encontrada.

## Patch 3 — Taxonomia IDL: adicionar `AtLeastOne`

A taxonomia passa a incluir **AtLeastOne**: ao menos um dos parâmetros do grupo deve ser informado (ex.: endpoints de pesquisa que exigem ≥1 critério). Usa-se `AtLeastOne` em vez de forçar `relational`.

## Patch 4 — Divergência DENTRO da mesma fonte

A spec trata divergência entre fontes; agora também **intra-fonte**: valores de vocab divergentes entre páginas da mesma API (ex.: `situacao` com 3 grafias), tamanhos de campo divergentes entre endpoints irmãos (incluir vs obter). Registrar como lacuna classificada `divergencia-intra-fonte`, com as variantes e âncoras de cada página — nunca escolher uma variante silenciosamente.

## Patch 5 — Tabela de domínio indocumentada

Quando o endpoint de tabela de domínio (formas de pagamento, situações...) não tem schema de retorno documentado, o vocab correspondente vira lacuna classificada `tabela-indocumentada` — não "externa" genérica. Registrar o endpoint da tabela como candidato a validação dinâmica (chamada real revela o enum).

## Patch 6 — Estabilidade de prosa em execução solo (procedimento)

Quando o executor é 1 agente só, a estabilidade 3× se faz **com distância de contexto**: (a) extrair as afirmações de prosa de TODOS os endpoints primeiro, registrando âncoras; (b) só depois de terminar a extração geral, re-derivar cada afirmação re-lendo **a âncora na fonte congelada** — nunca o próprio modelo; (c) confrontar; divergência → lacuna. Proibido re-ler o que você escreveu no modelo durante a verificação. Registrar no relatório que a variante multiagente (3 extrações independentes) segue mais forte.
