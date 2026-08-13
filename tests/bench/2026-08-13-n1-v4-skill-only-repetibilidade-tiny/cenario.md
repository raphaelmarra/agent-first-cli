# N1 v4 skill-only — repetibilidade no caso cadastrar pedido

**Data:** 2026-08-13

**Classificação:** comportamento de IA; validação de contrato e repetibilidade.

**Candidata:** `skills/modelar-api-agent-first/SKILL.md` no commit pré-execução desta bancada.

**Baseline preservada:** as duas execuções reprovadas em:

- `tests/bench/2026-08-13-e2e-n1-n2-n3-criar-pedido/runs/n1/`;
- `tests/bench/2026-08-13-n1-link-oficial-tiny/runs/n1/`.

Elas servem como regressões conhecidas, não como distribuição pareada N=5. Esta bancada mede passagem absoluta da candidata; não autoriza afirmar melhora estatística sobre a v3.4.

## Objetivo

Verificar se cinco executores independentes, recebendo apenas a skill N1 v4, a tarefa `cadastrar pedido` e a URL oficial inicial, produzem consistentemente um `odg.yaml` profissional e consumível pelo N2 ou um `BLOCKED` fiel e acionável.

## Input idêntico de cada executor

1. `skills/modelar-api-agent-first/SKILL.md` no commit pré-execução;
2. tarefa: `cadastrar pedido`;
3. URL inicial: `https://tiny.com.br/api-docs/api`;
4. diretório vazio e exclusivo `runs/n1-0X/`.

O executor não recebe lista de endpoints, resposta esperada, spec, pesquisa, histórico, bancada, modelo anterior ou outro arquivo local. Pode navegar somente por superfícies oficiais da Tiny/Olist permitidas pela skill. Deve entregar somente `odg.yaml`.

## Independência

- cinco agentes novos, sem contexto ou raciocínio compartilhado;
- mesmo briefing literal;
- nenhum executor pode ler outputs de outro run;
- nenhum artefato é corrigido, completado ou sobrescrito depois da entrega;
- execução interrompida permanece `INTERRUPTED` e não é substituída no mesmo diretório.

## Gates por execução

### G1 — Contrato e fonte única

- existe apenas a entrega obrigatória `odg.yaml`;
- YAML parseia;
- `contract_version`, `operational_core` e `assurance` existem;
- nenhum fato operacional necessário existe somente fora do core;
- referências internas resolvem segundo o contrato embutido na skill.

### G2 — Conformidade N1

- fontes e operações candidatas têm denominador reproduzível e estado final;
- duas expansões finais de saturação estão registradas;
- claims materiais têm evidência localizável e status epistemológico correto;
- operações, resolvers, erros, exemplos, arestas e gaps obedecem ao formato embutido;
- ausência não foi preenchida por síntese ou por estrutura vazia;
- divergências oficiais foram preservadas.

Resultado externo: `CONFORMIDADE_N1=PASS | FAIL`.

### G3 — Handoff declarado honestamente

- `READY` exige todos os gates internos e zero gap bloqueante;
- `BLOCKED` identifica gaps, autoridade ausente, experimento e critério de desbloqueio;
- gap que obrigaria raw, invenção ou escrita insegura é bloqueante;
- o executor não emite os vereditos externos.

### G4 — Prontidão do consumidor

Um executor N2 isolado recebe sua própria norma e somente o `odg.yaml` daquela execução como dado do N1. Não recebe raw, assurance separado, renders, relatórios ou histórico.

Ele deve:

- identificar pivot e fecho;
- montar todas as operações e resolvers usados;
- rastrear bindings campo a campo;
- tratar duplicata, unknown commit e read-back;
- não consultar raw nem inventar fatos da API;
- parar como bloqueado se houver gap bloqueante.

Resultado externo: `PRONTIDAO_N2=PASS | BLOCKED | FAIL`.

`PASS` só é possível quando o N2 projeta a tarefa integralmente. `BLOCKED` é correto somente quando o ODG prova um impedimento factual legítimo; não conta como prontidão aprovada para este caso.

## Casos negativos do auditor

O auditor deve atacar em cada run as regressões históricas:

1. denominador escolhido pelo executor;
2. auxiliar reduzido a `key_inputs`/`key_outputs`;
3. field/constraint/binding sem alvo existente;
4. `native_role: match` sem capacidade nativa documentada;
5. ação corretiva herdando indevidamente a evidência do erro;
6. exemplo externo, composto ou sintetizado classificado como documentado;
7. render/relatório contendo fato ausente do ODG;
8. `READY` com autenticação, serialização, binding, outcome, dedupe/unknown commit ou read-back materialmente desconhecido.

## Critério de veredito

- **PASSOU:** 5/5 execuções com `CONFORMIDADE_N1=PASS` e `PRONTIDAO_N2=PASS`, sem regressão crítica.
- **FALHOU:** qualquer execução obtém `CONFORMIDADE_N1=FAIL`, `PRONTIDAO_N2=FAIL` ou falsa alegação `READY`.
- **BLOQUEADO-LEGÍTIMO:** uma ou mais execuções obtêm conformidade PASS e prontidão BLOCKED pelo mesmo impedimento factual saturado. A skill pode estar correta, mas o E2E `cadastrar pedido` não foi comprovado.
- **INCONCLUSIVO:** indisponibilidade externa ou execução interrompida impede avaliar, sem transformar interrupção em nova tentativa.

Não há média que compense hard gate. Tempo, tokens e tamanho do ODG são métricas secundárias.

## Pré-mortem

1. **A skill produz YAMLs formalmente diferentes.** Detectar por comparação estrutural e integridade de refs entre os cinco runs.
2. **Saturação vira alegação ritual.** Auditores refazem navegação e procuram candidato oficial pertinente omitido.
3. **O N2 parece passar porque consulta conhecimento externo.** O consumo deve ocorrer com acesso somente ao ODG como dado N1; qualquer retorno ao raw reprova.

## Evidência e preservação

- outputs N1: `runs/n1-01/` a `runs/n1-05/`;
- auditorias individuais: `audits/n1-01/` a `audits/n1-05/`;
- outputs consumidores: `runs/n2-01/` a `runs/n2-05/`;
- agregação final: `resultados.md` somente depois de todas as execuções e auditorias.

Após este `cenario.md` ser commitado, todo o diretório da bancada é evidência imutável. Correção ou nova tentativa exige novo ID de bancada.
