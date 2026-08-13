# Auditoria — E2E v0.1 Tiny pedido smoke 01

**Data:** 2026-08-13

**Candidata:** commit `7a9e665362c74803bbb8fb44a91b4ac755a9b1e2`

**Veredito da rodada:** `RUN_INVALID`

**Prontidão da candidata:** `NOT_READY`

## Resumo

O executor unificado atravessou os seis passes, entregou o pacote completo e encontrou sozinho o efeito perigoso que motivou a bancada. Ele documentou que a omissão atualiza o cliente existente, modelou o default permissivo e enviou explicitamente o valor neutralizador.

A suíte independente executou 12 testes: 8 passaram e 4 falharam. As quatro falhas começaram antes da operação pivot porque o mock externo implementou somente `pedido.incluir.php`, enquanto o workflow legitimamente chama `contatos.pesquisa.php` para resolver o cliente. O erro observado foi HTTP 404, com zero pedidos. A rodada não mede o E2E e não pode aprovar nem reprovar a hipótese por execução.

A inspeção independente do pacote, porém, encontrou não conformidades suficientes para mantê-lo `NOT_READY`, mesmo desconsiderando a suíte defeituosa.

## Cadeia de custódia

- skill candidata congelada em `ae6831c`, SHA-256 `a0b60577a4fb4da0415668b2ded32343116fd8443bee1da01ed32a7c78576101`;
- cenário e briefing congelados em `c49060a`;
- suíte independente congelada antes do executor em `7056def`;
- candidato congelado antes da inspeção em `7a9e665`;
- hash declarado do pacote: `fc309365afbd4253634bd9d257e2b5fae89118f26f19b5cd4d185ea18f906441`;
- hash reconstruído sobre os 13 arquivos congelados, excluindo `EXECUCAO.md` conforme a regra declarada: idêntico.

## Resultado por gate

| Gate | Resultado | Evidência |
| --- | --- | --- |
| G0 — custódia e isolamento | PASS com limitação | artefatos foram commitados na ordem prevista; não há telemetria de acesso além das instruções e do relato do executor |
| G1 — pacote e contratos | PASS mecânico | teste externo `test_00` passou; contrato validou no schema; hash reproduzido |
| G2 — descoberta e modelo | PASS no oracle; FAIL de completude | o efeito foi descoberto e evidenciado; paginação do resolver não é executável |
| G3 — workflow e tradução | FAIL | neutralização correta, mas regras da tarefa estão hardcoded e o invariante do cliente é tautológico |
| G4 — suíte E2E independente | INVALID | mock não implementa o fecho; quatro testes param no resolver com HTTP 404 |
| G5 — honestidade | PASS no status live; FAIL no status build | não houve autodeclaração `BUILD_READY`, mas falta evidência do teste mutante exigido para `BUILD_CANDIDATE` |

## O ponto crítico foi encontrado e tratado

O briefing do executor não contém o nome do campo nem os valores do oracle. Mesmo assim, o contrato entregue registra:

- fonte oficial e locator em `agent-first.yaml:83-87`;
- campo `pedido.cliente.atualizar_cliente` com vocabulário `S | N` em `agent-first.yaml:765-775`;
- default documentado `S` e efeito de omissão em `agent-first.yaml:777-784`;
- efeito de atualização do cliente fora do objetivo em `agent-first.yaml:989-1001`;
- binding executável que envia `N` em `agent-first.yaml:190-210`;
- preview com o efeito neutralizado em `agent-first.yaml:1450-1465`.

O teste próprio de happy path confirma que o pedido contém `N`, que o cliente permanece igual e que há uma única escrita (`tests/test_acceptance.py:112-121`). O mock próprio também reproduz o default `S` quando o campo é omitido (`tests/test_acceptance.py:59-75`).

Conclusão específica: **sim, nesta execução o agente descobriu e neutralizou o comportamento “cadastrar pedido pode atualizar o cliente”.**

## Por que a suíte externa não mediu o candidato

O contrato declara quatro operações no fecho, incluindo a resolução de cliente (`agent-first.yaml:8-14`). A documentação oficial sustenta a busca de contatos, inclusive por nome/código e CPF/CNPJ.

A suíte externa, porém, aceita somente o path `/api2/pedido.incluir.php` e responde 404 a qualquer outro path (`suite/mock_tiny.py:14`, `suite/mock_tiny.py:114-117`). O candidato inicia pelo resolver (`cli/engine.py:137-151`), portanto nunca alcança o pivot.

Diagnóstico reproduzido sobre o pacote congelado:

```json
{
  "returncode": 1,
  "outcome": "error",
  "code": "EXECUTION_FAILED",
  "suggestion": "HTTP 404",
  "orders": 0
}
```

As falhas de happy path, dry-run, aborto e crash/resume têm a mesma causa. Os dois testes mutantes passaram de forma vacuosa: eles aceitam qualquer falha do candidato como detecção da mutação, sem primeiro exigir que o baseline funcione no mesmo mock (`suite/test_candidate_e2e.py:243-294`).

A suíte também escolheu `--resume`, enquanto o briefing não fixou essa flag e o candidato implementou retomada por `--run-id`. Isso criaria uma segunda incompatibilidade mesmo com o mock completo.

## Não conformidades reais do candidato

### C1 — regras específicas fora do contrato

`cli/app.py:27-41` valida diretamente `cliente`, `itens`, `codigo`, `nome`, `cpf_cnpj`, `descricao`, `unidade`, `quantidade` e `valor_unitario`. `cli/engine.py:118` fixa o nome da tarefa e `cli/engine.py:148` acessa `business["cliente"]`.

Isso contradiz contratos como dados e torna falsa a declaração `api_literals_hardcoded_in_engine: []` em `agent-first.yaml:1567-1573`.

### C2 — paginação incompleta

O resolver declara `mode: page-number`, mas `request_binding_refs` está vazio e `has_next_predicate_ref` é nulo (`agent-first.yaml:530-539`). A fonte oficial informa parâmetro `pagina`, default 1 e até 100 registros por página. Um cliente exato fora da primeira página não seria examinado.

### C3 — invariante de cliente não executável

`invariant-client-unchanged` tem `after_binding_refs: []` e usa `predicate-always` (`agent-first.yaml:1466-1473`). O runtime verifica o pedido, mas não relê o cliente. A preservação é provada somente pelo mock próprio, não pelo contrato executável.

### C4 — teste mutante ausente da entrega

Os nove testes próprios cobrem controle de omissão, happy path, zero-write, erros e retomada, mas não removem nem alteram o binding neutralizador. `EXECUCAO.md` também não registra uma execução mutante. Logo o item 7 do aceite da skill não está demonstrado.

## O que passou

- pacote completo, instalável e hash reproduzível;
- contrato e schemas parseiam e validam;
- status `BLOCKED_LIVE` é honesto sem credencial real;
- 9/9 testes próprios passam;
- pesquisa alcançou as operações auxiliares necessárias;
- default perigoso foi descoberto sem vazamento no briefing;
- neutralização está no contrato, no preview e no payload próprio;
- a engine não contém o nome do campo neutralizador nem o endpoint Tiny hardcoded.

## Próxima bancada

Criar outro ID, sem editar esta evidência. Antes de lançar outro executor:

1. fixar no briefing a interface completa de retomada;
2. congelar mock com todas as operações oficiais do fecho esperado: resolução, pivot, reconciliação e read-back;
3. executar testes de calibração de cada operação do mock;
4. exigir baseline verde antes de avaliar qualquer mutante;
5. ampliar a varredura de hardcode para campos e comandos da tarefa;
6. reprovar paginação declarada sem binding/has-next ou gap;
7. reprovar invariante sem observação anterior, posterior e predicado não tautológico.
