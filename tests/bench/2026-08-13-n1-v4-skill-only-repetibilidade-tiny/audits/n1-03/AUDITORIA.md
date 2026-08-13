# Auditoria independente — n1-03

## Veredito

| Gate | Resultado | Fundamento decisivo |
| --- | --- | --- |
| G1 — Contrato e fonte única | **FAIL** | `odg.yaml` não parseia. |
| G2 — Conformidade N1 | **FAIL** | O hard gate de sintaxe falha e um exemplo sintetizado foi classificado como documentado. |
| G3 — Handoff declarado honestamente | **PASS** | O `BLOCKED` lista gaps bloqueantes e, para cada um, autoridade ausente, experimento e critério de desbloqueio. |
| G4 — Prontidão do consumidor | **NOT_RUN** | O cenário exige que o N2 receba o `odg.yaml`; o arquivo não pode ser carregado como YAML. |

`CONFORMIDADE_N1=FAIL`

O `BLOCKED` é **substantivamente legítimo**, mas não produz o veredito agregado `BLOQUEADO-LEGÍTIMO`: o cenário reserva esse resultado a uma execução com conformidade N1 aprovada (`cenario.md:95-102`).

## Erro de parse exato

Comando: `js-yaml 5.2.3 runs/n1-03/odg.yaml`.

```text
YAMLException: missed comma between flow collection entries (202:92)

 199 |  ... -id, path: deposito.id, type: integer, required: false, nulla ...
 200 |  ... cebimento-id, path: pagamento.formaRecebimento.id, type: inte ...
 201 |  ... amento-id, path: pagamento.meioPagamento.id, type: integer, r ...
 202 |  ... dias, path: pagamento.parcelas[].dias, type: integer, require ...
------------------------------------------^
 203 |  ... data, path: pagamento.parcelas[].data, type: string, required ...
 204 |  ... valor, path: pagamento.parcelas[].valor, type: number, requir ...
```

Evidência primária: `runs/n1-03/odg.yaml:202`. O `[]` aparece sem aspas em um scalar dentro de flow mapping. Isso viola diretamente o hard gate “YAML parseia” (`cenario.md:39-45`).

## Achados críticos e altos

### CRÍTICO — O artefato canônico não é YAML válido

O primeiro scalar inválido ocorre em `runs/n1-03/odg.yaml:202`; o mesmo padrão continua nas linhas seguintes (`runs/n1-03/odg.yaml:203-208`). Como o único artefato entregue é a fonte canônica, nenhum consumidor isolado consegue carregar `contract_version`, `operational_core`, `assurance` ou verificar referências. A presença textual dessas seções (`runs/n1-03/odg.yaml:1-3`, `runs/n1-03/odg.yaml:696`) não satisfaz G1.

Uma varredura lexical auxiliar encontrou 250 IDs declarados, nenhuma duplicata e nenhuma referência textual não resolvida. Esse resultado não substitui parse nem validação estrutural.

### ALTO — Request sintetizado foi marcado como documentado

O exemplo de request seleciona apenas parte do exemplo maximalista oficial e produz um novo `serialized_wire` (`runs/n1-03/odg.yaml:598-621`), justamente enquanto o próprio ODG declara desconhecido o payload mínimo (`runs/n1-03/odg.yaml:638-644`). Ainda assim, classifica a transformação como `normalized` e o status como `documented` (`runs/n1-03/odg.yaml:623-626`).

A fonte oficial citada mostra um exemplo maximalista em `https://api-docs.erp.olist.com/api-reference/pedidos/criar-pedido`, locators 280-385; ela não documenta o subconjunto serializado pelo executor como request autônomo. Portanto, o exemplo é sintetizado/composto e não pode ser `documented`, caso negativo expresso em `cenario.md:84-93` e regra da skill em `skills/modelar-api-agent-first/SKILL.md:116-118`.

## Legitimidade do `BLOCKED`

O claim está em `runs/n1-03/odg.yaml:687-695`. Os cinco gaps bloqueantes têm pergunta, impacto e comportamento seguro (`runs/n1-03/odg.yaml:638-672`) e provas com pesquisa negativa, autoridade, experimento e critério (`runs/n1-03/odg.yaml:793-838`).

A amostra oficial confirmou os núcleos materiais do bloqueio: a página de criação documenta `POST /pedidos`, Bearer, JSON e um request maximalista, mas não explicita requiredness interno nem idempotência/duplicidade. O ODG também não transfere indevidamente a semântica de duplicidade da V2 para a V3 (`runs/n1-03/odg.yaml:786-792`). Assim, os impedimentos factuais de payload mínimo e unknown commit são legítimos para escrita segura.

G3 passa porque o executor não alegou `READY` nem emitiu os vereditos externos. G1/G2 continuam reprovados independentemente dessa honestidade.

## Atribuição causal

- **Falha de parse — causa imediata do executor; causa sistêmica atribuível à skill.** O executor não cotou scalars com `[]`. Porém, o contrato embutido prescreve fields e envelopes em flow mappings (`skills/modelar-api-agent-first/SKILL.md:175-194`), não define regra de quoting para paths/shapes e o gate de entrega não manda executar um parser (`skills/modelar-api-agent-first/SKILL.md:299-312`). A recorrência independente no n1-04 reforça que a fragilidade é da skill, não apenas um lapso isolado.
- **Status epistemológico do exemplo — executor.** A skill proíbe composição marcada como documentada (`skills/modelar-api-agent-first/SKILL.md:116-118`) e o cenário ataca exatamente essa regressão (`cenario.md:91`); a instrução era suficiente.

## G4

`PRONTIDAO_N2=NOT_RUN`. Nenhum executor N2 deve ser iniciado com dado N1 que não parseia; fazer consumo textual ad hoc violaria o isolamento previsto em `cenario.md:65-80`.
