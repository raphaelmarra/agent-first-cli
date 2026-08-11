# TIL: tipos + dependências não bastam — o que um modelo de API agent-first precisa capturar

**Data:** 2026-08-11
**Projeto:** CLI AGENT-FIRST
**Público:** sim

Um agente que só tem o schema (tipos) e o grafo produtor→consumidor ainda não consegue *operar* a API como tarefa de negócio. Pesquisa em 3 frentes (padrões de mercado, literatura acadêmica, engenharia reversa do nosso caso "criar pedido") convergiu no que falta capturar na etapa de modelagem:

- **Por campo:** vocabulário (enum fechado vs. livre), classificação *informable/requestable* (literatura de task-oriented dialogue, MultiWOZ), papel na entity resolution (chave de busca vs. evidência de match), fonte de default inferível (ex.: forma de pagamento vem do histórico do cliente — um **novo tipo de aresta**: não fluxo de dado, mas fonte de inferência), proveniência do valor.
- **Por endpoint:** semântica de erros (status → condição → ação corretiva; Stripe: erros são o canal de steering mais eficaz), semântica operacional ("quando usar/não usar", efeito colateral), classificação de risco (read/reversível/irreversível → o que roda autônomo vs. o que espera confirmação), idempotência, constraints inter-parâmetro (taxonomia IDL: Requires, OnlyOne...), auth operacional, exemplos reais.

Evidência mais forte: estudo industrial Hermes (EASE 2026, 600 endpoints) — com documentação original, ~70% das tarefas falharam no planejamento do agente; com doc enriquecida nessas categorias, 90% dos planos saíram corretos.

Corolário de formato: enriquecimento se persiste como **OpenAPI Overlay** (nunca tocando a spec original); workflows (Núcleo 2) exportam em **Arazzo**; testes de cenário (Núcleo 3) seguem o modelo τ-bench (estado final + confirmações comunicadas).

**Fonte:** swarm de pesquisa 2026-08-11 (3 frentes, relatórios na sessão); em validação na bancada `tests/bench/2026-08-11-enriquecimento-piloto/`.
