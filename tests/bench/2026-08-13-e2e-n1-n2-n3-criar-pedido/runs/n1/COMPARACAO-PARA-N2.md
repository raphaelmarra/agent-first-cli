# Comparação dos inputs N1 para o N2 — `criar-pedido`

**Data:** 2026-08-13  
**Pergunta:** qual entrega permite ao N2 estruturar `criar-pedido` sem inventar, sem retornar à documentação raw, sem carregar uma lacuna bloqueadora e somente após investigação multi-fonte saturada?  
**Veredito:** **nenhum é suficiente sob os critérios absolutos.** A é o melhor ponto de partida e é semanticamente superior a B, mas não demonstra saturação investigativa antes de declarar todas as lacunas; portanto ainda não autoriza o N2 a fechar `criar-pedido` sem voltar a fontes externas ao pacote. B também não demonstra saturação e, além disso, sofre regressões semânticas próprias. Um híbrido A+B não resolve: é necessária uma nova entrega N1 que preserve A, pesquise as fontes faltantes até saturação e só então consolide o resultado em YAML.

## Regra de decisão

Os quatro gates abaixo são eliminatórios:

1. O N2 não precisa inventar informação.
2. O N2 não precisa voltar à documentação raw.
3. O input não contém lacuna que impeça estruturar o workflow completo de cadastrar pedido.
4. Antes de declarar uma lacuna, o N1 demonstra investigação multi-fonte saturada: encontra a resposta em outra fonte ou registra uma trilha reproduzível que sustenta que ela não é publicamente determinável.

“Workflow completo” não significa que toda incerteza da API precisa estar resolvida. Uma lacuna explicitada e operável pode virar `warning`, pergunta após esgotamento, HITL, parser conservador ou side effect neutralizado. O que reprova é faltar a própria informação necessária para desenhar esse comportamento, ou apresentar inferência como fato.

O contrato consumidor exige um pivot com fecho transitivo e sub-pivots (`skills/projetar-workflow-agent-first/SKILL.md:37-39`), todos os slots de valor e match cruzados com cinco classes de fonte, usando histórico apenas depois de uma blocking-key resolvida (`skills/projetar-workflow-agent-first/SKILL.md:43-45`), side effects neutralizados (`skills/projetar-workflow-agent-first/SKILL.md:46`), correções estruturáveis para erros (`skills/projetar-workflow-agent-first/SKILL.md:50-55`) e varredura exaustiva de lacunas/modelos (`skills/projetar-workflow-agent-first/SKILL.md:58-67`). O envelope confirma que a prévia precisa carregar matches, inferidos com proveniência, side effects neutralizados e lacunas assumidas (`metodologia/nucleo-2/formato/envelope.schema.json:168-235`).

## Resultado dos gates

| Gate eliminatório | A | B |
|---|---|---|
| 1. Sem inventar | **PASSA no conteúdo modelado** — separa `documented`/`inferred`, ancora inferências e registra desconhecidos | **FALHA** — promove default sources, blocking-keys e ações corretivas a `documented` sem evidência correspondente |
| 2. Sem voltar a fontes/raw | **FALHA no critério absoluto** — o pacote é rico, mas lacunas não saturadas exigem nova investigação fora dele | **FALHA** — além de lacunas não saturadas, vários nós são resumos sem erros, constraints, responses ou campos necessários |
| 3. Sem gap bloqueador | **FALHA no critério absoluto** — dá para desenhar uma versão conservadora, mas não provar que é o workflow completo enquanto gaps operativos não forem saturados | **FALHA** — a relação cadastro de contato → pedido desaparece e faltam semânticas necessárias de ER, defaults, erros e parsing |
| 4. Saturação multi-fonte | **FALHA** — há probes e reconciliação, mas o escopo foi limitado e a própria entrega remete inventário completo e validação a fases futuras | **FALHA** — enumera facetas congeladas, mas usa “não está no conjunto congelado” como justificativa de gap e não traz log de saturação por questão |

Nenhum candidato atende a todos os gates. A continua sendo a baseline semântica correta; nenhuma vantagem de formato de B muda esse resultado comparativo.

## Saturação, trilha de fontes e reconciliação

### O que A efetivamente investigou

A tem uma trilha melhor que B em amplitude e transparência. Antes de modelar, testou OpenAPI em três paths (`openapi.json`, `openapi.yaml`, `swagger.json`), verificou `llms.txt`, descobriu o render Markdown oficial por página e congelou Markdown, HTML, `llms.txt` e 129 links de navegação (`tests/tiny/RELATORIO.md:7-14`). Também reconciliou divergências entre páginas e registrou a procedência de aproximadamente 500 campos, 61 arestas, 23 erros, 21 constraints e oito side effects (`tests/tiny/RELATORIO.md:32-39`). Nos dois endpoints corrigidos, a bancada ainda fez auditoria adversarial contra as fontes congeladas e rebaixou três afirmações indevidas (`tests/bench/2026-08-12-n1-v034-exemplo-escrita/execucao/auditoria.md:10-23`).

Isso prova investigação séria do **conjunto escolhido**, mas não saturação pública por lacuna. O briefing proibia conhecimento/fontes fora de `LINKS.md` e instruía transformar o que não estivesse na fonte em lacuna (`tests/tiny/BRIEFING.md:3-22`). O relatório admite que a missão estava limitada a 16 endpoints e que os 129 links da navegação ficaram para uma Etapa 0 futura (`tests/tiny/RELATORIO.md:45-47`). Também deixa arestas e idempotência para validação dinâmica futura (`tests/tiny/RELATORIO.md:45`). Portanto frases como “tabela não incluída nas quatro fontes congeladas” (`tests/bench/2026-08-12-n1-v034-exemplo-escrita/candidato-v034/incluir-pedido.md:329-340`) demonstram ausência no corpus, não ausência pública.

Consequência: A não satisfaz o requisito absoluto de que o N2 jamais volte à fonte. Antes do handoff, o N1 ainda precisa perseguir ao menos tabelas/códigos referenciados, limites, semântica de idempotência/replay, vocabulários divergentes e validação das relações operativas por todas as facetas públicas razoáveis; quando a resposta exigir credencial/tráfego, deve registrar explicitamente “não publicamente determinável” e a busca que levou a isso.

### O que B efetivamente investigou

B lista quatro facetas: Markdown, HTML, navegação e `llms.txt` (`odg.yaml:10-32`) e registra a reconciliação dessas mesmas facetas (`INVENTARIO.md:22`). Isso é uma boa trilha de corpus e B ainda preserva decisões conservadoras, como não validar arestas sem execução e rejeitar placeholder (`RELATORIO-N1.md:18-24`).

Mas B também não mostra saturação por questão. Seus gaps dizem apenas que algo não está “na fonte congelada”, “nas páginas congeladas” ou “no conjunto congelado” (`odg.yaml:445-452`). Não há query log, lista de URLs alternativas consultadas, busca em documentação de versões adjacentes com análise de aplicabilidade, changelog, suporte, SDKs, exemplos oficiais, schemas descobertos, nem critério de parada. A afirmação de 100% de cobertura refere-se às 16 páginas-alvo, não à saturação do assunto (`METRICAS.md:5-16`). Logo B confunde cobertura do corpus pré-selecionado com saturação investigativa.

### Classificação correta das ausências

Em ambos os candidatos, lacunas baseadas apenas no corpus devem ser reclassificadas como **“não resolvida no corpus atual; investigação externa pendente”**, nunca como ausência real. Uma lacuna só pode chegar ao N2 como “não publicamente determinável” quando carregar, no mínimo: facetas consultadas, queries/URLs ou identificadores, resultados negativos/contraditórios, data, aplicabilidade por versão e critério de saturação. Nenhum dos dois artefatos oferece esse registro por lacuna.

## Comparação por dimensão

### Slots, bindings, defaults e blocking-keys

**A — segurança semântica alta.** O modelo corrigido do pivot enumera o request inteiro por grupos. Ele distingue, por exemplo, `numero_pedido_ecommerce` como blocking-key **inferida**, com a rejeição de duplicata documentada mas a associação campo↔dedupe explicitamente inferida (`candidato-v034/incluir-pedido.md:159-169`). Para cliente, somente `cliente.codigo` é chave de pesquisa documentada; `cpf_cnpj` e email são inferidos por naming (`candidato-v034/incluir-pedido.md:172-193`). Para item, `id_produto` e `codigo` são chaves inferidas e quantidade/preço preservam formato decimal (`candidato-v034/incluir-pedido.md:213-225`). O restante dos grupos — pagamento, frete, descontos, observações, vendedor, tributos e pagamentos integrados — também permanece disponível ao N2 (`candidato-v034/incluir-pedido.md:234-273`).

Os modelos de leitura completam os bindings. A pesquisa de contatos declara busca parcial, `cpf_cnpj` como blocking-key, retorno com `id_lista_preco`/vendedor e zero resultados como erro 20 (`tests/tiny/modelos/pesquisar-contatos.md:24-41`, `tests/tiny/modelos/pesquisar-contatos.md:53-68`). A pesquisa de produtos registra busca parcial, lista de preço como blocking-key, preço/unidade/variação no retorno e trata o preço por lista como **candidato inferido**, mantendo a lacuna sobre aplicação no pedido (`tests/tiny/modelos/pesquisar-produtos.md:24-40`, `tests/tiny/modelos/pesquisar-produtos.md:42-70`). O detalhe de produto traz variações, kit, situação e unidade necessários para não selecionar o produto-pai incorreto (`tests/tiny/modelos/obter-produto.md:27-37`, `tests/tiny/modelos/obter-produto.md:41-59`).

**B — conveniência estrutural, mas regressão semântica.** O YAML é parseável e coloca campos diretamente sob `request_fields`, porém reduz o pivot a cerca de vinte entradas e omite famílias inteiras presentes em A: endereço de entrega, parcelas, frete, descontos, observações, marcadores, natureza de operação e pagamentos integrados (`odg.yaml:71-91`, contra `candidato-v034/incluir-pedido.md:196-273`). Isso impede a tabela obrigatória “todos os slots × cinco fontes” sem reabrir a fonte ou tratar campos existentes como inexistentes.

Mais grave, B atribui `provenance: documented` a relações que a evidência citada não documenta:

- `id_lista_preco` recebe `default_source` de pesquisar listas, mas a âncora só diz “Identificador da lista de preços” (`odg.yaml:76`).
- `cliente.cpf_cnpj` vira blocking-key e ganha `default_source` da pesquisa, embora a evidência citada só diga “CPF ou CNPJ”; A classifica essa chave como inferida (`odg.yaml:81`; `candidato-v034/incluir-pedido.md:179`).
- descrição e unidade do item ganham defaults de obter produto, mas as âncoras só descrevem os campos do request (`odg.yaml:86-87`).
- `valor_unitario` ganha default do preço pesquisado como se documentado (`odg.yaml:89`), enquanto A registra expressamente que essa aplicação é uma lacuna (`tests/tiny/LACUNAS.md:18`; `tests/tiny/modelos/pesquisar-produtos.md:65-70`).
- `forma_pagamento` e vendedor recebem default sources cuja relação não é sustentada pelas evidências locais citadas (`odg.yaml:90-91`).

Esses não são apenas rótulos imprecisos: induzem o N2 a aceitar silenciosamente valores que deveriam ser confirmados ou tratados como inferência na prévia.

### Constraints

**A** preserva constraints relacionais detalhadas do pedido: intermediador completo, pagamento integrado completo e precedência `id_vendedor` sobre nome (`candidato-v034/incluir-pedido.md:61-80`). Também preserva constraints completas do cadastro de contato — campos de pessoa física, CRT, endereço de cobrança e vendedor (`candidato-v034/incluir-contato.md:56-80`).

**B** retém quatro constraints no pivot (`odg.yaml:96-100`), mas o cadastro de contato fica reduzido a apenas uma regra CRT (`odg.yaml:170-183`). As demais regras necessárias para construir um sub-pivot de cadastro válido somem. Como elas existem em A, sua ausência em B é regressão, não lacuna inevitável da API.

### Erros, correções e parsing

**A** separa explicitamente condição documentada de ação corretiva inferida no pivot (`candidato-v034/incluir-pedido.md:49-59`). No cadastro de contato faz a mesma separação e registra o caso crítico em que o status global é `OK`, mas um registro interno falha — portanto o parser deve inspecionar cada registro (`candidato-v034/incluir-contato.md:45-54`). Os modelos de leitura também preservam erros acionáveis, incluindo “sem registros” como erro 20 em contatos e produtos (`tests/tiny/modelos/pesquisar-contatos.md:53-61`; `tests/tiny/modelos/pesquisar-produtos.md:52-60`). Isso dá ao N2 material para os dois canais de erro e para `retentar_com`, exigidos pelo consumidor (`skills/projetar-workflow-agent-first/SKILL.md:50-55`; `metodologia/nucleo-2/formato/envelope.schema.json:92-140`).

**B** marca como `documented` a ação corretiva inteira, embora sua evidência seja somente a mensagem/condição de erro (`odg.yaml:101-106`). Essa promoção contradiz diretamente a separação auditada de A. Além disso, vários nós críticos declaram `errors: []`: pesquisar e obter contato (`odg.yaml:126-154`), listas de preço e vendedor (`odg.yaml:248-284`), pesquisar pedido (`odg.yaml:286-303`) e efeitos posteriores (`odg.yaml:347-385`). Em B, “vazio significativo”, falha de autenticação, não encontrado e falha por registro deixam de ser deriváveis sem raw.

### Side effects e classificação de escrita

**A** documenta os três comportamentos perigosos do pivot: atualização de cliente por default, criação automática de marcador e leitura/merge disparada por códigos (`candidato-v034/incluir-pedido.md:28-46`). O campo `atualizar_cliente` traz default `S` e enum `[S,N]`, permitindo ao N2 neutralizá-lo com `N` (`candidato-v034/incluir-pedido.md:172-193`). As arestas `writes` para contato e marcador aparecem no grafo consolidado (`tests/tiny/GRAFO.md:99-110`).

**B** também preserva os side effects em prosa (`odg.yaml:58-70`) e o campo de neutralização (`odg.yaml:82`), o que é um ganho concreto. Contudo, a aresta de escrita para contato aponta `pedidos.incluir → contatos.obter`, um endpoint de leitura (`odg.yaml:442`); isso confunde recurso afetado com operação executável. A autoaresta de marcador (`odg.yaml:443`) tampouco modela um alvo próprio. Para desenhar preview e sub-pivots, a prosa é útil, mas as arestas não são confiáveis como contrato operacional.

### Exemplos serializados

**A** traz forma no fio e payload JSON concreto completo do pedido, incluindo wrappers de itens e parcelas (`candidato-v034/incluir-pedido.md:82-145`). O cadastro de contato também traz o envelope real `contatos[].contato`, o payload completo e a forma distinta de `tipos_contato[]` (`candidato-v034/incluir-contato.md:82-123`). A bancada verificou esses exemplos contra a fonte, byte a byte no pedido, e auditou cerca de 235 afirmações (`tests/bench/2026-08-12-n1-v034-exemplo-escrita/resultados.md:5-7`; `tests/bench/2026-08-12-n1-v034-exemplo-escrita/execucao/auditoria.md:17-23`).

**B** melhora a conveniência ao colocar exemplos como dados YAML (`odg.yaml:107-112`, `odg.yaml:183`), mas o exemplo do pedido é mínimo e não demonstra parcelas, marcadores ou outros wrappers. Ele é suficiente para um smoke test do envelope básico, não para substituir a cobertura serializada de A. Esse é um ganho estrutural real, porém não compensa a perda semântica.

### Arestas e fecho transitivo

**A** contém 61 arestas classificadas por origem/confiança e inclui o caminho do pivot para leitura posterior, estoque e contas (`tests/tiny/GRAFO.md:48-68`), bindings de cliente/produto/lista/vendedor (`tests/tiny/GRAFO.md:70-97`), vocabulários, efeitos colaterais, estoque e — crucialmente — `contatos.incluir → pedidos.incluir` como sequência para cliente ausente (`tests/tiny/GRAFO.md:99-125`). Como todas têm confiança menor que 1, isso fica explicitamente registrado para validação, sem fingir certeza (`tests/tiny/GRAFO.md:129-145`; `tests/tiny/LACUNAS.md:110-113`).

**B** reduz o grafo a 18 arestas (`odg.yaml:425-443`). Ele mantém pesquisas → pedido, pivot → obter/estoque/contas e dois `writes`, mas não contém nenhuma aresta `contatos.incluir → pedidos.incluir`. Assim, embora o nó de inclusão de contato exista (`odg.yaml:156-183`), o N2 não consegue derivar mecanicamente o cadastro de cliente ausente como sub-pivot a partir do fecho exigido pela skill. A única pista restante está numa ação de erro do próprio pivot (`odg.yaml:103`), marcada com proveniência incorreta. Esse é um gap bloqueador para o workflow completo de cadastrar pedido.

Também há inconsistência de orientação/tipo: B usa arestas do produtor para o consumidor rotuladas `consumes` (`odg.yaml:426-438`), mas usa `produces` no mesmo sentido para saídas do pivot (`odg.yaml:439-441`). A consegue expressar a semântica por tabelas, embora seu formato Markdown exija leitura e reconciliação.

### Lacunas e proveniência

**A** oferece uma lista-mestra extensa e operacional: gaps globais, idempotência, defaults, filtros, divergências de schema/vocabulário, erros indocumentados e validação de arestas (`tests/tiny/LACUNAS.md:6-22`, `tests/tiny/LACUNAS.md:64-88`, `tests/tiny/LACUNAS.md:90-113`). As versões corrigidas acrescentam lacunas específicas sem perder detalhe, como telefone `fone` versus `telefone`, replay sem número de e-commerce e condição de pagamentos integrados (`candidato-v034/incluir-pedido.md:325-341`). Isso permite ao N2 fazer a varredura de warnings exigida, sem consultar raw.

**B** consolida apenas quinze gaps (`odg.yaml:445-460`; render em `LACUNAS.md:5-19`). Alguns são bons e conservadores — idempotência desconhecida, ausência de preflight, vocabulário de situação divergente e saldo reservado. Porém somem gaps operativos já conhecidos em A: busca parcial/ambiguidade de contato e produto, comportamento de zero resultados, fonte não confirmada de `valor_unitario`, parsing por registro, dedupe do cadastro de contato, tabelas de códigos e divergências adicionais. O relatório de B afirma checklist de escrita com 100% por “valor ou gap” (`METRICAS.md:14-16`), mas essa métrica não detecta afirmações sobre defaults nem lacunas omitidas.

A procedência de A foi ainda adversarialmente revisada: três afirmações sobre dedupe/idempotência caíram de `documented` para `inferred`, e uma lacuna foi adicionada (`tests/bench/2026-08-12-n1-v034-exemplo-escrita/execucao/auditoria.md:10-23`). B reincide exatamente na classe de erro que a bancada corrigiu, ao aplicar `documented` de forma ampla a defaults, match roles e ações.

### Formato machine-readable

**B vence apenas nesta dimensão.** Há uma fonte única `odg.yaml`, com escopo, fontes, nós, arestas, lacunas e métricas (`odg.yaml:1-44`, `odg.yaml:425-484`); o próprio relatório confirma parse e integridade referencial (`RELATORIO-N1.md:26-40`). Isso reduz custo de parsing e favorece travessia determinística.

**A é estruturalmente inconveniente.** O grafo e a lista-mestra estão em Markdown, os metadados vivem em modelos separados e os dois endpoints corrigidos usam IDs mais longos que os IDs abreviados do grafo (`candidato-v034/incluir-pedido.md:286-323`; `tests/tiny/GRAFO.md:52-67`). O N2 precisa fazer uma reconciliação mecânica entre esses artefatos. Essa é uma dívida real frente à arquitetura de fonte única YAML, mas não exige raw nem invenção: toda a informação necessária está no pacote A.

## Regressões e ganhos concretos de B

### Ganhos

- Fonte única YAML parseável, com 16 nós e integridade referencial verificada (`RELATORIO-N1.md:30-38`).
- Exemplos serializados diretamente em propriedades de dados (`odg.yaml:107-112`, `odg.yaml:183`).
- `writes`, `papel`, `risk`, fontes e gaps no mesmo documento (`odg.yaml:44-70`, `odg.yaml:445-460`).
- Conservadorismo explícito em idempotência e validação dinâmica (`odg.yaml:53`, `odg.yaml:451-457`).

### Regressões eliminatórias

- Cobertura do pivot reduzida, impedindo a matriz completa de slots (`odg.yaml:71-91`).
- Defaults e blocking-keys apresentados como documentados sem evidência que sustente a relação (`odg.yaml:76-91`).
- Ações corretivas inferidas rotuladas como documentadas (`odg.yaml:101-106`).
- Erros e constraints removidos de vários endpoints que em A os possuem (`odg.yaml:126-154`, `odg.yaml:248-321`).
- Cadastro de contato drasticamente truncado e sem regras necessárias ao sub-pivot (`odg.yaml:156-183`).
- Aresta `contatos.incluir → pedidos.incluir` ausente; portanto o fecho não deriva o sub-pivot de cliente (`odg.yaml:425-443`).
- Lista de lacunas muito menor por omissão, não por resolução (`odg.yaml:445-460`).
- Auditoria adversarial ainda pendente (`odg.yaml:9`; `RELATORIO-N1.md:38-40`), enquanto os dois modelos corrigidos de A passaram pela auditoria registrada (`tests/bench/2026-08-12-n1-v034-exemplo-escrita/execucao/auditoria.md:1-23`).

## Veredito final

**Nenhum dos dois pode ser entregue ao N2 como input suficiente sob os critérios absolutos.** A é o artefato que deve ser preservado como baseline semântica, porque permite desenhar uma versão conservadora e torna as incertezas visíveis; porém não demonstra que a investigação pública foi saturada. Declarar suas lacunas como finais faria o N2 depender de uma ausência ainda não provada.

**Não escolher B como input autônomo.** Apesar do YAML bem organizado, B falha nos gates: contém inferências promovidas a fatos, omite informação que força retorno ao raw, perde a aresta/sub-pivot de cadastro do cliente e não satura as ausências. Usá-lo como verdade faria o N2 parecer mais automatizável exatamente porque as ressalvas desapareceram.

**Um híbrido A+B não é suficiente.** A próxima entrega precisa: (1) partir de A; (2) abrir uma investigação N1 por cada lacuna operativa, incluindo fontes públicas além do corpus congelado; (3) registrar saturação ou “não publicamente determinável”; (4) reconciliar divergências; (5) transportar o resultado para uma fonte única YAML; e (6) passar auditoria adversarial de equivalência. B pode fornecer somente o molde estrutural, nunca substituir fatos de A nos pontos conflitantes. Até isso ocorrer, a falta de machine-readability de A é custo operacional; a falta de semântica e de saturação de B é risco de correção.
