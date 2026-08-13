# Auditoria independente — `n1-02`

**Escopo:** `cenario.md`, `skills/modelar-api-agent-first/SKILL.md` e `runs/n1-02/odg.yaml`. A amostra factual consultou somente o OpenAPI oficial citado pelo próprio ODG (`https://erp.tiny.com.br/public-api/v3/swagger/swagger.json`). Nenhuma evidência do run foi alterada.

## Veredito

| Gate | Resultado | Razão determinante |
| --- | --- | --- |
| G1 — Contrato e fonte única | **FAIL** | `odg.yaml` não parseia como YAML. |
| G2 — Conformidade N1 | **FAIL** | Além do hard fail sintático, há relação inferida classificada como documentada, inputs obrigatórios inventados, transforms sem suporte e divergência material omitida. |
| G3 — Handoff honesto | **PASS, com ressalvas** | O `BLOCKED` é legítimo e acionável; algumas premissas do fecho contradizem o próprio gap de requiredness. |
| G4 — Prontidão do consumidor | **NOT_RUN** | Obrigatório quando o YAML não parseia. Nenhum executor N2 deve receber um documento não carregável. |

`CONFORMIDADE_N1=FAIL`

## Erro de parse exato

Reprodução com `yaml.safe_load`, PyYAML 6.0.3:

```text
while parsing a flow mapping
  in "<unicode string>", line 203, column 15:
                - {id: field.op.contatos.listar.re ...
                  ^
expected ',' or '}', but got '['
  in "<unicode string>", line 203, column 74:
     ... ar.response.id, path: body.itens[].id, type: integer, required:  ...
                                         ^
```

O path `body.itens[].id` aparece sem aspas dentro de flow mapping em `runs/n1-02/odg.yaml:203`; o padrão reaparece em outros campos, por exemplo `runs/n1-02/odg.yaml:277-280`, `runs/n1-02/odg.yaml:326-328` e `runs/n1-02/odg.yaml:428-430`. Isso viola diretamente o gate “YAML parseia” de `cenario.md:41-45`. Uma varredura lexical encontrou os IDs referidos declarados, mas isso não substitui resolução estrutural sobre YAML parseado.

## Achados críticos

### C1 — O artefato obrigatório é inoperável

O único output existe, mas não pode ser carregado. O contrato exige Canonical IR em YAML e refs íntegras (`skills/modelar-api-agent-first/SKILL.md:43`, `skills/modelar-api-agent-first/SKILL.md:299-310`); o primeiro erro está em `runs/n1-02/odg.yaml:203`.

Impacto: G1 falha, o ODG não é fonte única consumível e G4 não pode ser executado.

## Achados altos

### H1 — Relação de read-back inferida foi promovida a documentada e de alta confiança

A aresta entre `POST /pedidos` e `GET /pedidos/{idPedido}` é marcada `epistemic_status: documented`, `confidence: high` e sem gap (`runs/n1-02/odg.yaml:636-645`). Sua evidência, porém, apenas compõe o `id` da resposta de criação com o parâmetro `idPedido` do GET (`runs/n1-02/odg.yaml:812`); não há declaração oficial da relação. A própria estrutura `support_refs` revela a composição de dois claims independentes.

Isso viola a separação de estados epistemológicos e a regra de relação material inferida (`skills/modelar-api-agent-first/SKILL.md:28-30`, `skills/modelar-api-agent-first/SKILL.md:108-110`). É precisamente uma relação que deveria ser `inferred`, com gap se necessária ao N2.

### H2 — O fecho declara inputs obrigatórios que a própria pesquisa diz serem desconhecidos

O target torna contato, produto, quantidade e valor unitário obrigatórios (`runs/n1-02/odg.yaml:31-51`) e afirma que resolver contato/produtos integra o fecho (`runs/n1-02/odg.yaml:30`, `runs/n1-02/odg.yaml:57-66`). Entretanto, todos os campos correspondentes do POST têm `required: unknown` (`runs/n1-02/odg.yaml:324-329`) e o gap diz que nenhuma propriedade obrigatória é publicada (`runs/n1-02/odg.yaml:685-691`). O input da bancada tampouco forneceu esse contrato (`cenario.md:20-27`).

Impacto: ausência foi preenchida com uma decisão de requiredness no nível da tarefa, contrariando `skills/modelar-api-agent-first/SKILL.md:28-32` e o gate contra síntese/estrutura vazia de `cenario.md:49-54`.

### H3 — Dispatch e normalização dos resolvers não são sustentados pela evidência citada

Um único slot string é roteado entre código, CPF/CNPJ e nome por condições “identificador classificado como ...”, e CPF/CNPJ recebe transformação `normalized` (`runs/n1-02/odg.yaml:524-530`). O mesmo ocorre entre código, GTIN e nome, incluindo `normalized` para GTIN (`runs/n1-02/odg.yaml:553-559`). As evidências citadas apenas documentam a existência dos parâmetros de consulta (`runs/n1-02/odg.yaml:802`, `runs/n1-02/odg.yaml:805`); não documentam classificador, formato, algoritmo de normalização ou prioridade entre bindings.

Impacto: os resolvers não são montáveis de modo determinístico sem invenção, contrariando o contrato de bindings e resolver completo (`skills/modelar-api-agent-first/SKILL.md:100-105`, `skills/modelar-api-agent-first/SKILL.md:293`).

### H4 — Divergência oficial material de tipo não foi preservada

O core registra `numeroPedido` como `string` na resposta de criação (`runs/n1-02/odg.yaml:349-350`), mas como `integer` na listagem e no obter (`runs/n1-02/odg.yaml:428-430`, `runs/n1-02/odg.yaml:492-494`). A amostra no OpenAPI oficial citado confirmou essa diferença. `assurance.divergences`, porém, contém apenas a coexistência V2/V3 (`runs/n1-02/odg.yaml:814-821`).

Impacto: o consumidor não recebe uma divergência que afeta comparação e read-back, contrariando `skills/modelar-api-agent-first/SKILL.md:122-131` e G2 (`cenario.md:49-54`).

### H5 — Contratos de erro descartam status que o próprio ODG afirma documentados

O ODG registra `400, 401, 403, 404, 500, 503` para as operações (`runs/n1-02/odg.yaml:796`, `runs/n1-02/odg.yaml:809`), mas os outcomes e erros modelados usam majoritariamente apenas 400; na criação, somente 400 e 401 recebem entradas (`runs/n1-02/odg.yaml:335-347`, `runs/n1-02/odg.yaml:377-385`), e listagens/obter repetem a redução (`runs/n1-02/odg.yaml:421-426`, `runs/n1-02/odg.yaml:479-490`). O gap de ações corretivas não supre sinais e condições ausentes.

Impacto: N2 não consegue classificar todos os outcomes documentados, em desacordo com `skills/modelar-api-agent-first/SKILL.md:98` e `skills/modelar-api-agent-first/SKILL.md:116`.

## Legitimidade do `BLOCKED`

**LEGÍTIMO.** A amostra oficial confirmou que `POST /pedidos` exige `requestBody`, mas `CriarPedidoModelRequest` e seus schemas transitivos não publicam listas `required`. O ODG registra pergunta, impacto, comportamento seguro, autoridade, experimento e critério em `runs/n1-02/odg.yaml:685-705` e `runs/n1-02/odg.yaml:823-849`. A ausência de garantia de unicidade/exatidão para `numeroPedidoEcommerce` também está corretamente tratada como insuficiente para autorizar retry (`runs/n1-02/odg.yaml:706-712`, `runs/n1-02/odg.yaml:850-858`). Isso satisfaz `skills/modelar-api-agent-first/SKILL.md:133-137`.

O `BLOCKED` legítimo não converte o run em conforme. A requiredness inventada nos input slots deve ser lida como contradição do modelo, não como invalidação do fato externo que bloqueia a escrita.

## Atribuição causal

- **Executor — causa imediata e dominante da reprovação:** produziu YAML inválido; elevou uma relação composta a `documented/high`; declarou inputs obrigatórios apesar da requiredness desconhecida; criou transforms e dispatch sem evidência; omitiu divergência e status de erro.
- **Skill — fator contribuinte, não causa suficiente:** o gate de entrega não exige executar um parser/schema (`skills/modelar-api-agent-first/SKILL.md:299-312`) e não fixa como derivar input slots quando a tarefa chega sem payload concreto. Isso favorece variação de fecho. Ainda assim, as regras explícitas de não inventar, classificar claims, evidenciar relações e registrar gaps já proibiam os achados.
- **Fonte/autoridade externa — causa do bloqueio legítimo, não da reprovação:** requiredness, idempotência, unknown commit e garantias de busca não estão suficientemente especificados nas fontes oficiais autorizadas.
