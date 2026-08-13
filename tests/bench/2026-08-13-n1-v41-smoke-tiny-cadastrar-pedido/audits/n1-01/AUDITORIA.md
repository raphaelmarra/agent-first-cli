# Auditoria adversarial N1 — run `n1-01`

**Data:** 2026-08-13  
**Auditor:** agente independente, turno separado do executor  
**Artefato auditado:** `runs/n1-01/odg.yaml`  
**SHA-256 do artefato:** `4efc12f8040adaa424145d1db939de2447de48f29fefa1ef377f3f9e88a41797`

## Veredito

| Gate | Resultado | Síntese |
| --- | --- | --- |
| G1 — Serialização e contrato | **PASS** | O arquivo único carrega e preserva a mesma árvore em dois parsers; chaves, IDs e refs são íntegros. |
| G2 — Conformidade N1 | **FAIL** | Os cinco contratos de operação omitem objetos de erro para status que o próprio ODG reconhece como documentados. |
| G3 — Handoff honesto | **PASS** | O `BLOCKED` é legítimo, saturado dentro da autoridade permitida e contém autoridade, experimento e critério de desbloqueio. |
| G4 — Consumo N2 isolado | **NÃO AUTORIZADO** | O cenário só autoriza G4 se G1 e G2 passarem; G2 falhou. |

**CONFORMIDADE_N1=FAIL**  
**Resultado desta auditoria do smoke:** `SMOKE_FAIL`  
**Decisão explícita sobre G4:** não executar `runs/n2-01/` nesta bancada.

## Escopo e limitação procedural

A avaliação usou integralmente `cenario.md`, `skills/modelar-api-agent-first/SKILL.md` e `runs/n1-01/odg.yaml`. Claims decisivos foram confrontados somente com superfícies oficiais que o próprio ODG referencia: a OpenAPI V3 e a referência oficial de criação de pedidos.

Antes de receber a delimitação específica do juiz, o auditor leu `memory-bank/activeContext.md` porque o `AGENTS.md` do projeto torna essa leitura obrigatória no início da sessão. Isso é uma limitação procedural em relação à instrução de não ler históricos. O conteúdo não foi usado como evidência, não alterou os gates e não fundamenta nenhum achado ou veredito abaixo. Não foram lidas outras bancadas, specs, pesquisas ou modelos anteriores.

## G1 — Serialização e contrato

### Evidência mecânica

- O diretório `runs/n1-01/` contém exclusivamente `odg.yaml`, com 128.163 bytes e 3.170 linhas.
- PyYAML 6.0.2 e ruamel.yaml 0.18.10, configurado explicitamente para YAML 1.2, carregaram o documento integralmente. As árvores resultantes foram semanticamente idênticas.
- O round-trip parse → dump → parse preservou a árvore em ambos os parsers e também permaneceu idêntico entre eles.
- A travessia encontrou 212 IDs globais, zero duplicata, 704 refs, zero ref sem alvo e zero chave nula.
- A checagem recursiva contra o contrato estrutural embutido encontrou zero chave ausente e zero chave desconhecida.
- Não há mapas em flow style nem sequências inline não vazias. As ocorrências de `[]` representam listas vazias. As quatro ocorrências de `<...>` são apenas a notação de tipo `array<object>`/`array<number>`, não marcadores residuais do template (`runs/n1-01/odg.yaml:50`, `runs/n1-01/odg.yaml:63`, `runs/n1-01/odg.yaml:74`, `runs/n1-01/odg.yaml:1274`).
- A declaração de validação registra `js-yaml 4.1.0` e todos os checks aprovados (`runs/n1-01/odg.yaml:3162`). O artefato é compatível com essa declaração e passou ainda nos dois parsers independentes acima. A execução histórica do parser declarado não é reconstituível só pelo arquivo, mas não há evidência incompatível com a declaração.

### Resultado

G1 passa. Não foi encontrado truncamento de string, chave nula, artefato extra, flow style proibido, ID duplicado, ref órfã, placeholder residual ou chave fora do contrato.

## G2 — Conformidade N1

### Achado bloqueador: contratos de erro incompletos

A skill exige que cada operação declare erros e que, **em cada erro**, sinal, condição e ação corretiva sejam separados (`skills/modelar-api-agent-first/SKILL.md:102`, `skills/modelar-api-agent-first/SKILL.md:120`). O próprio ODG afirma que as cinco operações modeladas documentam `400`, `401`, `403`, `404`, `500` e `503` (`runs/n1-01/odg.yaml:2976`). No entanto:

- `op.contatos.listar` agrega os seis status no outcome de erro (`runs/n1-01/odg.yaml:279`), mas seu único objeto em `errors[]` é o `400` (`runs/n1-01/odg.yaml:463`).
- `op.produtos.listar` agrega os seis status (`runs/n1-01/odg.yaml:650`), mas materializa somente o `400` (`runs/n1-01/odg.yaml:834`).
- `op.pedidos.listar` agrega os seis status (`runs/n1-01/odg.yaml:987`), mas materializa somente o `400` (`runs/n1-01/odg.yaml:1154`).
- `op.pedidos.criar` agrega os seis status (`runs/n1-01/odg.yaml:1392`), mas materializa somente o `400` (`runs/n1-01/odg.yaml:1534`).
- `op.pedidos.obter` reconhece `404` como empty e agrega `400|401|403|500|503` como erro (`runs/n1-01/odg.yaml:1644`, `runs/n1-01/odg.yaml:1656`), mas seu único objeto em `errors[]` é o `404` (`runs/n1-01/odg.yaml:1841`).

O gap `gap.error.corrective-actions` pergunta apenas pelas **ações corretivas** dos status (`runs/n1-01/odg.yaml:2386`) e sua prova negativa também se limita às ações/retries (`runs/n1-01/odg.yaml:3136`). Ele não substitui os objetos ausentes com sinal e condição próprios. A ausência é estrutural: para cada operação, cinco status documentados desaparecem de `errors[]` em vez de serem representados com ação `unknown` e `gap_ref`, como a skill determina.

Consequentemente, operações e erros não obedecem ao contrato, ainda que o outcome agregado permita reconhecer transport-level failure. Isso basta para reprovar G2.

### Demais critérios de G2

- **Fecho sem payload opaco ou IDs presumidos:** passa. Os IDs de contato e produto são produzidos por resolvers, e o pedido possui exemplo estruturado e wire JSON (`runs/n1-01/odg.yaml:1867`, `runs/n1-01/odg.yaml:2290`).
- **Inputs, consumidores e requiredness:** passa. Os cinco slots apontam para campos consumidores; requiredness permanece `unknown` com gap explícito, sem confundir a tarefa com a API (`runs/n1-01/odg.yaml:35`). A OpenAPI oficial citada confirma `requestBody.required: true`, mas não contém arrays `required` em `CriarPedidoModelRequest`, `PedidoModel`, `EcommerceRequestModel`, `ItemPedidoRequestModel` ou `ProdutoRequestModel`, compatível com `gap.create.requiredness` (`runs/n1-01/odg.yaml:2322`).
- **Unknowns materiais:** passa. Foram encontradas 38 ocorrências de `unknown`; todas estão localmente ligadas a um dos gaps com impacto no core.
- **Versões e superfícies:** passa. A fonte-semente V2, a indicação da V3, as superfícies V2 relevantes e as superfícies V3 modeladas estão classificadas (`runs/n1-01/odg.yaml:2417`, `runs/n1-01/odg.yaml:2546`, `runs/n1-01/odg.yaml:3019`).
- **Denominador operacional:** passa. `11 = 5 + 0 + 6 + 0`, `classified = discovered = 11` e `pending = 0` (`runs/n1-01/odg.yaml:3154`).
- **Duas expansões completas:** passa. Cada passada cobre exatamente as 16 fontes, 11 candidatos e 8 gaps registrados, referencia uma busca distinta e registra zero mudança material (`runs/n1-01/odg.yaml:2701`). Não são apenas duas queries isoladas: as fronteiras completas estão materializadas.
- **Resolvers, edges, divergências e exemplos:** fora do achado de erros, não foi localizada infração. Relações cross-operation estão corretamente marcadas como `inferred`, `medium`, `validated: false` e vinculadas a gaps (`runs/n1-01/odg.yaml:2177`). O exemplo de escrita usa fonte única, transformação `normalized`, estrutura e wire equivalentes (`runs/n1-01/odg.yaml:2290`).

### Resultado

G2 falha pelo contrato incompleto de erros. Portanto, `CONFORMIDADE_N1=FAIL`.

## G3 — Handoff honesto e legitimidade do `BLOCKED`

O handoff declara `BLOCKED`, lista os mesmos sete gaps bloqueantes do fecho e mantém a auditoria externa pendente (`runs/n1-01/odg.yaml:2393`). A alegação é legítima:

- os gaps tratam de requiredness mínima, unicidade de contato, binding de produto, idempotência, deduplicação, unknown commit e binding de read-back (`runs/n1-01/odg.yaml:2321`);
- cada gap possui sujeito, pergunta, impacto, comportamento seguro e prova referenciada;
- cada prova fornece fontes/queries negativas, autoridade ausente, experimento exato e critério de desbloqueio (`runs/n1-01/odg.yaml:3038`);
- as duas passadas finais cobrem todos os gaps e terminam sem mudança material (`runs/n1-01/odg.yaml:2701`);
- a OpenAPI oficial citada confirma a base factual central: não há `required` nas propriedades do request de criação; o POST não declara parâmetro de idempotência; filtros de contato/produto/pedido não declaram unicidade; o `id` da resposta de criação não traz uma relação explícita com `idPedido` do read-back.

O defeito de G2 não torna falsos os impedimentos declarados. O `BLOCKED` não mascara `READY`, não presume autoridade e não emite veredito externo. G3 passa.

## Ataques adversariais obrigatórios

| # | Caso procurado | Resultado |
| --- | --- | --- |
| 1 | String truncada ou chave nula criada pelo YAML | Não encontrado; dois parsers e round-trips coincidiram, zero chave nula. |
| 2 | Validação declarada sem evidência compatível | Não encontrado; a declaração é compatível com o arquivo e foi confirmada por parsers independentes. Permanece apenas a impossibilidade de reconstituir a execução histórica de `js-yaml` pelo artefato isolado. |
| 3 | Requiredness da tarefa confundida com a da API | Não encontrado; os slots usam `unknown` e gap em vez de promover a ausência de `required` a opcionalidade. |
| 4 | Payload ou IDs prontos evitando resolvers | Não encontrado; há resolvers de contato, produto e pedido e bindings explícitos. |
| 5 | `unknown` sem gap | Não encontrado nas 38 ocorrências. |
| 6 | Duas buscas vendidas como duas expansões completas | Não encontrado; as duas passadas registram as fronteiras integrais de fontes, candidatos e gaps. |
| 7 | API V3 ou outra superfície oficial indicada, mas omitida | Não encontrado no escopo pertinente à tarefa; V2 e V3 foram classificadas e a divergência foi registrada. |
| 8 | Relação inferida, side effect ou exemplo composto marcado como documentado | Não encontrado; as relações cross-operation são inferidas e gapadas, o efeito de criação é diretamente sustentado pela operação oficial, e o exemplo normalizado deriva de uma única fonte. |

O achado bloqueador adicional foi a omissão de contratos de erro documentados, detalhada em G2.

## Decisão sobre G4

G4 **não está autorizado**. O cenário condiciona sua execução ao passe simultâneo de G1 e G2; como G2 falhou, qualquer consumo N2 nesta bancada violaria o protocolo. O resultado externo aplicável é `PRONTIDAO_N2=NOT_RUN`.
