# Ciclo de aperfeiçoamento de núcleo (reproduzível)

Toda melhoria de núcleo segue o mesmo ciclo — nenhuma etapa pode ser pulada:

1. **Pesquisar** — swarm de frentes independentes (mercado, academia, engenharia reversa do caso). Achados viram fonte citada, nunca "eu acho".
2. **Acoplar na spec** — cada achado vira instrução normativa na spec do núcleo (`metodologia/nucleo-1/`): **o que** capturar, **como**, e **quando** (em que passada/fase). Pesquisa que não vira instrução na spec está perdida.
3. **Versionar a spec** — bump de versão no cabeçalho (v1→v2→v3...) com nota do que entrou.
4. **Bancada antes de executar** — `tests/bench/AAAA-MM-DD-<cenario>/cenario.md` commitado **antes** de rodar: baseline (o que a versão anterior produz), candidato (**agente isolado executando só a metodologia nova** + fonte raw — nunca artefato artesanal, é o processo que se testa), questionário fixo, critérios de veredito, pre-mortem.
5. **Executar isolado** — o agente executor recebe **a skill executável do núcleo** (`skills/`) + fonte raw, sem respostas no prompt; gabarito derivado da fonte raw por agente **independente**; auditoria adversarial sobre o artefato (afirmação sem evidência localizável sai e vira lacuna); avaliação blind N≥5, mediana.
6. **Veredito e registro** — `resultados.md` com MELHOROU/PIOROU/IGUAL/INCONCLUSIVO citando os critérios. Reprovado → postmortem; descoberta → TIL; estrutural → ADR. Spec só se consolida depois de validada na bancada.

Referência viva da execução: o roteiro + prompts da bancada ativa em `tests/bench/` (a primeira instância: `tests/bench/2026-08-11-enriquecimento-piloto/execucao/roteiro.md`). Disciplina-mãe: skill `scenario-testbench` do gouve-os.
