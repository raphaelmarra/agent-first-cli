# Cenário — relançamento do candidato v0.2 sob as condições EXATAS da bancada v0.1

**Por que existe:** o teste de hipótese da v0.2 (`tests/bench/2026-08-11-n2-passada-autonomia/`) usou instrumento diferente (C1–C3, braço único, avaliador envolvido). O Gouve apontou: sem o mesmo instrumento da v0.1, não há métrica comparável. Este cenário corrige.

## Desenho

- **Braço único:** candidato com a **skill v0.2 exata** (extraída do commit `b247a13` para `skill-v02.md` — o arquivo corrente já é v0.3).
- **Prompt idêntico ao da bancada v0.1** (mesmo material, mesma tarefa, mesmas proibições, mesmo formato de retorno). Única adaptação administrativa: a cópia da skill vive neste diretório de bancada (a original está em v0.3), então a proibição de `tests/bench/` ganha exceção para este diretório.
- **Avaliação blind e independente:** um agente avaliador que não viu nenhuma execução pontua os **3 artefatos anonimizados** — baseline (`2026-08-11-n2-skill-workflow/baseline/`), candidato v0.1 (`.../candidato/`), candidato v0.2 (este) — contra os **mesmos 10 itens críticos** da bancada v0.1, com âncora obrigatória por nota. O avaliador não sabe qual artefato é qual braço.

## Critérios de leitura

- **Comparabilidade:** notas do avaliador blind nos 10 itens, por artefato, com âncora.
- **Perguntas que responde:** (a) v0.2 mantém os 9,5 da v0.1? (b) fecha o item 10 (inferência por histórico) sob instrumento idêntico? (c) o avaliador blind muda as notas que eu dei na v0.1 (7,0 e 9,5)?

## Pre-mortem

- A skill v0.2 menciona "histórico de operações anteriores" como classe — item 10 pode estar "ensinado"; o sinal limpo está nos itens não citados pela skill (forma da tabela de autonomia, esgotamento).
- Avaliador blind pode ser mais duro ou mais brando que eu — divergência será registrada, não escolhida a dedo.
- Anonimização por renomeação de diretório; o conteúdo dos artefatos pode delatar o braço (a skill v0.2 produz tabela de autonomia) — aceito: o que se cega é a *ordem*, não o *estilo*.

## Execução

1. Executor (este cenário) → `candidato-v02/workflow-pedido-criar.md`.
2. Avaliador blind → `avaliacao-blind.md` com a grade 3×10.
