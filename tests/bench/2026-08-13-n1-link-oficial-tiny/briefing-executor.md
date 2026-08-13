# Briefing do executor N1

Execute a skill `skills/modelar-api-agent-first/SKILL.md` para modelar a API Tiny/Olist v2 com foco no fecho necessário à tarefa de negócio `cadastrar pedido`.

Sua única URL inicial é:

`https://tiny.com.br/api-docs/api`

Você pode navegar somente pela documentação oficial ligada a partir dessa página, sob `tiny.com.br/api-docs/`. Use a página como raiz de descoberta; não presuma antecipadamente quais endpoints compõem o fecho.

No filesystem, leia somente `skills/modelar-api-agent-first/SKILL.md`. Não leia specs, pesquisas, casos, bancadas, modelos anteriores, snapshots ou qualquer outro arquivo local. Se a skill citar referências locais, elas não estão disponíveis nesta execução.

Grave toda a entrega em `tests/bench/2026-08-13-n1-link-oficial-tiny/runs/n1/`. Não escreva fora desse diretório.

Entregue o conjunto definido pela skill e inclua um registro auditável das URLs consultadas e das buscas realizadas dentro da documentação oficial. Não faça sua própria auditoria adversarial; marque-a como pendente externa.
