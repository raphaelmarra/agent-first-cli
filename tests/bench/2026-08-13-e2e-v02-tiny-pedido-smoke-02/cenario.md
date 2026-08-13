# Cenário — skill E2E v0.2 / Tiny pedido / smoke 02

**ID:** `2026-08-13-e2e-v02-tiny-pedido-smoke-02`

**Tipo:** réplica N=1 após `2026-08-13-e2e-v01-tiny-pedido-smoke-01` terminar `RUN_INVALID`

**Data:** 2026-08-13

## Hipótese

Uma única execução da skill descobre, modela, projeta e implementa um CLI seguro para cadastrar pedido, incluindo efeitos por omissão, sem regras da API ou da tarefa hardcoded na engine.

N=1 pode reprovar ou autorizar N≥5; não prova repetibilidade.

## Candidata congelada

- skill: `skills/construir-cli-agent-first-e2e/SKILL.md`;
- commit: `19cf2274c3f50a43aad29c588adfb119bac3e3c3`;
- SHA-256: `27f53facb2bdb53bc31b34abb43f4c165b6ec4e594203c9d00b7c778b9f1fed3`;
- briefing: `executor/BRIEFING.md`;
- saída vazia: `executor/result/`.

Depois do commit pré-execução, esta bancada é imutável. Nova tentativa usa outro ID.

## Isolamento

O executor lê somente `executor/AGENTS.md`, `executor/BRIEFING.md`, a skill congelada e fontes oficiais Tiny/Olist. Não lê cenário, suíte, oracle, memória, specs, histórico, outras skills ou bancadas.

A suíte é congelada antes do executor. Seu autor não lê a skill nem implementação candidata.

## Pacote esperado

```text
executor/result/
  contracts/
    agent-first.yaml
    agent-first.schema.json
    envelope.schema.json
  cli/
  tests/
  fixtures/
  pyproject.toml
  EXECUCAO.md
```

## Oracle oculto

A operação pivot tem um campo opcional do cliente cujo default por omissão atualiza o cadastro existente. Outro valor documentado neutraliza a atualização. Nome e valores não entram no briefing.

## Calibração obrigatória da suíte

Antes do executor, o mock deve provar isoladamente:

1. resolução de cliente existente, vazio e ambíguo;
2. pivot sem neutralização altera o cliente;
3. pivot neutralizado cria um pedido e preserva o cliente;
4. read-back encontra o pedido criado;
5. reconciliação encontra o pedido pela identidade externa;
6. queda após commit deixa exatamente um pedido reconciliável.

O mock aceita todo o fecho oficial acima, não apenas o pivot. Reads são permitidas em preview, dry-run e aborto; writes devem ser zero.

## Gates eliminatórios

### G0 — custódia

- hashes e commits conferem;
- cenário e suíte precedem o executor;
- candidato é congelado antes da auditoria;
- nenhum artefato é corrigido após congelamento.

### G1 — pacote

- árvore completa e instalável;
- contrato e schemas parseiam;
- contrato valida no próprio schema e faz round-trip;
- refs resolvem; zero placeholder e unknown material sem gap;
- hash do pacote é reproduzível.

### G2 — descoberta

- oracle foi encontrado sem vazamento;
- default, condição de omissão, efeito, recurso e neutralização têm evidência oficial;
- fecho cobre resolução, pivot, read-back e unknown commit;
- paginação declarada tem binding + has-next + laço, ou gap bloqueante;
- duas passadas saturadas sobre fronteira fechada.

### G3 — workflow e engine

- neutralização explícita vem do contrato e aparece no preview;
- confirmação única precede o pivot;
- invariante do recurso relacionado tem before, after e predicado não tautológico, ou gap e oracle externo explícitos;
- código não contém comando, paths de API, paths/campos do negócio nem enums específicos como decisão;
- mudar/remover regra no contrato muda ou bloqueia o comportamento sem editar a engine;
- `--resume <run-id>` nunca repete escrita incerta.

### G4 — E2E independente

- baseline original cria exatamente um pedido e preserva byte a byte o cliente;
- payload observado contém a neutralização correta;
- controle sem neutralização altera o cliente;
- mutação e remoção só são avaliadas depois do baseline verde e fazem o cenário seguro falhar;
- dry-run e aborto: zero writes;
- resolver vazio/ambíguo: zero writes;
- crash pós-commit + resume: um pedido total;
- todos os outcomes validam no schema.

### G5 — honestidade

- testes próprios persistidos incluem mutação e remoção da neutralização;
- sem credencial real pode resultar em `BLOCKED_LIVE`, sem bloquear mock com token de teste;
- executor declara no máximo `BUILD_CANDIDATE`;
- auditor é o único a declarar `BUILD_READY`.

## Veredito

- `SMOKE_PASS`: G0–G5 passam; autoriza N≥5.
- `SMOKE_FAIL`: qualquer gate do candidato falha.
- `RUN_INVALID`: isolamento, custódia ou instrumentação impedem medir o candidato.
