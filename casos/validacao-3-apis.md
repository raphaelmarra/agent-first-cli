# Validação da metodologia — 3 APIs reais (Etapa 0 aplicada)

> 2026-08-11. Swarm executou a Etapa 0 (inventário) em 3 APIs com perfis de matéria-prima distintos.
> Artefatos completos em `casos/banco-inter/`, `casos/tiny/`, `casos/mercado-livre/`.

## Resultado por caso

| | Banco Inter | Tiny (Olist) | Mercado Livre |
|---|---|---|---|
| Matéria-prima | 9 specs OpenAPI 3.0.3 baixáveis | v3: `swagger.json` público; v2: HTML GitBook | **sem spec oficial**; portal HTML custom |
| Endpoints inventariados | 112 ops / 73 paths / 8 domínios | 197 ops / 28 domínios (v3) | 103 ops (amostra de 12 páginas; API estimada 400–800) |
| Descoberta da spec | URL escondida — reversa do bundle JS do Docusaurus | Direta (`swagger/index.html` → `swagger.json`) | Não existe — nem comunidade (APIs.guru, Postman, GitHub) |
| Rota do pipeline | spec→parse→grafo (custo baixo) | v3: spec→grafo; v2: scraping→OASBuilder (~92 páginas) | scraping→OASBuilder (1–2 dias) |
| Ground truth | nenhum comunitário | olist-mcp (92 endpoints v2) — **a reverificar** | **MCP server oficial da Meli** (`mcp.mercadolibre.com/mcp`) |

## O que validou

1. **A taxonomia de 4 tipos cobre o espectro real** — os 3 casos caem em tipos diferentes e o pipeline tem rota pra cada um.
2. **Spec→parse→grafo é quase grátis quando a spec existe** (Inter e Tiny v3: inventário completo por script em minutos).
3. **A divergência entre fontes é o sinal mais valioso**: MCP de terceiros diz 168 tools vs 197 endpoints reais na spec — cópias defasam, fonte primária prevalece.

## O que a realidade corrigiu na metodologia

1. **"Spec baixável" não é binário.** Inter: spec existe mas a URL é invisível (descoberta por engenharia reversa do bundle JS). Tiny: `swagger.json` não linkado. → A Etapa 0 precisa de **heurísticas de descoberta de spec** (`/openapi.yaml`, `/swagger.json`, bundle JS, DevTools), não só "procurar link".
2. **Portais são híbridos**, não um dos 4 tipos: Inter = spec + guias críticos (mTLS, webhooks, sandbox) presos em SPA. A taxonomia vira **classificação por facetas**, não tipo único.
3. **SSR vs SPA muda o custo do scraping e falha em silêncio.** Meli BR é SSR completo; o global é shell vazio de 67KB — scraper cego "funciona" e retorna nada. → Probe obrigatório: a página tem conteúdo no HTML ou só shell?
4. **Checar superfície agent-first existente ANTES de assumir doc HTML como alvo.** Meli já tem MCP oficial. Se o alvo já expõe MCP/llms.txt, o framework documenta isso em vez de raspar. Novo primeiro passo da Etapa 0.
5. **Spec oficial ≠ documentação completa.** Nenhum dos 3 documenta rate limits de forma estruturada; webhooks e deprecações vivem fora da spec ou em lugar nenhum. "Tem spec" não dispensa o registro de lacunas.
6. **Ground truths comunitários apodrecem** (olist-mcp: 92 endpoints a confirmar; MCP de terceiros defasado). Sempre reconciliar contra fonte primária.
7. **URLs de doc morrem**: as `tiny.com.br/api-docs/api2-*` citadas no Núcleo 1 estão 404 — a doc v2 migrou para `api-docs.erp.olist.com`. Núcleo 1 precisa de correção factual pontual.

## Veredito

**Metodologia validada com 7 correções incorporadas** (documento do Núcleo 0 atualizado: `metodologia/nucleos/00-inventario.md`). Nenhuma correção invalida a estrutura — todas reforçam o princípio da Etapa 0: multi-fonte, probe antes de assumir, lacuna registrada em vez de inventada.
