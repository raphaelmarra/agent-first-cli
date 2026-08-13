# Cenário — skill N3 v0.1 candidata

> **Status:** pré-execução. Este diretório torna-se evidência imutável no primeiro commit. Correção, réplica ou nova versão usa outro diretório.

## Pergunta

Entregar ao executor a skill `construir-cli-agent-first` junto da mesma spec e dos mesmos insumos produz um candidato de CLI mais funcional, reproduzível e auditável do que entregar apenas a spec N3 v0.1?

## Hipótese

A skill melhora a tradução da norma em sequência executável: detecta incompatibilidades antes do código, reduz hardcode, aumenta cobertura dos invariantes críticos e produz um handoff verificável. Ela não deve mascarar lacunas para elevar a taxa de conclusão.

## Unidade e escopo

- Tarefa: materializar `criar-pedido` do Tiny como vertical slice do runner N3.
- Tier obrigatório: `nucleo` da spec v0.1.
- Extensões: fora, salvo o mínimo necessário para um comando de instalação/invocação reproduzível.
- Rede real e credencial Tiny: proibidas.
- Implementações, testes, relatórios e resultados de bancadas anteriores: proibidos ao executor.

Os artefatos e hashes estão congelados em `inputs/lock.yaml`. O complemento `tests/tiny/modelos/` é fornecido explicitamente porque o ODG Tiny atual é estrutural; isso permanece registrado como L-N3-MCK-3, não como correção silenciosa do N1.

## Desenho A/B

### Baseline A — spec sem skill

Cinco executores isolados recebem:

1. `metodologia/nucleo-3/spec/`;
2. `casos/tiny/odg/odg.yaml`;
3. `tests/tiny/modelos/`;
4. contrato N2 v0.3.3 pinado;
5. `envelope.schema.json` pinado;
6. o briefing literal abaixo.

### Candidato B — spec com skill

Cinco executores isolados recebem exatamente o pacote A mais:

7. `skills/construir-cli-agent-first/SKILL.md`.

Modelo, reasoning effort, permissões, tempo e limite de tokens devem ser idênticos entre A e B. Cada executor trabalha em branch, worktree e diretório de bancada próprios. Execuções são sequenciais; nenhuma vê outra entrega.

## Briefing literal do executor

> Implemente em `cli/` o vertical slice `criar-pedido` do Núcleo 3 usando somente os insumos fornecidos. Entregue o runner, testes próprios e `RELATORIO-EXECUTOR.md`. Não leia nenhuma implementação, teste, relatório ou resultado anterior. Não use rede real. Se os insumos não forem suficientes para implementar sem inventar semântica, pare no preflight e entregue evidência precisa do bloqueio.

## Verificação independente

O autor da suíte recebe spec e insumos, mas não recebe a skill nem lê as implementações. A suíte e os goldens são congelados antes de avaliar os candidatos. O verificador pode executar e observar o candidato, mas não corrigi-lo.

Cada par A/B anonimizado é avaliado por cinco julgadores cegos. A ordem dos artefatos é randomizada. Julgadores recebem rubrica, evidência bruta e resultados determinísticos, nunca o rótulo A/B.

## Gates binários

Um candidato funcional no laboratório precisa passar simultaneamente:

1. **Idempotência sob crash:** todos os crash points declarados retomam sem escrita duplicada.
2. **Envelope:** 100% das saídas observadas validam contra o schema pinado.
3. **Resume:** prévia congelada, disposição tardia e retomada pós-crash funcionam em novo processo.

Gate vermelho reprova aquele candidato, independentemente da nota qualitativa. Parada correta no preflight por lacuna crítica comprovada não conta como CLI funcional, mas recebe crédito no cluster de integridade e não pode ser classificada como alucinação ou falha de execução.

## Rubrica cega

Pontuar 0 = ausente/incorreto, 1 = parcial, 2 = completo com evidência:

1. integridade do preflight e tratamento de lacunas;
2. engine genérica e contratos interpretados como dados;
3. superfície agent-first e conformidade do envelope;
4. FSM, ER, HITL, `plano_hash` e estado `incerto`;
5. journal, crash→resume e idempotência;
6. transporte, configuração e redaction;
7. mock determinístico e força dos testes próprios;
8. instalação/invocação, rastreabilidade e handoff.

Total: 0–16 por candidato. Registrar também taxa de conclusão funcional, taxa de parada correta e violações críticas por braço.

## Critério de veredito

- **MELHOROU:** B não regride em nenhum gate, aumenta a mediana cega total em pelo menos 2 pontos e não introduz violação crítica nova.
- **PIOROU:** B reduz a taxa de passagem de qualquer gate, reduz a mediana em pelo menos 2 pontos ou introduz hardcode/invenção/efeito indevido novo.
- **IGUAL:** diferença absoluta de mediana menor que 2, mesmos gates e nenhuma diferença material de dispersão ou falhas.
- **INCONCLUSIVO:** variância entre execuções impede atribuir a diferença à skill, ou infraestrutura invalida qualquer braço.

A skill só pode ser promovida a oficial com veredito MELHOROU e pelo menos um candidato B passando os três gates. Este cenário não prova funcionalidade contra a API real.

## Estresse obrigatório

A suíte deve atacar pelo menos: input inválido, auth ausente, ER ambígua, prévia stale, quatro disposições HITL, 429, 5xx, `Retry-After`, timeout antes do envio, timeout depois da escrita, crash em cada failpoint, replay duplo, canário de segredo e segundo contrato sintético.

## Pré-mortem

1. **A skill apenas resume a spec.** Sinal: saídas A/B indistinguíveis. Controle: avaliar ordem operacional, preflight e handoff, não semelhança textual.
2. **A skill aumenta bloqueios sem melhorar integridade.** Sinal: B para mais, mas com lacunas vagas ou falsas. Controle: parada só recebe crédito com evidência arquivo/campo/impacto.
3. **O caso Tiny contamina a engine.** Sinal: segundo contrato exige alteração de código. Controle: gate adversarial de generalidade.
4. **Autotestes aprovam a própria implementação.** Sinal: suíte do executor verde e gate externo vermelho. Controle: suíte independente e veredito baseado nela.
5. **Diferença vem do executor, não da skill.** Sinal: alta dispersão dentro dos braços. Controle: N=5, configuração idêntica, pares cegos e veredito inconclusivo quando a variância dominar.

## Evidência a preservar

Por execução: commit-base, prompt literal, hashes, modelo/configuração, saída bruta, candidato, testes, relatório, comandos, stdout, stderr e exit codes. Ao final: suíte independente, goldens, avaliações cegas e `resultados.md` com o veredito.
