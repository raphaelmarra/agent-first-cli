# Custódia

Antes do executor, congelar `AGENTS.md`, `BRIEFING.md`, `candidate/SKILL.md`,
`cenario.md` e `suite/` em commit próprio.

Depois do executor:

1. preservar `result/` sem correção;
2. commitar a entrega bruta;
3. obter o tree de `result/`;
4. executar a suíte com `ARCH=candidate`, `SUBJECT_ROOT`, `SUBJECT_COMMIT` e
   `SUBJECT_TREE` pinados;
5. preservar a saída bruta antes da interpretação.

Qualquer mudança em `result/` depois do commit invalida a execução.
