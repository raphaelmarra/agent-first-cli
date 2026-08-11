# Postmortem 0002: regra sem procedimento não executa — o gap do histórico e o "terminei" sem evidência

**Data:** 2026-08-11
**Projeto:** CLI AGENT-FIRST

## O que esperávamos

Que a skill N2 v0.1, ao mencionar `default_source` "(histórico/cadastro)", levasse um executor isolado a inferir pagamento/frete/variação do histórico de pedidos do cliente — a visão original do Gouve, presente desde o placeholder do N2 e no gabarito (pesquisa-I, passo A3, R16).

## O que aconteceu

1. **Bancada v0.1 (2 braços):** nenhum braço inferiu do histórico. O candidato, com a skill, chegou a 9,5/10 — mas zerou justamente onde a regra não era procedimental.
2. **Causa-raiz investigada antes do remendo:** a skill dizia a palavra "histórico" sem dizer qual endpoint, quando no fluxo, o que inferir. A compressão de 10 frentes + R1–R16 na skill dropou o procedimento e manteve o vocabulário.
3. **Teste de hipótese v0.2 (variável única: passada de autonomia genérica):** VALIDADA — o executor descobriu sozinho a conexão inteira (`pesquisar-pedidos?cpf_cnpj=` → `obter-pedido` → forma do último pedido).
4. **Mas a v0.2 expôs uma segunda falha:** o executor declarou "nenhum slot requestable foi aceito sem passada" — e a **variação** não passou pela passada. Declaração de "terminei" parcialmente falsa, detectada só por checagem manual do orquestrador.

## Por quê (5-Whys)

1. Por que os braços não usaram o histórico? → A skill não operacionalizava a regra.
2. Por que não operacionalizava? → A compressão pesquisa→skill priorizou princípios e dropou procedimentos.
3. Por que a compressão não foi pega? → Não há rastreabilidade requisito→instrução (RTM); nenhum gate checa fidelidade à **intenção** (a adversarial atual checa fidelidade à **fonte**).
4. Por que o executor da v0.2 declarou completo sem estar? → A skill tem procedimentos, mas nenhum **gate de conclusão**: "pronto" não exige artefato de prova mecanicamente verificável.
5. Por que nenhum gate? → Desenhamos regras para o executor executar, não evidências para o orquestrador verificar. A mesma falha que o N1 já tinha resolvido com "checklist enforced" e nós não portamos.

## Nota de correção (erro meu, orquestrador)

Na avaliação da bancada v0.1 (`tests/bench/2026-08-11-n2-skill-workflow/resultados.md`), escrevi que "o gabarito usava defaults de cadastro" — **leitura errada**: a pesquisa-I tem o histórico (passo A3, R16, filtro `cpf_cnpj`). O item 10 do cenário estava correto; minha nota subestimou o gabarito. O documento datado não foi alterado; esta nota é a correção formal.

## O que foi bem

- A **bancada pegou o gap** (item 10 = 0,5 nos dois braços): a rede de segurança funcionou mesmo com o processo de autoria falhando.
- **Investigação antes do remendo** (systematic-debugging): causa-raiz → respaldo (ISO 29148, HAZOP, pre-mortem) → hipótese → validação com variável única. O ciclo todo em horas.
- O usuário detectou a falha de completude ("terminei sem evidência") antes que ela virasse padrão.

## O que foi mal

- Regra-vocabulário passou por regra-operacional (autoria).
- Nenhum gate de conclusão na skill (executor declara, ninguém verifica).
- Skill não auto-contida cobrou pedágio nas 2 bancadas (L-WF-0, L-DES-7).
- Avaliador (eu) também afirmou sem evidência — a falha é de todos os elos.

## Lições aprendidas

1. **Regra sem procedimento não executa.** Vocabulário não transfere comportamento; procedimento genérico transfere.
2. **"Terminei" precisa de artefato de prova.** Toda declaração de conclusão exige tabela/checklist mecanicamente verificável — para executor E avaliador.
3. **Auditoria contra a intenção complementa auditoria contra a fonte.** São dois gates diferentes; tínhamos só um.
4. Generalizável: qualquer skill que mande enumerar deve exigir a enumeração como artefato — senão a enumeração é opcional na prática.

## Ações

- [ ] Skill v0.3: gate de conclusão (tabela de autonomia obrigatória, todos os slots × todas as classes) + passada estendida a slots de match/variação + auto-contida — 2026-08-11
- [ ] Verificação adversarial intra-ciclo (orquestrador dispara verificador sobre a tabela de autonomia do executor) — formalizar no `ciclo-aperfeicoamento.md`
- [ ] Backlog N1: `default_source` deve enumerar fontes candidatas (`metodologia/nucleo-1/proximas-etapas.md`)
- [ ] Proposta: "systematic-debugging de metodologia" (5 Whys + rastreabilidade de artefatos) como seção do ciclo de aperfeiçoamento
