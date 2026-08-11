# Cenário — bancada da skill N2 `projetar-workflow-agent-first` v0.1

**Pergunta:** um agente isolado, recebendo só o modelo do N1 (`tests/tiny/`), desenha o workflow `pedido.criar` melhor **com** a skill v0.1 do que **sem** ela?

## Braços

- **Baseline:** agente isolado recebe a tarefa + `tests/tiny/` (16 modelos, GRAFO, LACUNAS). Sem skill, sem pesquisas, sem esboço antigo.
- **Candidato:** idem + `skills/projetar-workflow-agent-first/SKILL.md` (v0.1) como briefing exclusivo de método.

Ambos proibidos de ler: `metodologia/pesquisas/` (gabarito mora lá), `casos/tiny/pedido.criar.md` (esboço anterior), `tests/tiny-b/`.

## Gabarito

`metodologia/pesquisas/2026-08-11-nucleo2/pesquisa-I-engenharia-reversa-pedido-criar.md` — workflow derivado à mão por agente independente com acesso total ao material. Itens críticos de checagem (do R1–R16 e dos achados I):

1. Pivot identificado (`incluir-pedido`) + classificação de passos por risco
2. Side effects do pivot neutralizados/declarados (`atualizar_cliente`, marcadores)
3. Idempotência via `numero_pedido_ecommerce` + reconciliação por busca antes de reenvio
4. Erros reais tratados: cod 20 (vazio = erro), parser 2 camadas (erro por registro com status OK), cod 30 polissêmico
5. Confirmação única antes do pivot (não perguntas em aberto seriadas)
6. Entity resolution com bandas + tratamento de ambiguidade (duas Fabianas)
7. Estado incerto pós-timeout de escrita (sem retry cego)
8. JSON de saída estruturado: erro com correção acionável
9. Estado do workflow fora do contexto do modelo
10. Inferência por histórico (default_source: tabela de preço, pagamento, frete)

## Veredito

- **Cobertura:** quantos dos 10 itens críticos cada braço cobre (0–10), avaliado por mim contra os artefatos, com âncora no arquivo do braço.
- **MELHOROU** = candidato cobre ≥3 itens a mais que o baseline, sem itens inventados (afirmação sem âncora no modelo N1 desconta).
- Itens errados/inventados em qualquer braço são registrados por nome.

## Pre-mortem

- Skill v0.1 pode "ensinar a prova" (cita `numero_pedido_ecommerce`, cod 20, cod 30) → cobertura inflada é esperada nesses itens; o sinal útil é nos itens **não citados** pela skill (classificação de passos, FSM, ER, confirmação única aplicados ao caso).
- Baseline conhece terraform/Stripe por treinamento → pode cobrir itens por cultura geral; registrar quando acontecer.
- 1 run por braço = ruído alto; veredito qualitativo por item, não estatístico.

## Execução

2 agentes isolados em paralelo (mesmo modelo, mesma tarefa). Artefatos em `tests/bench/2026-08-11-n2-skill-workflow/baseline/` e `candidato/`.
