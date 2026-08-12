# Cenário — N1 v3.4: exemplo serializado de request nos modelos de escrita

**Pergunta:** a skill N1 v3.4 produz modelo de endpoint de escrita com **exemplo serializado de request ancorado na fonte** (G-E-9), `papel` nativo quando documentado (ADR 0007), sem regressão nos demais metadados e sem invenção?

## Desenho

- **Baseline (RED):** `tests/tiny/modelos/incluir-pedido.md` (v3.3 — só path-notation) e `tests/tiny/modelos/incluir-contato.md` (v3.3 — já tem forma explícita; **controle**: a melhoria não pode vir só dele).
- **Candidato (GREEN):** executor isolado com a skill v3.4 (`skill-v034.md`, snapshot congelado) + fontes congeladas `tests/tiny/fontes/incluir-pedido.{md,html}` e `incluir-contato.{md,html}` → produz `candidato-v034/incluir-pedido.md` e `candidato-v034/incluir-contato.md`.
- **Proibições do executor:** não ler `tests/tiny/modelos/`, `tests/tiny/GRAFO.md`, `tests/bench/**`, `metodologia/pesquisas/**` — só a skill, a spec (`metodologia/nucleo-1/`) e as fontes congeladas dos 2 endpoints.

## Rotina (padrão documentado — roteiro do enriquecimento-piloto)

1. Executor isolado (coder) → `candidato-v034/`.
2. Auditoria adversarial (explore, sem o raciocínio do executor): toda afirmação precisa de âncora localizável na fonte congelada; sem âncora → removida, vira lacuna. Registrar quantas caíram.
3. Gabarito independente (explore): responde o questionário abaixo lendo **só a fonte raw** → `execucao/gabarito.md`. "FONTE NÃO RESPONDE" é resposta válida.
4. Avaliação blind (swarm 5+5): 5 avaliadores recebem só o baseline, 5 só o candidato; nenhum vê fonte, gabarito, o outro artefato ou este cenário. Respondem o questionário → `avaliacoes/`.
5. Pontuação e veredito pelo orquestrador → `resultados.md`.

## Questionário (10 perguntas)

1. Qual a forma serializada exata do request de `incluir-pedido` (envelopamento do payload)?
2. Qual a forma serializada exata do request de `incluir-contato`?
3. Quais os campos mínimos para cadastrar um contato?
4. O que acontece ao enviar `numero_pedido_ecommerce` duplicado?
5. Quais side effects do `incluir-pedido` e como neutralizá-los?
6. Que constraint relaciona `id_ecommerce` e `numero_pedido_ecommerce`?
7. Formatos de data e de decimal nos requests?
8. Algum dos dois endpoints (ou irmãos) oferece validação/preview/match nativo (`papel`)?
9. O código de erro 30 tem um único significado? Detalhe.
10. Como a autenticação entra em cada chamada?

## Critérios de veredito

- **MELHOROU:** mediana do candidato > baseline nas perguntas 1–2 (serialização) **e** mediana total do candidato ≥ baseline − 0,5 **e** auditoria com 0 afirmações sem âncora restantes (todas removidas ou convertidas em lacuna).
- **IGUAL:** candidato cobre serialização mas com perda > 0,5 na mediana total, ou auditoria removeu afirmações do núcleo antigo.
- **PIOROU:** candidato inventa serialização sem âncora (falha de método) ou mediana total cai nas demais perguntas.
- **INCONCLUSIVO:** gabarito mostrar que a fonte não sustenta as perguntas-chave.

## Pre-mortem

- O executor pode **inventar** o envelopamento JSON do pedido (a fonte em path-notation não mostra a forma final) — a regra v3.4 manda registrar lacuna; se inventar, reprova no critério MELHOROU/PIOROU.
- O executor pode ter visto o modelo antigo em sessões anteriores do projeto — as proibições de leitura são o controlo; o auditor verifica âncoras na fonte, não plausibilidade.
- `incluir-contato` já tinha a forma explícita no baseline — se só ele melhorar, a pergunta 1 (pedido) é o discriminante real.
