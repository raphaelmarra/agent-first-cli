# Auditoria independente adversarial — N1

**Data:** 2026-08-13  
**Escopo auditado:** `inputs/skills/n1/SKILL.md`, `inputs/spec-n1/`, `inputs/raw/`, `cenario.md` e `runs/n1/`.  
**Veredito geral:** **FAIL**

O YAML é parseável e contém um fecho útil para o happy path, mas a entrega não cumpre obrigações centrais da skill: o inventário usa um denominador artificial, o ODG não contém todos os fatos exibidos nos renders, metadados e arestas têm proveniência incorreta ou ausente, o exemplo central foi sintetizado, há lacunas relevantes não registradas e o checklist de escrita declarado como 100% não passa uma releitura independente.

## Veredito por gate

| Gate | Veredito | Evidência determinante |
|---|---|---|
| Inventário reconciliado | **FAIL** | `inputs/raw/nav-v2.txt` possui 129 rotas, mas o inventário modela 16 e declara 100% de cobertura sobre “páginas alvo congeladas” (`odg.yaml:462-467`). A skill exige inventário da API e ≥95% contra o melhor ground truth, não contra um subconjunto escolhido. Também faltam registros dos probes de MCP, specs v2, SSR/SPA e login. |
| `odg.yaml` parseável | **PASS** | `yaml.safe_load` leu 16 nós, 18 arestas e 15 lacunas. Todos os `from`/`to` apontam para IDs existentes e os IDs de nó são únicos. |
| ODG como fonte única | **FAIL** | Os renders contêm fatos ausentes do YAML: `id_deposito` e seu default “principal” em `docs/dominios/efeitos-posteriores.md`, sem campo correspondente no nó (`odg.yaml:347-365`); variações de produto em `docs/dominios/produtos.md`, sem esses metadados no nó (`odg.yaml:210-227`); e comportamento de status global/por registro em `docs/dominios/pedidos.md`, não modelado nos `response_fields` (`odg.yaml:92-106`). |
| Fecho necessário a `criar-pedido` | **FAIL** | Há nós úteis de contato, produto e pedido, mas referências internas não fecham sobre os campos. `pedidos.pesquisar.constraints` cita 14 campos dos quais só `numeroEcommerce` existe em `request_fields` (`odg.yaml:286-303`); `pedidos.incluir.constraints` cita `pedido.cliente`, `pedido.intermediador`, `pedido.intermediador.nome`, `pedido.intermediador.cnpj` e `pedido.nome_vendedor` sem defini-los como campos (`odg.yaml:71-100`); `lancar_estoque.consumes` cita `deposito.id`, mas o request só modela `id` (`odg.yaml:347-365`). |
| Quatro passadas | **FAIL** | A contagem não respeita a regra de classificação. `produto.id → item.id_produto` e `vendedor.id → id_vendedor` foram marcados `schema-match`/0,85 (`odg.yaml:432,436`), embora dependam de naming; deveriam estar na passada 2/0,7. A métrica 12 estrutural + 2 naming (`odg.yaml:468-475`) está inflada. A passada 3 não foi executada; a justificativa de “pares resolvidos” não apresenta universo de pares nem fila residual verificável. |
| Metadados por campo | **FAIL** | A modelagem é seletiva sem declarar lacunas. `alterar-pedido.md:17-23` exige `pedido`, mas o nó modela apenas `id` (`odg.yaml:324-345`). `lancar-estoque.md:17-22` documenta `id_deposito`, ausente do request. `pesquisar-pedidos.md:17-37` documenta os filtros referidos pela constraint, mas quase todos não existem no nó. Vários `produces` também não possuem `response_fields` correspondentes. |
| Metadados por endpoint | **FAIL** | `risk`, `papel`, `idempotent`, `auth` e `semantics.when_*` não têm proveniência/âncora própria em nenhum dos 16 nós. `tiny.v2.estoque.obter` foi classificado como `papel: validacao` e “validar saldo antes de criar pedido” (`odg.yaml:229-246`), mas a fonte só o descreve como consulta de estoque (`obter-estoque.md:7-13`); isso é decisão de workflow do N2, não papel nativo documentado. A classificação ainda contradiz `GAP-007`, que diz não haver preview/validador nativo (`odg.yaml:452`). |
| Proveniência e evidência | **FAIL** | Os `default_source` do pedido são marcados `documented`, mas as âncoras citam apenas a descrição do campo, não que o valor possa ser inferido daquele endpoint (`odg.yaml:76-91`). Ações corretivas como “pesquisar ou incluir contato antes” e “consultar estoque e ajustar item” também são marcadas `documented`, embora a fonte só mostre mensagens de erro (`incluir-pedido.md:666-711`). Evidências de exemplos frequentemente citam apenas o título genérico “Exemplo de chamada”, não o trecho concreto. |
| Exemplos reais | **FAIL** | O exemplo central de `pedidos.incluir` não é reprodução de um request da fonte: foi encurtado e “combinado” pelo executor (`odg.yaml:107-112`). A fonte usa três argumentos e `--data-urlencode` com um JSON maior (`incluir-pedido.md:573-616`); o valor no ODG é uma nova string form-encoded não mostrada na fonte. Isso viola “exemplos reais da fonte, nunca placeholders/sínteses”. O placeholder de `pedidos.alterar` foi corretamente rejeitado e virou `GAP-008`. |
| Lacunas | **FAIL** | Omissões não viraram lacuna: campo obrigatório `pedido` em alterar, `id_deposito`, campos citados por constraints, proveniência de `papel`, e constraints indocumentadas dos lançamentos. Todos os 16 nós declaram `idempotent: unknown`, mas só `pedidos.incluir` possui lacuna de idempotência. A regra manda uma lacuna automática para cada aresta com confidence <1; `GAP-012` agrega as 18 sem rastreabilidade individual. Divergências congeladas também ficaram de fora, como `cliente.fone` no layout versus `telefone` nos exemplos (`incluir-pedido.md:59,219,262`) e vocabulários de situação de contato entre páginas. |
| QA — lint/checklist | **FAIL** | A entrega declara 100% de checklist dos quatro endpoints de escrita (`odg.yaml:476-479`), mas `pedidos.lancar_estoque` e `pedidos.lancar_contas` têm `constraints: []` sem lacuna (`odg.yaml:347-385`), e `pedidos.alterar` omite o request obrigatório `pedido`. Não foi entregue log ou linter reproduzível; a checagem citada em `RELATORIO-N1.md` cobre apenas parse, IDs, confiança nominal e presença superficial das chaves. |
| QA — estabilidade da prosa | **INCONCLUSIVO** | Há apenas a declaração de “3 derivações estáveis” (`odg.yaml:480-484`; `RELATORIO-N1.md`), sem as três derivações, comparações ou log. Não é possível confirmar que o procedimento solo com distância de contexto ocorreu. |
| QA — amostragem | **INCONCLUSIVO** | Três endpoints são listados como relidos, mas não há registro da comparação, dos campos verificados ou dos resultados. A taxa declarada supera o mínimo, porém o procedimento não é auditável. |
| Auditoria adversarial externa | **FAIL** | Esta auditoria foi executada externamente e encontrou afirmações sem âncora, omissões e inconsistências que exigiriam remoção para lacuna segundo a própria skill. |
| Renders por domínio | **FAIL** | O YAML tem oito domínios (`contas_receber`, `contatos`, `estoque`, `listas_precos`, `pedidos`, `produtos`, `tabelas`, `vendedores`), mas há cinco arquivos que fundem domínios. Além dos fatos extra-ODG, os renders não apresentam sistematicamente params e arestas inline no formato canônico. Não há renderer entregue para testar duas execuções com diff vazio. |
| Ausência de invenção/hardcode sem fonte | **FAIL** | Há inferências gravadas como `documented`, um `papel: validacao` não documentado, ações corretivas não literais e uma aresta `writes` de marcador que usa self-loop para `pedidos.incluir` (`odg.yaml:443`) em vez de representar o recurso/nó externo. |

## Achados por severidade

### Críticos

1. **Cobertura de inventário materialmente superestimada.** O melhor ground truth congelado lista 129 rotas, enquanto 16 foram modeladas. “100%” mede somente o conjunto previamente selecionado e não satisfaz a Etapa 0. O inventário também não marca os demais endpoints como fora de escopo, stubs ou lacunas.

2. **O modelo máquina-legível não fecha sobre seus próprios campos.** Constraints, `consumes` e `produces` referenciam campos ausentes. O caso mais direto é `pedidos.pesquisar`: uma `AtLeastOne` de 14 filtros sobre um único campo modelado. Um consumidor não consegue validar ou construir o request usando apenas o ODG.

3. **Proveniência obrigatória foi violada de forma sistemática.** Classificações operacionais de endpoint e vários `default_source` não possuem evidência da relação alegada. `papel: validacao` em estoque transforma uma consulta em preflight do workflow sem suporte textual e ultrapassa a fronteira N1/N2.

4. **O request central não é um exemplo real da fonte.** O exemplo de inclusão de pedido é uma síntese abreviada. Como a forma serializada concreta é requisito normativo v3.4, a síntese não pode ser usada como substituto de uma captura literal.

### Altos

1. **A classificação das passadas e confidences está errada.** Pelo menos duas arestas de naming foram contadas como estruturais, comprometendo métricas e lacunas.

2. **O checklist de escrita produz falso positivo.** Listas vazias foram tratadas como metadado preenchido; campos obrigatórios ausentes não foram detectados. O resultado declarado de 100% não se sustenta.

3. **Os renders não são derivados apenas do ODG.** Fatos presentes somente no raw aparecem nos documentos, provando uma segunda fonte manual. A ausência de renderer impede reproduzir e testar idempotência.

4. **Lacunas obrigatórias foram agregadas ou omitidas.** Não há rastreabilidade por aresta, por endpoint com idempotência desconhecida ou por campo ausente. Divergências intra-fonte adicionais também não foram registradas.

5. **Aresta `writes` de marcador está semanticamente corrompida.** O self-loop para `pedidos.incluir` satisfaz o linter de existência, mas não representa um endpoint/recurso de marcador; é hardcode estrutural que engana consumidores do grafo.

### Médios

1. **Ações corretivas de erros estão com proveniência incorreta.** As mensagens são documentadas; as ações sugeridas são inferências razoáveis, mas deveriam ser `inferred` com evidência e estabilidade, ou lacuna.

2. **Referências são parcialmente localizáveis.** As páginas são nomeadas, porém várias evidências citam apenas headings genéricos ou caminhos de campos sem arquivo e âncora textual suficiente.

3. **A taxonomia de domínios não coincide com os renders.** A fusão pode ser editorialmente útil, mas viola o contrato `docs/dominios/<dominio>.md` e impede verificar partição MECE por arquivo.

### Baixos

1. **Terminologia de divergência não segue exatamente a spec.** O YAML usa `divergence-intra-source`; a classificação normativa é `divergencia-intra-fonte`.

2. **A evidência comum de autenticação generaliza demais.** Ela afirma que a mesma frase ocorre “em todas as páginas”, embora ao menos `pesquisar-vendedores.md` use “Identificador da empresa”.

## Prontidão da entrega para o N2

### Permite projetar `cadastrar pedido` sem inventar?

**Não.** Há um esqueleto útil — busca de contato/produto, campos mínimos do pedido, efeitos colaterais e retorno com `pedido.id` —, mas fatos necessários estão ausentes ou já foram inferidos sem rotulagem adequada:

- o preflight de estoque foi inventado como `papel: validacao`;
- bindings/defaults foram marcados `documented` sem evidência da relação;
- a árvore de campos não fecha com as constraints;
- o request concreto central foi sintetizado;
- a semântica de retry/replay permanece desconhecida.

Projetar sobre essas afirmações propagaria invenção do N1 para o contrato N2.

### Permite projetar sem voltar ao raw?

**Não.** O N2 teria de consultar o raw para, no mínimo:

- recuperar o campo obrigatório `pedido` e a estrutura de alteração;
- recuperar `id_deposito` e seu default;
- reconstruir os filtros citados na `AtLeastOne` de pesquisa de pedidos;
- distinguir status global de status por registro;
- obter a forma exata do request com `--data-urlencode` ou definir explicitamente uma serialização equivalente;
- verificar quais afirmações de `papel`, defaults e ações corretivas são documentação versus inferência.

Os próprios renders demonstram esse retorno implícito ao raw ao conterem fatos ausentes do YAML.

### Está sem gaps bloqueantes?

**Não.** `GAP-006` deixa a idempotência da inclusão desconhecida, o que bloqueia a garantia E2E de crash/resume sem duplicação. O erro de duplicidade e `pedidos.pesquisar` sugerem uma estratégia de reconciliação, mas o ODG não documenta garantia de chave, atomicidade nem política de replay. Além disso, há gaps bloqueantes não registrados: serialização exata do request central, campos obrigatórios/referenciados ausentes e provenance de decisões operacionais.

**Gate de entrada no N2:** **FAIL**. O happy path pode ser esboçado, mas não um contrato de tarefa auditável que opere sem voltar ao raw, sem inventar e com as garantias exigidas pelo E2E.

## Limites da auditoria

- Não foi possível confirmar proceduralmente as três derivações de estabilidade nem a amostragem, pois a entrega contém apenas declarações resumidas.
- Não foi possível testar idempotência do render porque nenhum renderer foi entregue.
- Nenhum artefato da bancada foi corrigido ou reescrito; este relatório é a única adição.
