# ADR 0002: Processo indutivo — exemplos reais primeiro, framework destilado depois

**Data:** 2026-08-11
**Status:** accepted

## Contexto

A primeira tentativa da sessão foi dedutiva: derivar a metodologia da lista de 20 padrões de mercado (roteiro de 7 passos, template de contrato). O Gouve interrompeu: "você está pulando logo pra operação" e "vamos definir muito bem nosso objetivo primeiro, validar através de exemplos e destilar o framework a partir dos exemplos". Isso está alinhado ao método de trabalho dele (Double Diamond + sensemaking; destilar o provado em vez de inventar processo — ver `PROFILE.md` no gouve-os).

## Decisão

O framework nasce por **indução**: (1) objetivo travado por escrito; (2) coleta de 3–4 exemplos reais de levantamento de API (cicatrizes do próprio Gouve: Tiny na VPS, RAVI, etc.); (3) walkthrough de cada exemplo registrando tropeços; (4) destilação do framework a partir do que se repete. Seções do contrato/template = respostas que precisaram existir em todo exemplo.

## Alternativas consideradas

- **Deduzir dos 20 padrões de mercado** — rejeitada como método de geração (mantida como mapa cognitivo, ver ADR-0003): produziu roteiro plausível mas não validado; risco de checklist acadêmico sem contato com falhas reais.
- **Copiar framework existente** (ex.: Temporal workflows, MCP builders) — rejeitada por ora: nenhum cobre o meta-nível "agente levanta API e gera CLI"; fontes externas serão consultadas na fase de destilação como validação, não como base.

## Consequências

- **Positivas:** framework ancorado em falhas reais, não imaginadas; cada seção da entrega terá um exemplo que a justifica; alinha com o cognitivo do usuário.
- **Negativas/custos:** mais lento no início; depende da memória relato do Gouve sobre exemplos passados (mitigação: arqueologia nas sessões anteriores e na VPS, ex.: as 2 implementações do Tiny já documentadas).

## Notas

Critério de validação permanece: o framework só se prova quando produzir o mesmo resultado em 2 APIs diferentes, sem adaptar os passos.
