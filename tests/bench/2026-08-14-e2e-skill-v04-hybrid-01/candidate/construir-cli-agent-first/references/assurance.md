# Garantia, avaliação e promoção

## Índice

1. Critério antes da execução
2. Camadas de teste
3. Translation validation
4. Evals do agente
5. Métricas
6. Gates A, B e C

## Critério antes da execução

Congelar cenário, baseline, versão da skill, fontes, perfis, requisitos, rubrica, ambiente e
pre-mortem antes de executar. Preservar toda tentativa, inclusive interrupção e erro
instrumental. Correção usa novo diretório e novo ID.

Gerar a RTM antes do executor. A cadeia de intenção falha quando qualquer cláusula não
chega a cenário, briefing e teste ou quando qualquer teste não aponta para uma cláusula.

## Camadas de teste

Aplicar, em ordem:

1. parse, schemas, IDs, refs e digests;
2. contrato de handoff entre Goal Contract, ODG e IR;
3. testes unitários e integração;
4. E2E em processo novo contra mock independente;
5. estado final inteiro e zero efeitos proibidos;
6. fault injection e crash/resume conforme perfil;
7. mutation dos controles de decisão e segurança;
8. suíte independente e auditoria semântica;
9. piloto live somente quando autorizado.

Teste próprio e suíte independente não compartilham lógica de expected value. Fixture
literal ou solução de referência upstream pode alimentar o verificador; output observado do
CLI não pode virar golden automaticamente.

## Translation validation

Para cada entrega:

1. extrair decisões e marcadores do código;
2. comparar cobertura bidirecional com a IR e o source map;
3. gerar probes positivos e adversariais a partir de pre/postconditions e prohibited
   effects;
4. remover ou inverter cada controle material e exigir falha do teste correspondente;
5. registrar defeaters: correlated oracle, source gap, mock infiel, marker sem semântica e
   comportamento não observável.

Um source map completo pode continuar falso. Só classificar tradução como validada quando
o comportamento observável preserva a source semantics sob ataque independente.

## Evals do agente

Medir separadamente:

- **outcome:** estado final, envelope, efeito exato e ausência de efeito proibido;
- **trajectory:** operações, ordem, writes, autoridade, recovery, loops, custo e
  intervenção humana;
- **usabilidade agent-first:** descoberta por help/schema/doctor, correção estruturada e
  número de turnos até sucesso ou bloqueio seguro.

Usar N=1 apenas quando toda a cadeia for determinística. Com LLM ou outro componente
estocástico, executar N>=5 por caso, reportar cada run, mediana, dispersão, pass^1 e pass^k.
Diferença menor que a dispersão é `INCONCLUSIVO`.

Manter casos held-out e slices no mínimo por API, tarefa, risco, ambiguidade, falha de
transporte e mudança de documentação. Não treinar a skill contra detalhes da suíte cega.

## Métricas

Usar como gates:

- 100% dos blockers;
- zero prohibited effects;
- zero authority violations;
- no máximo um efeito por chave de escrita;
- RTM e semantic translation coverage integrais.

Usar como sensores:

- pass^k e independent escape rate;
- false-green rate dos autotestes;
- tempo, tokens, custo e intervenções;
- lead time de detecção e reparo de drift;
- tamanho do core, IR e pacote;
- taxa de gaps fechados versus inventados, que deve manter invenções em zero.

Não transformar sensor isolado em meta compensatória. Revisar gaming e combinar leading e
lagging indicators.

## Gates A, B e C

### A — build local

Exigir suíte própria verde, validadores determinísticos verdes, IV&V 100% verde, source
map/RTM completos, mutation/fault gates por perfil e custódia válida. A autoriza apenas
considerar piloto; não prova generalização.

### B — piloto live

Exigir autorização explícita, leitura segura inicial, conta/recurso isolado, snapshot,
dry-run, uma escrita inequívoca, read-back, diff exato e logs redigidos. Falha volta ao
build; credencial nunca compensa gate local.

### C — confiabilidade do método

Exigir pelo menos cinco execuções frescas do mesmo caso e dois workflows adicionais,
incluindo outra API, sem correção artesanal e com a mesma skill/gates. Somente C permite
alegar confiabilidade do meta-framework.

Estados permitidos antes de C:

- `BUILD_BLOCKED`;
- `BUILD_CANDIDATE`;
- `LIVE_BLOCKED`;
- `LIVE_PILOT_PASSED`.

Reservar `METHOD_VALIDATED` para veredito externo após C.

