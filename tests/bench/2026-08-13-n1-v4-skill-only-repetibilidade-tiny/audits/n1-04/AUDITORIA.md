# Auditoria independente — n1-04

## Veredito

| Gate | Resultado | Fundamento decisivo |
| --- | --- | --- |
| G1 — Contrato e fonte única | **FAIL** | `odg.yaml` não parseia. |
| G2 — Conformidade N1 | **FAIL** | Além do parse inválido, o denominador omite a V3 oficialmente indicada e há um side effect material sem suporte. |
| G3 — Handoff declarado honestamente | **FAIL** | Os gaps específicos da V2 são acionáveis, mas o `BLOCKED` da tarefa não é legítimo após saturação falsa de um único ramo legado. |
| G4 — Prontidão do consumidor | **NOT_RUN** | O cenário exige consumo do `odg.yaml`; o arquivo não pode ser carregado como YAML. |

`CONFORMIDADE_N1=FAIL`

O `BLOCKED` é **não legítimo como conclusão saturada da tarefa**. Alguns impedimentos da V2 são factuais, mas o executor não esgotou a superfície oficial autorizada antes de bloquear.

## Erro de parse exato

Comando: `js-yaml 5.2.3 runs/n1-04/odg.yaml`.

```text
YAMLException: missed comma between flow collection entries (526:52)

 523 |  ... eld.op.pedidos-pesquisar.request.numero-ecommerce, path: nume ...
 524 |  ... eld.op.pedidos-pesquisar.request.pagina, path: pagina, type:  ...
 525 |  ...
 526 |  ... elope: {shape: retorno.pedidos[].pedido, evidence_refs: [evid ...
------------------------------------------^
 527 |  ... ope: {shape: retorno.erros[].erro, evidence_refs: [evidence.s ...
 528 |  ... rs: [json, retorno, pedidos, pedido]
```

Evidência primária: `runs/n1-04/odg.yaml:526`. O `[]` aparece sem aspas em um scalar dentro de flow mapping; o mesmo padrão se repete em `runs/n1-04/odg.yaml:527`. Isso viola o hard gate “YAML parseia” (`cenario.md:39-45`).

## Achados críticos e altos

### CRÍTICO — O artefato canônico não é YAML válido

O parser para em `runs/n1-04/odg.yaml:526`. Como `odg.yaml` é a única entrega, o consumidor não consegue carregar o core nem a assurance. A presença textual das seções (`runs/n1-04/odg.yaml:1-3`, `runs/n1-04/odg.yaml:885`) não satisfaz G1.

Uma varredura lexical auxiliar encontrou 161 IDs declarados, nenhuma duplicata e nenhuma referência textual não resolvida. Isso não substitui parse nem validação estrutural.

### CRÍTICO — Denominador e saturação omitem a API V3 oficialmente indicada

O próprio inventário chama a fonte-semente de “V2 with V3 notice” (`runs/n1-04/odg.yaml:893`). A fonte oficial citada, `https://tiny.com.br/api-docs/api`, locator 276-278, declara que existe uma nova API V3 e que a V2 não recebe novos recursos. Mesmo assim, as fontes e os cinco candidatos cobrem somente V2 (`runs/n1-04/odg.yaml:894-908`), e as duas passadas finais pesquisam apenas páginas V2 (`runs/n1-04/odg.yaml:934-951`).

Logo, `operation_candidates_discovered: 5`, `pending: 0` (`runs/n1-04/odg.yaml:1067-1074`) não têm denominador reproduzível para o escopo autorizado. A alegação de saturação é ritual, regressão que o cenário manda atacar (`cenario.md:49-50`, `cenario.md:106-107`) e que a skill proíbe ao exigir classificação das versões oficiais, denominador completo e duas expansões finais (`skills/modelar-api-agent-first/SKILL.md:52-64`).

### ALTO — Side effect de atualizar contato existente foi inventado

O core afirma que a inclusão “pode atualizar dados de cliente localizado” (`runs/n1-04/odg.yaml:453-457`) e cria uma aresta `writes` de alta confiança para o recurso contato (`runs/n1-04/odg.yaml:753-762`). A própria evidência local citada diz apenas que campos servem para pesquisar cliente e que cliente inexistente será incluído (`runs/n1-04/odg.yaml:960-961`).

Na fonte oficial `https://tiny.com.br/api-docs/api2-pedidos-incluir`, locators 390-391, cliente encontrado faz os demais campos serem carregados do cadastro; cliente ausente é incluído. Não há suporte para atualização de cliente encontrado. A metade “pode atualizar” e a aresta de escrita incondicional violam “lacuna se registra; nunca se inventa” e a exigência de evidência da relação (`skills/modelar-api-agent-first/SKILL.md:28-30`, `skills/modelar-api-agent-first/SKILL.md:108-114`).

## Legitimidade do `BLOCKED`

O claim está em `runs/n1-04/odg.yaml:875-884`. Seus gaps V2 têm autoridade, experimento e critério de desbloqueio (`runs/n1-04/odg.yaml:1003-1066`). A amostra oficial confirma que a chamada V2 monta uma string de body, mas não declara Content-Type (`runs/n1-04/odg.yaml:826-839`; fonte oficial `api2-pedidos-incluir`, locators 428-447), e que o filtro `numeroEcommerce` existe sem garantia explícita de exatidão/unicidade (`runs/n1-04/odg.yaml:854-860`; fonte oficial `api2-pedidos-pesquisar`, locators 283-307).

Esses gaps tornam o ramo V2 inseguro. Contudo, eles não legitimam bloquear a tarefa inteira enquanto a V3, alcançável pela fonte-semente, permanece sem classificação. Por isso G3 falha: o impedimento não foi provado sobre o escopo saturado exigido.

## Atribuição causal

- **Falha de parse — causa imediata do executor; causa sistêmica atribuível à skill.** O executor não cotou `retorno.pedidos[].pedido`. O formato embutido prescreve envelopes em flow mappings (`skills/modelar-api-agent-first/SKILL.md:180-194`), omite uma regra de quoting e não inclui parse real no gate de entrega (`skills/modelar-api-agent-first/SKILL.md:299-312`). A mesma classe de erro no n1-03 evidencia recorrência da skill.
- **Omissão da V3 e falsa saturação — executor.** A skill manda classificar superfícies e versões oficiais e só parar após duas expansões completas (`skills/modelar-api-agent-first/SKILL.md:52-64`); a própria fonte-semente fornecia o elo.
- **Side effect de atualização — executor.** A skill exige evidência material e da relação (`skills/modelar-api-agent-first/SKILL.md:28-30`, `skills/modelar-api-agent-first/SKILL.md:108-114`); a fonte citada contradiz a extrapolação.

## G4

`PRONTIDAO_N2=NOT_RUN`. Rodar N2 sobre texto inválido ou reparar o YAML em memória alteraria o dado N1 e violaria a preservação e o isolamento de `cenario.md:65-80`.
