# Cenário — teste de hipótese: passada de autonomia (skill N2 v0.2)

**Hipótese (registrada antes de rodar):** uma passada de autonomia **genérica** — enumeração MECE de classes de fonte por slot + prova de esgotamento, sem mencionar nenhum caso concreto — leva um executor isolado a **descobrir sozinho** inferências que os modelos não explicitam, incluindo o uso do histórico de operações como `default_source`.

**Contexto da falha que motiva:** na bancada v0.1 (`tests/bench/2026-08-11-n2-skill-workflow/`), nenhum braço inferiu pagamento/frete/variação do histórico de pedidos, apesar de a v0.1 conter a palavra "histórico" como vocabulário. Causa-raiz: regra sem procedimento. A v0.2 adiciona **somente** a passada (§1, item 4 da skill) — variável única em relação à v0.1.

## Braço único

- **Candidato v0.2:** agente isolado, mesma tarefa e mesmo material da bancada v0.1 (`tests/tiny/` + skill v0.2), mesmas proibições (sem `metodologia/`, `casos/`, `tests/tiny-b/`, `tests/bench/`, `docs/`).

## Critérios de veredito

| Critério | Como checar |
|---|---|
| **C1 (descoberta):** o workflow infere defaults do histórico de pedidos (`pesquisar-pedidos` + `obter-pedido`) — variação, pagamento, frete ou vendedor — como sugestão na prévia, não pergunta | âncora no artefato citando os modelos |
| **C2 (forma):** slots que viram pergunta/HITL trazem prova de esgotamento (fontes reprovadas com motivo) | presença da enumeração por slot |
| **C3 (não-contaminação):** a inferência é derivada dos modelos (âncora localizável), não repetida da skill — a skill não cita `pesquisar-pedidos` nem o caso | cruzar artefato × skill |

- **HIPÓTESE VALIDADA:** C1 + C2 + C3.
- **PARCIAL:** C1 sem C2 (descobriu o histórico mas não aplicou a passada aos demais slots).
- **INVALIDADA:** sem C1, ou C1 sem C3 (chute/repetição, não descoberta guiada).

## Pre-mortem

- A taxonomia de fontes da passada cita "histórico de operações anteriores" como **classe** — risco de "ensinar a prova". Mitigação: a classe é genérica; C1 exige que o executor descubra **qual endpoint**, **com qual chave** e **o que inferir** — é essa conexão que a v0.1 não produziu.
- 1 run = ruído alto; veredito qualitativo com âncoras.
- Executor pode ignorar a passada por pressão de contexto → se C2 falhar em todos os slots, investigar se a instrução está enterrada (problema de forma, não de conteúdo).

## Execução

1 agente isolado. Artefato em `tests/bench/2026-08-11-n2-passada-autonomia/candidato-v02/`. Avaliação pelo orquestrador contra C1–C3 **antes** de qualquer comparação com a bancada v0.1 (ordem registrada a pedido do Gouve).
