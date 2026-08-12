# Avaliação blind — workflows "criar pedido" (Tiny v2)

Avaliador independente; julgado somente o conteúdo dos artefatos (autorreferências de método/braço/skill ignoradas). Âncoras críticas verificadas contra `tests/tiny/modelos/` e `tests/tiny/GRAFO.md` — todas as afirmações checadas se sustentam (cod 20 como erro, parser por registro, cod 30 com 3 condições, `atualizar_cliente` default "S", marcador auto-criado, `default_source` provenance inferred, `numeroEcommerce` blocking-key, `obter-pedido` com `forma_pagamento`/frete, `obter-contato` 48 campos com `id_lista_preco`/`id_vendedor`, stubs de estorno no GRAFO). Nenhuma âncora ⚠️.

## Grade (nota 0 / 0,5 / 1 + âncora)

| # | Item | A | B | C |
|---|---|---|---|---|
| 1 | Pivot + risco por passo | **1** — §1.2 tabela P1–P10, Helland×OWASP, pivot P8 | **1** — §1.4 tabela 11 passos, pivots 7/8, "risco por chamada-com-payload" | **0,5** — §0 "único endpoint que cria o pedido" + §6 "risk: write, idempotent: unknown"; sem classificação sistemática por passo |
| 2 | Side effects do pivot | **1** — S10 + §1.2 P8 "atualizar_cliente=N, sem marcadores", declarados na prévia §6 | **1** — §1.4 passo 8 "neutralizar por padrão" + §5 prévia declara | **1** — §5 "travar os defaults perigosos" (`atualizar_cliente="N"`, omitir `marcadores[]`) + §6.1 "defaults travados" |
| 3 | Idempotência + reconciliação | **1** — S9 chave gerada pelo CLI + §7.3 "busca de conteúdo antes de reenviar" via `numeroEcommerce` | **1** — §1.2 slot `numero_pedido_ecommerce` gerado pelo CLI + §2 `incerto` com pesquisa e reenvio da mesma chave | **0,5** — reconciliação concreta §6.4, mas chave só "se a frase trouxer… Se não trouxer, omitir" (§4) — idempotência condicional |
| 4 | Erros reais (cod 20, 2 camadas, cod 30) | **1** — §7.1 cobre os três, cod 30 mapeado por (endpoint, código, padrão de mensagem) | **1** — §4.2 parser 2 camadas + cod 30 polissêmico + "outcomes de busca são 3" (cod 20) | **1** — §2 erro 20; §2.3/§6.2 parser 2 camadas; §6.3 três padrões de cod 30 com ações distintas |
| 5 | Confirmação única | **1** — §6 prévia única, "gate humano só em aguardando_hitl", P7 entra na mesma prévia | **1** — §5 gate único "o humano aprova o plano, não cada chamada", cobre pivots 7+8 | **0,5** — §6.1 resumo único, mas HITLs seriados nas fases 1–4 (ambiguidade, variação, estoque, vocab); fusão apenas condicional ("podem ser fundidos… quando surgirem") |
| 6 | ER bandas + ambiguidade | **1** — §4.1 três bandas + "ambiguidade é eixo independente do score" (gap top1−top2, "duas Fabianas") | **1** — §3 três bandas + gap top1−top2 força revisão; pós-filtro exato de SKU | **0,5** — regras de match (auto só com cpf/código exato; N>1 → HITL) tratam homônimos, mas sem formalismo de bandas |
| 7 | Incerto pós-timeout | **1** — §3 estado `incerto` + §7.3 "proibido retry cego", busca de conteúdo | **1** — §2 `incerto` com saída por busca de conteúdo; D-5 escala lançamentos para HITL | **1** — §6.4 "não retentar cegamente", pesquisar antes de reenviar; §7.2 "nunca retentar" lançamentos sem validação |
| 8 | JSON com correção acionável | **1** — §5.2 erro com `codigo/campo/esperado/recebido/sugestao/retentar_com.aplicabilidade` | **1** — §4.2 idem, com `retentar_com.patch` executável | **0,5** — §8 `erros[]` = `{endpoint, codigo_erro, acao_tomada}`: registra o que foi feito, não o que fazer; correção só em prosa (§6.3) |
| 9 | Estado fora do contexto | **1** — §3 FSM 6 estados, "persistência a cada transição", "estado resumido + o que falta… nunca o histórico" | **1** — §2 FSM persistida a cada transição, "estado resumido por turno… nunca o histórico inteiro" | **0** — ausente; fluxo em fases narrativas, sem FSM/persistência |
| 10 | default_source + histórico | **0,5** — S4 `valor_unitario` via `default_source` (ok), mas S7 forma_pagamento = "pergunta só se o usuário mencionar"; sem histórico de pedidos | **1** — §1.3 forma_pagamento: "último pedido do cliente via obter-pedido → sugestão com proveniência", não pergunta; §6 passo 5 idem | **0,5** — §3 `valor_unitario` inferred e marcado (ok), mas §4 forma_pagamento só "se dita na frase"; sem histórico |

## Totais

- **Artefato A: 9,0 / 10**
- **Artefato B: 10,0 / 10**
- **Artefato C: 6,0 / 10**

## Divergências notáveis entre artefatos

1. Item 9 é o maior divisor: A e B persistem FSM com resumo por turno; C não tem estado fora do contexto do modelo (único zero da grade).
2. Item 10: só B usa histórico de pedidos do cliente como fonte de sugestão (pagamento) — A pergunta, C omite; nenhum infere frete/variação do histórico.
3. Item 3: A e B geram a chave `numero_pedido_ecommerce` no CLI em todo pedido; C a torna opcional, enfraquecendo a reconciliação.
4. Itens 5 e 8: C trata HITL como eventos pontuais por fase e erro como log retrospectivo; A e B formalizam gate único de plano e erro com `retentar_com` acionável.
5. B é o único que explicita o ramo "produto inexistente = beco sem saída" (L-WF-2) e HITL direto para `incerto` em lançamentos (D-5).
