# Plano de estudo e pesquisa — Núcleo 2 (swarm por ondas)

**Princípio:** cada onda = um swarm de frentes independentes. Cada frente = 1 agente isolado, 1 documento de saída em `metodologia/pesquisas/`, fontes citadas com URL, inferências marcadas `[inferência do pesquisador]`. Toda onda termina em **triagem**: o que vira instrução normativa na spec, o que vira item de bancada, o que é descartado. Segue o passo 1 do `ciclo-aperfeicoamento.md`.

## Onda 1 — Landscape (CONCLUÍDA, commit `104ae53`)

| Frente | Pergunta central | Entrega |
|---|---|---|
| A | O que é um CLI agent-first (estrutura) | `2026-08-11-nucleo2/pesquisa-A-cli-agent-first-estrutura.md` |
| B | Como fazer workflow seguro e à prova de falhas | `pesquisa-B-metodologias-workflow.md` |
| C | O que o consumidor ~0.8B impõe | `pesquisa-C-llm-pequeno-consumidor.md` |

Saldo: 46 candidatas a instrução normativa; inferências carregadas a validar (confirmação única, budgets numéricos).

## Onda 2 — Aprofundamento dirigido (5 frentes)

Gatilho: lacunas e inferências da Onda 1. Cada frente aprofunda onde a paisagem ficou rasa.

| Frente | Pergunta central | Por que existe |
|---|---|---|
| D — Envelope de erro e recuperação | Formato exato do erro em 2 canais + correção embutida (`retentar_com`): o que maximiza recuperação de um SLM? | A disse "2 canais"; C disse "SLM não se autocorrige". Falta o formato concreto. |
| E — Calibração de ER e HITL | Como calibrar thresholds de match com amostra pequena? Como apresentar evidência ao humano? A "confirmação única" tem respaldo ou é invenção nossa? | Inferência mais carregada da Onda 1. Decide o coração do desenho. |
| F — Arazzo como export | A spec Arazzo cobre o que precisamos? Onde falta (HITL, retry, compensação)? Como estender sem quebrar compatibilidade? | ADR 0004 commitou Arazzo como export sem nunca ter lido a spec a fundo. |
| G — Trajetória para fine-tuning | Formato exato do log JSONL (ReAct, observation masking, filtro por sucesso) que o CLI emite desde o dia 1 | O log é o dado de treino do 0.8B futuro. Errar o formato agora = relogar tudo depois. |
| H — Descobribilidade | Como gerar introspecção (comando `schema`, `--examples`, SKILL packaged) a partir do contrato da tarefa, automaticamente? | A apontou introspecção em runtime como padrão; falta o COMO gerar do nosso modelo. |

## Onda 3 — Engenharia reversa do caso + bancada (2 frentes, pouco web, muito material local)

Gatilho: a terceira perna do ciclo ("engenharia reversa do caso") — ainda não feita para o N2.

| Frente | Pergunta central | Insumo |
|---|---|---|
| I — `pedido.criar` derivado do modelo | Pegar os 16 modelos + GRAFO de `tests/tiny/` e derivar o workflow na mão: onde é o pivot? quais slots, bandas de ER, estados incertos? Que requisitos concretos isso impõe à spec? | `tests/tiny/` (local) + frente B |
| J — Desenho da bancada 0.8B | Quais modelos candidatos (Qwen2.5-0.5B/1.5B, xLAM-1B, TinyLlama)? Quais métricas (taxa de parse, task success, recuperação pós-erro)? Verificar BFCL V4. Produz `cenario.md` pronto para commitar | frente C + web (benchmarks) |

## Regras de execução de cada onda

1. Frentes lançadas em paralelo (AgentSwarm), 1 agente por frente, contexto zero — cada prompt carrega o que o agente precisa.
2. Leitura obrigatória do material das ondas anteriores antes de pesquisar (não re-pesquisar o já respondido).
3. Documento por frente com seção "Implicações para o N2" (candidatas normativas).
4. Triagem ao fechar a onda: normativa → spec; incerta → bancada; inválida → descarte registrado.
5. Nenhuma onda nova começa sem a triagem da anterior.

## Saída do plano

Ondas 1–3 concluídas → **spec v1 do N2** (`metodologia/nucleo-2/`), com cada instrução rastreável a uma fonte ou a um item de bancada. Depois: skill executável do N2 → bancada com executor isolado (cenário da frente J) → veredito. É o ciclo-aperfeicoamento inteiro, agora para o N2.
