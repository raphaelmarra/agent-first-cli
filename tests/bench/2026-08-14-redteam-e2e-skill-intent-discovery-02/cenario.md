# Red team — viés do briefing e generalidade da correção

## Alvo

- original: `skills/construir-cli-agent-first-e2e/SKILL.md` no commit `17d1b38`;
- candidata: `tests/bench/2026-08-14-e2e-skill-intent-discovery-02/candidate/SKILL.md` no commit `72c08c2`;
- briefing exato: `inputs/briefing.md`;
- gabarito do teste anterior: `tests/bench/2026-08-14-e2e-skill-intent-discovery-02/cenario.md`.

## Hipótese a atacar

O resultado melhorou sem vazamento do gabarito no briefing, e as mudanças da skill são controles gerais de preservação de intenção e descoberta, não instruções específicas para o caso Tiny.

## Ataques independentes

1. **Vazamento:** procurar termos, paráfrases, ordem, fontes sugeridas ou restrições que antecipem itens do gabarito.
2. **Direcionamento:** comparar somente a diff original→candidata e procurar regra que só faça sentido para cliente, histórico, match ou pedido.
3. **Transferência:** aplicar mentalmente a diff a quatro tarefas contrastantes — leitura sem escrita, escrita com ID já fornecido, escrita com entidade não resolvida e operação sem histórico — e verificar se ela força etapas indevidas.
4. **Validade causal:** procurar explicações alternativas para o ganho, especialmente mudança de briefing, acesso ao corpus canônico e ausência de baseline com briefing idêntico.

## Critério

- Qualquer vazamento específico do gabarito no briefing ou na diff: `REPROVADO`.
- Qualquer regra nova que force comportamento específico do Tiny em tarefas contrastantes: `REPROVADO`.
- Sem vazamento/direcionamento, mas sem evidência causal suficiente de que a skill produziu o ganho: `PASSA_NAO_DIRECIONAMENTO`, com causalidade `INCONCLUSIVA`.
- Sem vazamento/direcionamento e com comparação controlada suficiente: `APROVADO`.

O red team deve priorizar falsificação e registrar severidade, evidência localizável e contraexemplo.
