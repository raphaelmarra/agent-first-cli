# Resultados — bancada da skill N2 `projetar-workflow-agent-first` v0.1

**Executado:** 2026-08-11, 2 agentes isolados em paralelo (mesmo modelo, mesma tarefa, mesmo material). Cenário commitado antes da execução (`cenario.md`, commit `6728293`).

## Cobertura dos 10 itens críticos (0 / 0,5 / 1)

| # | Item crítico | Baseline | Candidato |
|---|---|---|---|
| 1 | Pivot identificado + classificação de passos por risco | 0,5 — pivot e writes tratados por risco, sem classificação formal por passo | 1 — tabela Helland × OWASP P1–P10, pivot + pivot secundário |
| 2 | Side effects do pivot neutralizados/declarados | 1 — `atualizar_cliente="N"`, sem marcadores, declarado na confirmação | 1 — idem, com declaração na prévia |
| 3 | Idempotência via `numero_pedido_ecommerce` + reconciliação | 1 — dedupe + pesquisar-antes-de-reenviar | 1 — chave gerada pelo CLI + busca de conteúdo |
| 4 | Erros reais (cod 20, parser 2 camadas, cod 30 polissêmico) | 1 — os três tratados (sem nomear o conceito) | 1 — os três tratados e formalizados |
| 5 | Confirmação única antes do pivot | 1 — seção própria (marcada SEM EVIDÊNCIA: veio de cultura geral, não dos modelos) | 1 — prévia de 200–400 tokens com exemplo preenchido |
| 6 | ER com bandas + ambiguidade (duas Fabianas) | 0,5 — regras de match (auto só com código/CPF exato), sem banda rejeita nem eixo de ambiguidade | 1 — 3 bandas + gap top1−top2 + payload de revisão + 3 disposições |
| 7 | Estado incerto pós-timeout (sem retry cego) | 1 — política correta sem formalismo de estado | 1 — estado `incerto` com procedimento |
| 8 | JSON de saída com correção acionável | 0,5 — JSON de relatório com `acao_tomada`, sem formato operacional de erro | 1 — 2 canais + `retentar_com` + `warnings[]` + `next_steps[]` |
| 9 | Estado do workflow fora do contexto do modelo | 0 — não tratado | 1 — FSM persistida, modelo recebe resumo por turno |
| 10 | Inferência por default_source | 0,5 — infere do cadastro (lista, vendedor, preço), não do histórico de pedidos | 0,5 — idem |
| | **Total** | **7,0** | **9,5** |

## Veredito: INCONCLUSIVO

Δ +2,5 < +3 (threshold commitado no cenario). O formal reprova; a leitura honesta é mais útil que o número:

- **Onde o baseline empatou (itens 2, 3, 4, 5, 7):** o modelo do N1 carrega tanto conteúdo (side_effects, errors documentados, unicidade evidenciada) que um agente forte sem método já extrai o essencial. Confirma o postmortem 0001 em escala maior: **em caso único, LLM forte sem skill documenta bem**.
- **Onde a skill ganhou (1, 6, 8, 9):** exatamente os itens **arquiteturais** — classificação formal de risco, FSM com estado `incerto`, formato operacional de erro, ER formal. É o que vira consistência em 300 endpoints, não o que aparece em 1.
- **Pre-mortem confirmado:** o baseline cobriu confirmação única e política de retry por cultura geral de treinamento (ele mesmo marcou SEM EVIDÊNCIA nos dois). Os itens que a skill "ensinou a prova" (2, 3, 4) empataram, como previsto.

## Achados para a v0.2 da skill

1. **A skill não é auto-contida:** §Overview manda ler `metodologia/pesquisas/2026-08-11-nucleo2/` — o executor isolado não pode (registrou como L-WF-0). v0.2: inline o núcleo normativo ou declarar a leitura externa como opcional.
2. **Nenhum braço inferiu de histórico de pedidos** (pagamento/frete via `pesquisar-pedidos` por cliente — a visão original do Gouve). Os modelos N1 sustentam? Verificar: se sim, a skill deve instruir explicitamente "histórico de pedidos como default_source" (faltou nos dois).
3. **Convergência dos dois braços nas decisões de risco** (atualizar_cliente=N, lancamentos fora do default, dedupe) — evidência de que essas decisões são deriváveis do modelo N1 puro; a skill pode citá-las como exemplos sem custo de "ensinar a prova" na próxima bancada, desde que mude o caso de teste.
4. Candidato produziu artefato mais auditável (tabela de passos, mapa de erros com âncora, rastreabilidade dos 16 endpoints, decisões D1–D7 marcadas) — métrica de processo que o veredito por cobertura não captura.

## Artefatos

- `baseline/workflow-pedido-criar.md` (313 linhas, 10 decisões SEM EVIDÊNCIA marcadas)
- `candidato/workflow-pedido-criar.md` (346 linhas, decisões D1–D7 + lacunas L-WF-0 a L-WF-9)
