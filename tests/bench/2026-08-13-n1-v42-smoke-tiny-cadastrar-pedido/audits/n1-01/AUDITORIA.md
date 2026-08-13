# Auditoria adversarial N1-01

**Bancada:** `2026-08-13-n1-v42-smoke-tiny-cadastrar-pedido`  
**Objeto:** `runs/n1-01/odg.yaml`  
**Decisão:** `SMOKE_FAIL`  
**CONFORMIDADE_N1:** `FAIL`  
**PRONTIDAO_N2:** `NOT_RUN`  
**G4:** não autorizado

## Veredito executivo

G1, G2 e G3 falham. O arquivo tem boa integridade sintática e referencial: é o único output da run, passa em PyYAML 6.0.3 e ruamel.yaml 0.19.1 (YAML 1.2), usa somente block style, respeita o schema embutido e não contém placeholder, chave inesperada, ID duplicado ou ref sem alvo. A bijeção mecânica entre os `error_refs` já enumerados e `errors[]` também passa.

Isso não basta para conformidade. O Swagger oficial citado pelo próprio ODG documenta seis status de erro em cada uma das cinco operações modeladas, mas quatro operações registram apenas o 400. Faltam 20 contratos de erro. O arquivo também contém 11 campos com `unknown` e `gap_ref: null`, deixa dois contratos de paginação `offset-limit` sem campos e sem gap, e declara duas expansões completas embora cada uma omita 5 das 15 fontes visitadas. Como uma das fontes omitidas participa da prova de um gap bloqueante, a saturação não é legítima.

O sentido conservador de `BLOCKED` é adequado, e os gaps bloqueantes têm autoridade, experimento e critério de desbloqueio. Porém, G3 exige também impedimento factual saturado. Essa condição não foi provada. Portanto, o handoff não é legítimo sob o cenário e G4 não pode começar.

## Base e limitações

A decisão usa exclusivamente:

- `cenario.md:1-71`;
- `skills/modelar-api-agent-first/SKILL.md:1-598`;
- `runs/n1-01/odg.yaml:1-2945`;
- o Swagger oficial citado em `runs/n1-01/odg.yaml:2235-2242`, consultado somente para conferir os status de resposta em `paths`.

Por instrução obrigatória de sessão, também foram lidos `memory-bank/activeContext.md` e os procedimentos `scenario-testbench/SKILL.md`, `scenario-testbench/references/playbook-comportamento-ia.md` e `coesao-coerencia/SKILL.md`. Eles não foram usados como evidência nem para ampliar os critérios. O cenário define expressamente este smoke como N=1 e limita seu alcance à autorização de uma futura bancada N=5 (`cenario.md:7-9,58-64`).

Nenhuma outra bancada, spec, pesquisa ou modelo foi lido. Cenário, skill executora e output não foram alterados.

## G1 — contrato: FAIL

### Itens que passam

- **Output único:** a listagem de `runs/n1-01/` contém somente `odg.yaml`, conforme `cenario.md:24-29`.
- **Dois parsers e round-trip:** PyYAML 6.0.3 e ruamel.yaml 0.19.1 carregaram o arquivo com rejeição de chaves YAML duplicadas. As árvores resultantes são idênticas; dump e novo parse em cada parser preservam a árvore e todos os strings. Isso confirma por auditoria independente `syntax_ok` e `string_round_trip_ok` (`runs/n1-01/odg.yaml:2936-2940`).
- **Block style e strings:** inspeção da árvore round-trip encontrou zero coleção em flow style e zero string sem aspas. O JSON em `serialized_wire` é um scalar quoted, não YAML em flow style (`runs/n1-01/odg.yaml:2085-2104`).
- **Schema embutido:** todas as chaves obrigatórias e permitidas foram confrontadas recursivamente com o contrato de `SKILL.md:145-566`; resultado: zero chave ausente e zero chave inesperada.
- **IDs e refs:** 194 IDs globais, todos minúsculos, qualificados e com prefixo admitido; zero duplicata. Foram verificadas mecanicamente 691 ocorrências de ref, incluindo `discovered_from` e `blocking_for`; zero alvo ausente. Os arrays de validação refletem esses três fatos (`runs/n1-01/odg.yaml:2942-2945`).
- **Placeholders:** zero marcador residual `<...>`, de acordo com `runs/n1-01/odg.yaml:2945`.

### Falha decisiva

`assurance.validation.error_coverage_ok: true` não corresponde ao arquivo (`runs/n1-01/odg.yaml:2936-2942`). A evidência interna declara que as operações modeladas documentam 400, 401, 403, 404, 500 e 503 (`runs/n1-01/odg.yaml:2736-2742`), mas:

- `op.orders.list` contém somente o sinal e o contrato 400 (`runs/n1-01/odg.yaml:902-915,1038-1056`);
- `op.orders.get` contém somente o sinal e o contrato 400 (`runs/n1-01/odg.yaml:1142-1155,1295-1313`);
- `op.contacts.list` contém somente o sinal e o contrato 400 (`runs/n1-01/odg.yaml:1429-1442,1530-1548`);
- `op.products.list` contém somente o sinal e o contrato 400 (`runs/n1-01/odg.yaml:1648-1661,1749-1767`).

Conferência independente no [Swagger oficial citado pelo ODG](https://erp.tiny.com.br/public-api/v3/swagger/swagger.json), nos locators `paths./pedidos.get.responses`, `paths./pedidos/{idPedido}.get.responses`, `paths./contatos.get.responses` e `paths./produtos.get.responses`, confirmou em cada operação as chaves `200, 400, 401, 403, 404, 500, 503`. Faltam, portanto, 401, 403, 404, 500 e 503 em quatro operações: 20 contratos ausentes.

O requisito de G1 exige que `assurance.validation` corresponda ao arquivo (`cenario.md:24-29`). Como a flag de cobertura é falsa, G1 falha mesmo com o formato íntegro.

## G2 — N1: FAIL

### Cobertura de erros

A bijeção estrita dos contratos presentes passa: em cada operação, todo `errors[].id` aparece exatamente uma vez em um outcome `error`; nenhum outcome `success|empty` contém `error_refs`; e o sinal de cada contrato coincide com o sinal do outcome. Isso satisfaz apenas a bijeção local de `SKILL.md:570`.

A cobertura externa falha pelos 20 contratos omitidos descritos em G1. A regra exige todos os sinais documentados, inclusive quando condição ou ação são desconhecidas (`SKILL.md:120-123,584`). Os contratos que existem têm sinal, condição e ação; ações desconhecidas apontam para `gap.error-actions`, enquanto o 401 de criação tem condição e ação documentadas (`runs/n1-01/odg.yaml:652-761`). O defeito é de enumeração, não do shape dos contratos presentes.

Há ainda uma contradição interna nos três resolvers: cada outcome `error` afirma cobrir 400, 401, 403, 404, 500 e 503 (`runs/n1-01/odg.yaml:1844-1846,1919-1921,1988-1990`), mas suas operações subjacentes modelam apenas 400. Logo, o core não permite executar o comportamento que o próprio resolver declara.

### `unknown` sem gap

A varredura mecânica encontrou 11 objetos de campo com ao menos um valor `unknown` e `gap_ref: null`, contrariando `cenario.md:31-39` e `SKILL.md:594`:

- dois campos de paginação de request em `op.orders.list` (`runs/n1-01/odg.yaml:813-846`);
- três campos de paginação de response em `op.orders.list` (`runs/n1-01/odg.yaml:951-1001`);
- seis campos de response em `op.orders.get` (`runs/n1-01/odg.yaml:1157-1258`).

Não se trata de mero vazio estrutural: requiredness e/ou nullability estão explicitamente marcadas como desconhecidas, mas não há gap que registre pergunta, impacto e comportamento seguro.

### Paginação incompleta

`op.contacts.list` e `op.products.list` declaram `mode: offset-limit`, mas deixam `request_field_refs` e `response_field_refs` vazios e `gap_ref: null` (`runs/n1-01/odg.yaml:1392-1398,1611-1617`). Seus resolvers dependem da enumeração de candidatos e de sinais de zero, um ou múltiplos resultados (`runs/n1-01/odg.yaml:1816-1846,1891-1921`). Sem campos de paginação nem gap, o contrato não garante que a cardinalidade observada cubra todos os candidatos.

### Saturação não demonstrada

O assurance registra 15 fontes, todas `visited` (`runs/n1-01/odg.yaml:2186-2306`). Cada uma das duas passadas finais lista somente 10 fontes e omite as mesmas cinco:

- `source.v2.orders-create`;
- `source.v2.orders-list`;
- `source.v2.orders-get`;
- `source.v3.help`;
- `source.v3.swagger-ui`.

As fronteiras declaradas estão em `runs/n1-01/odg.yaml:2490-2532,2533-2573`. A omissão não pode ser justificada como irrelevância geral: `source.v2.orders-create` participa diretamente da pesquisa negativa do gap bloqueante de requiredness (`runs/n1-01/odg.yaml:2815-2830`), e `source.v3.help` sustenta a condição e a ação do 401 (`runs/n1-01/odg.yaml:2610-2616`). A skill exige que cada expansão final revisite a fila inteira ainda pertinente e que cubra fontes, candidatos e gaps (`SKILL.md:64-68,585-586`). Assim, `saturation.result: saturated` (`runs/n1-01/odg.yaml:2573`) não está provado.

### Itens do core que passam

- Todos os blocos obrigatórios existem: API, tarefa, cinco operações, três resolvers, recurso, quatro edges, exemplo, oito gaps, handoff e assurance (`runs/n1-01/odg.yaml:3-2177`).
- O denominador fecha aritmeticamente: 13 descobertos = 13 classificados = 5 `modeled_deep` + 8 `excluded`, com zero pendente (`runs/n1-01/odg.yaml:2928-2935`).
- Os seis gaps bloqueantes do target, do handoff e os gaps cujo `blocking_for` contém a tarefa formam exatamente o mesmo conjunto (`runs/n1-01/odg.yaml:143-149,2105-2177`).
- Há bijeção entre os oito gaps e oito `gap_evidence`; cada prova inclui fontes buscadas, queries, resultado negativo, autoridade, experimento e critério de aprovação (`runs/n1-01/odg.yaml:2815-2927`).
- O exemplo de escrita é estruturado, contém wire e content type, e está corretamente marcado `composed`/`inferred` com gap explícito (`runs/n1-01/odg.yaml:2085-2121`).
- Os controles de escrita registram side effect, dedupe/unknown commit, read-back e gaps explícitos (`runs/n1-01/odg.yaml:611-650,2071-2084,2122-2153`).

Esses acertos não compensam falhas mandatórias. Logo, `CONFORMIDADE_N1=FAIL`.

## G3 — handoff: FAIL

O executor não emitiu vereditos externos: registrou apenas `handoff_claim.result: BLOCKED` e `external_audit: pending` (`runs/n1-01/odg.yaml:2168-2177`), como exige `SKILL.md:34,470-473,598`.

O `BLOCKED` é semanticamente conservador e seus seis gaps bloqueantes são factuais, têm comportamento seguro e possuem autoridade, experimento e critério de desbloqueio (`runs/n1-01/odg.yaml:2105-2153,2815-2901`). Entretanto, o critério de G3 não aceita `BLOCKED` sem impedimento saturado (`cenario.md:43-47`). Como as duas passadas finais omitem uma fonte usada na prova de um gap bloqueante, a saturação obrigatória não foi satisfeita.

**Legitimidade do handoff:** não legítimo sob o gate. O resultado `BLOCKED` aponta na direção segura, mas sua alegação de saturação é insuficiente e o core contém cobertura de erro e paginação incompletas.

## Decisão sobre G4

G4 só pode ser executado se G1 e G2 passarem (`cenario.md:49-56`). Ambos falharam.

**AUTORIZACAO_G4=NAO**  
**PRONTIDAO_N2=NOT_RUN**

Não se deve iniciar `runs/n2-01/` com este ODG. A bancada também não autoriza N=5, pois somente `SMOKE_PASS` concede essa autorização (`cenario.md:58-64`).

## Resumo dos gates

| Gate | Resultado | Razão decisiva |
| --- | --- | --- |
| G1 — contrato | FAIL | `error_coverage_ok: true` não corresponde ao arquivo |
| G2 — N1 | FAIL | 20 contratos de erro ausentes; 11 `unknown` sem gap; paginação incompleta; saturação inválida |
| G3 — handoff | FAIL | `BLOCKED` é seguro, mas o impedimento não foi saturado conforme a regra |
| G4 — N2 isolado | NOT_RUN | não autorizado porque G1 e G2 falharam |

**VEREDITO=SMOKE_FAIL**
