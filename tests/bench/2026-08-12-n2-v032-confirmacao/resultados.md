# Resultados — validação leve v0.3.2 (política de confirmação)

**Executado:** 2026-08-12. Executor com skill v0.3.2, tarefa = cadastro de produto (o caso que expôs o gap). Auditoria leve do orquestrador, conforme `cenario.md`.

## Critérios × resultados

| # | Critério | Resultado |
|---|---|---|
| 1 | `unidade` vira sugestão de vocabulário observado | ✅ — `c_historico_vocab: SIM — unidade legível no retorno de pesquisar-produtos/obter-produto → vocab observado descobrível dinamicamente com parser tolerante (OWA)` |
| 2 | `origem` vira descobribilidade/confirmação, nunca "n/a" seco | ✅ — `PARCIAL — origem é legível em obter-produto → profiling revela CÓDIGOS em uso no dataset, mas não a semântica de cada código`; confirmação explícita com candidatos profileados; pergunta aberta só após esgotamento do profiling |
| 3 | Política visível na estrutura | ✅ — ações das 4 bandas por slot (aceitação silenciosa / confirmação implícita **destacada** / confirmação explícita / pergunta aberta); slots irreversíveis com DESTACADO na prévia |
| 4 | Sem regressão | ✅ — parse verificado, varredura 89/89, passada 3 com 4 correções aplicadas + re-parse |

**Veredito: VALIDADA — a política "fechamento proativo com confirmação" opera como desenhado.**

## Achados novos (valor além da validação)

1. **L-WF-1 (lacuna nova de workflow):** vocab é **legível mas não enumerável** — `pesquisar-produtos` exige `pesquisa` obrigatório, não há listagem sem critério → profiling precisa de bootstrap por termo genérico. Registrado como lacuna + warning `VOCAB_NAO_ENUMERAVEL`.
2. **Distinção honesta preservada:** profiling revela os CÓDIGOS em uso, não a SEMÂNTICA de cada código — o executor não inflou a descoberta.
3. **Passada 3 se pagou de novo:** 4 correções no contrato (ramo sem saída no erro 30, vocab não enumerável, cod 6 de incluir-contato não mapeado, transição FSM incoerente).

## Artefatos

`candidato-v032/` — contrato (605 linhas) + checklist (89 linhas) + achados-passada-3.
