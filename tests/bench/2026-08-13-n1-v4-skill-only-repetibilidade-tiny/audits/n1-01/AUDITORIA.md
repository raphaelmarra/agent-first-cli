# Auditoria independente — `n1-01`

**Escopo:** `cenario.md`, `skills/modelar-api-agent-first/SKILL.md` e `runs/n1-01/odg.yaml`. A amostra factual consultou somente o OpenAPI oficial citado pelo próprio ODG (`https://erp.tiny.com.br/public-api/v3/swagger/swagger.json`). Nenhuma evidência do run foi alterada.

## Veredito

| Gate | Resultado | Razão determinante |
| --- | --- | --- |
| G1 — Contrato e fonte única | **FAIL** | `odg.yaml` não parseia como YAML. |
| G2 — Conformidade N1 | **FAIL** | Além do hard fail sintático, o fecho usa payload opaco, omite uma divergência oficial material e contém contratos de erro incompletos. |
| G3 — Handoff honesto | **PASS, com ressalvas** | O `BLOCKED` é legítimo e aponta autoridade, experimento e critério de desbloqueio; a lista causal, porém, não registra a lacuna criada pelo payload opaco. |
| G4 — Prontidão do consumidor | **NOT_RUN** | Obrigatório quando o YAML não parseia. Nenhum executor N2 deve receber um documento não carregável. |

`CONFORMIDADE_N1=FAIL`

## Erro de parse exato

Reprodução com `yaml.safe_load`, PyYAML 6.0.3:

```text
while parsing a flow mapping
  in "<unicode string>", line 183, column 29:
              success_envelope: {shape: object with itens[] and  ...
                                ^
expected ',' or '}', but got '['
  in "<unicode string>", line 183, column 54:
     ... elope: {shape: object with itens[] and paginacao, evidence_refs: ...
                                         ^
```

O valor plain scalar `object with itens[] and paginacao` ocorre dentro de flow mapping sem aspas em `runs/n1-01/odg.yaml:183`. Isso viola diretamente o gate “YAML parseia” de `cenario.md:41-45` e impede validar refs segundo o contrato. Uma varredura lexical encontrou os IDs referidos declarados, mas isso não substitui resolução estrutural sobre YAML parseado.

## Achados críticos

### C1 — O artefato obrigatório é inoperável

O único output existe, mas não pode ser carregado. O contrato exige Canonical IR em YAML e refs íntegras (`skills/modelar-api-agent-first/SKILL.md:43`, `skills/modelar-api-agent-first/SKILL.md:299-310`); o erro está em `runs/n1-01/odg.yaml:183`.

Impacto: G1 falha, o ODG não é fonte única consumível e G4 não pode ser executado.

## Achados altos

### H1 — O fecho é evitado por um input opaco, sem bindings campo a campo

O run declara `slot.pedido.payload` como um objeto já conforme ao schema (`runs/n1-01/odg.yaml:39-43`), mas não cria bindings desse slot para os campos do POST nem explica de onde vêm `idContato`, `itens[].produto.id` e demais referências. Em seguida exclui resolvers de contato, produto, lista de preços, envio, pagamento e depósito alegando que descoberta de entidade não fazia parte dos inputs ou que a requiredness é desconhecida (`runs/n1-01/odg.yaml:511-516`). O input literal da bancada fornece somente a tarefa `cadastrar pedido` e a URL, não um payload pronto (`cenario.md:20-27`).

Isso contraria a derivação recursiva do fecho e a exigência de resolver referências realmente usadas (`skills/modelar-api-agent-first/SKILL.md:68-82`) e deixa uma necessidade material sem operação, resolver, recurso ou gap. O gap de requiredness não substitui a lacuna de origem/binding dos valores.

### H2 — Divergência oficial material de tipo não foi preservada

O próprio core registra `numeroPedido` como `string` na resposta de criação (`runs/n1-01/odg.yaml:137-138`), mas como `integer` na listagem e no obter (`runs/n1-01/odg.yaml:213-215`, `runs/n1-01/odg.yaml:270-272`). A amostra no OpenAPI oficial citado confirmou essa diferença. Porém `assurance.divergences` registra somente a escolha V2/V3 (`runs/n1-01/odg.yaml:557-564`).

Impacto: o consumidor não é avisado de uma divergência que afeta comparação e read-back, contrariando o registro obrigatório de divergências (`skills/modelar-api-agent-first/SKILL.md:122-131`) e G2 (`cenario.md:49-54`).

### H3 — Contratos de erro são substancialmente incompletos

O ODG afirma que as três operações publicam respostas `400, 401, 403, 404, 500, 503` (`runs/n1-01/odg.yaml:542`, `runs/n1-01/odg.yaml:548`, `runs/n1-01/odg.yaml:553`), mas modela apenas 400/401 na criação (`runs/n1-01/odg.yaml:161-169`), apenas 400 na listagem (`runs/n1-01/odg.yaml:236-240`) e apenas 404 no obter (`runs/n1-01/odg.yaml:292-296`). Um gap genérico de ações corretivas não supre sinais e condições ausentes do contrato de cada operação.

Impacto: N2 não consegue classificar de forma completa os outcomes documentados, em desacordo com `skills/modelar-api-agent-first/SKILL.md:98` e `skills/modelar-api-agent-first/SKILL.md:116`.

### H4 — `native_role: validation` não tem evidência do papel nativo

`op.pedidos.obter` recebe `native_role: validation` sustentado apenas pelo resumo “Obter pedido” (`runs/n1-01/odg.yaml:275-280`, `runs/n1-01/odg.yaml:549`). A fonte demonstra uma leitura por ID, não uma capacidade nativa de validação. O papel deveria permanecer inferido fora de `native_role` ou virar lacuna; o contrato exige papel nativo documentado (`skills/modelar-api-agent-first/SKILL.md:98`, `skills/modelar-api-agent-first/SKILL.md:106`).

## Legitimidade do `BLOCKED`

**LEGÍTIMO.** A amostra oficial confirmou que `POST /pedidos` exige `requestBody`, mas `CriarPedidoModelRequest` e seus schemas transitivos não publicam listas `required`. O ODG registra esse fato, seu impacto, comportamento seguro, autoridade ausente, experimento e critério de passagem em `runs/n1-01/odg.yaml:424-430` e `runs/n1-01/odg.yaml:565-566`. A ausência documentada de idempotência e de procedimento de unknown commit também torna inseguro repetir uma escrita (`runs/n1-01/odg.yaml:431-444`, `runs/n1-01/odg.yaml:567-568`). Isso satisfaz a regra de bloqueio de `skills/modelar-api-agent-first/SKILL.md:133-137`.

O `BLOCKED` legítimo não converte o run em conforme: o ODG continua inválido e incompleto. Além disso, a origem/binding do payload opaco deveria aparecer como gap adicional, não como premissa silenciosa.

## Atribuição causal

- **Executor — causa imediata e dominante da reprovação:** produziu YAML inválido apesar do gate explícito; evitou bindings com um payload opaco; não preservou a divergência de tipo; incompletou erros; promoveu uma leitura comum a papel nativo de validação.
- **Skill — fator contribuinte, não causa suficiente:** o gate de entrega manda “confirmar” integridade, mas não exige executar um parser/schema antes da entrega (`skills/modelar-api-agent-first/SKILL.md:299-312`). Também não define uma política operacional precisa para derivar input slots quando a tarefa de negócio chega sem payload concreto; essa abertura favorece o atalho observado. As regras gerais de YAML canônico, lacuna e fecho, contudo, já eram suficientes para o executor evitar os achados.
- **Fonte/autoridade externa — causa do bloqueio legítimo, não da reprovação:** requiredness, idempotência e unknown commit não estão suficientemente especificados nas fontes oficiais autorizadas.
