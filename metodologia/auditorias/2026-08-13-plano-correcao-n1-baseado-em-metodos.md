# Plano de correção integral do Núcleo 1 baseado em métodos

**Data:** 2026-08-13  
**Escopo:** corrigir o contrato `skill N1 + tarefa + URL oficial inicial → odg.yaml consumível pelo N2`  
**Base empírica:** duas execuções reprovadas em 2026-08-13, bancada v3.4, bancada de escala sem resultado e postmortem 0004  
**Status:** proposta de correção; não altera retroativamente skill, spec ou bancadas

## 1. Resultado executivo

**Isso pode ser corrigido de tal forma para chegar no melhor resultado, baseado em um stack mínimo de Situational Method Engineering, protocolo de pesquisa auditável com saturação, contrato orientado pelo consumidor, representação canônica com proveniência por campo e verificação independente orientada por avaliações.**

O problema não é falta de mais instruções sobre a Tiny. O N1 foi promovido sem um contrato completo do produto, sem condição operacional de parada da pesquisa e sem uma prova executada pelo seu consumidor real. A correção deve fazer quatro coisas, nesta ordem:

1. derivar do N2 o contrato mínimo que o `odg.yaml` precisa garantir;
2. tornar a pesquisa uma fila auditável que só para por saturação ou bloqueio comprovado;
3. expressar inventário, fontes, endpoints, resolvers, relações, exemplos e gaps numa única representação canônica;
4. separar conformidade do N1 de prontidão para o N2 e submeter ambas a auditor independente e múltiplas execuções.

O stack é deliberadamente pequeno. A Situational Method Engineering governa a composição; um protocolo de busca resolve descoberta e parada; Consumer-Driven Contracts define suficiência; Canonical IR + schema + source map tornam a saída verificável; IV&V independente + Eval-Driven Development medem fidelidade e repetibilidade. Os demais nomes deste documento são alternativas, complementos ou métricas, não novas “metodologias”.

Não é necessário criar agora um pipeline determinístico de extração, matching ou renderização. A pesquisa, a interpretação e o enriquecimento continuam semânticos, executados pelo agente a partir de Markdown/HTML e registrados em YAML. O único automatismo indispensável após estabilizar o contrato é validar estrutura e referências do `odg.yaml` contra schema e invariantes; isso testa a entrega, não substitui o trabalho semântico.

## 2. Classificação do problema e fronteiras

### 2.1 Natureza

| Eixo | Classificação |
| --- | --- |
| Unidade de análise | método executável por agente e seu produto de dados, o `odg.yaml` |
| Fase | redesenho, verificação e promoção de uma skill já considerada oficial |
| Problema | contrato incompleto e processo com falso sinal de conclusão |
| Incerteza | alta na descoberta de fontes e semântica; baixa no consumidor e no resultado esperado |
| Acoplamento | forte: defeito no N1 contamina N2 e N3 |
| Reversibilidade | artefatos de desenvolvimento são reversíveis; promoção equivocada e execução de escrita são materialmente arriscadas |
| Evidência disponível | duas falhas completas, patch test v3.4, postmortem e especificações locais |
| Saída requerida | skill autocontida, spec normativa, contrato canônico do ODG e bancada consumer-driven |
| Proporcionalidade | tier 3: rastreabilidade, gate independente e resultados negativos preservados |

### 2.2 Fronteiras de responsabilidade

- O N1 descobre, reconcilia e modela fatos da API para uma tarefa-alvo. Não desenha a sequência final do workflow.
- O N2 recebe somente `odg.yaml`. Não consulta raw, não corrige o N1 e não inventa bindings, defaults ou políticas da API.
- A spec é a referência normativa de desenvolvimento. O executor de bancada recebe apenas a skill revisada, a tarefa e a URL inicial; portanto, toda regra necessária em runtime precisa estar na própria skill.
- Um gap legítimo não reprova automaticamente a conformidade N1. Ele bloqueia o handoff quando seu impacto impede o N2 de operar com segurança.
- `documented`, `inferred` e `validated` são estados epistemológicos diferentes. Proveniência prova origem, não verdade nem adequação ao consumidor.
- A descoberta pode seguir links e superfícies oficiais alcançáveis a partir da URL inicial. Ampliar para fonte comunitária, tráfego ou runtime exige autoridade explicitamente permitida e fica registrado no ledger.
- Credencial e execução real não podem ser simuladas. Quando forem a única forma de resolver uma garantia, o resultado correto é `PRONTIDAO_N2=BLOCKED` com experimento de desbloqueio.

## 3. Cadeia causal: causa, método e prova

| Causa | Falha observada | Método selecionado | Mecanismo causal | Mudança na skill/spec | Artefato | Gate ou teste | Evidência de fechamento |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Produto foi definido pelo produtor | auxiliares superficiais e N2 obrigado a voltar ao raw | Consumer-Driven Contracts (CDC), adaptado | o consumidor declara fatos e invariantes necessários antes do produtor modelar | matriz normativa `necessidade N2 → campo ODG → evidência → severidade` | contrato de consumo N1→N2 | agente N2 isolado recebe só o ODG | workflow completo sem raw, invenção ou gap bloqueante |
| Skill dependia implicitamente da spec | execução skill-only perdeu schema, invariantes e gates | SME + method-fragment interface | cada fragmento declara trigger, inputs, procedimento, output e verificação | skill passa a conter o roteiro operacional completo; spec deixa de ser input runtime | skill autocontida | busca por referências locais obrigatórias + execução em diretório isolado | executor age sem ler spec ou arquivo do projeto |
| Pesquisa sem fila nem parada | links relevantes da própria raiz não foram abertos | protocolo de pesquisa auditável + citation/link chaining + saturation rule | candidatos entram em fila; exclusões e expansões são registradas; parada depende de ganho marginal nulo | rotina de descoberta, expansão e duas passadas sucessivas sem mudança material | `inventory.candidates`, `research_ledger`, `saturation` no ODG | auditor refaz amostra e encontra todos os candidatos classificados | nenhuma página pertinente conhecida ficou sem decisão |
| Denominador escolhido pelo executor | 16 páginas viraram “100%” apesar de 129 rotas | protocolo de pesquisa + coverage accounting | denominador nasce da superfície reconciliada, não do conjunto processado | fórmula de cobertura e matriz candidato/estado obrigatórias | inventário embutido no ODG | recomputar cobertura a partir da lista de candidatos | numerador e denominador reproduzíveis |
| YAML livre e metadados espalhados | campos ausentes, exemplo externo e renders com fatos extras | Canonical IR + JSON Schema + Source Map | uma representação versionada exclui formas inválidas e liga cada afirmação à fonte | schema canônico enriquecido + invariantes referenciais | `odg.yaml`, schema e mapa de proveniência embutido | validação estrutural, referencial e de fonte única | zero referência quebrada e zero fato operativo apenas fora do ODG |
| Checklist mediu presença | listas vazias e gaps genéricos geraram 100% | Contract-Based Design + IOPE/Resolver Contract | suficiência é expressa por precondições, inputs, outputs, efeitos e outcomes | contrato completo para todo endpoint do fecho, incluindo resolvers | nós endpoint e resolver completos | montagem simulada de cada chamada usando só o ODG | nenhum parâmetro, binding ou outcome implícito |
| Auditoria verificou fonte, não intenção | artefato podia ser fiel em partes e inútil para N2 | IV&V independente | verificação testa conformidade; validação testa necessidade operacional | dois vereditos e auditores sem raciocínio compartilhado | relatórios externos imutáveis | source audit + consumer audit | `CONFORMIDADE_N1` e `PRONTIDAO_N2` justificados separadamente |
| Patch test promoveu capacidade global | v3.4 provou exemplo em dois endpoints, não o produto | Eval-Driven Development | mudanças só promovem após regressão na tarefa integral e repetição | promoção condicionada a suíte completa e segunda API/tarefa | bancada versionada, resultados de todas as amostras | múltiplos executores, baseline/candidato e casos negativos | taxa de passagem e dispersão publicadas; falhas preservadas |
| Uma amostra de IA virou confiabilidade | qualidade da execução foi confundida com capacidade da skill | repetição independente + métricas de passagem | estima variância comportamental e revela defeitos sistemáticos | N≥5 na consolidação, independência de contexto | cinco saídas por braço/caso | hard gates por execução e agregação posterior | nenhuma mediana esconde falha eliminatória |
| Domínio exigia garantia ausente | idempotência, escaping e arestas ficaram “unknown” sem plano de resolução | Goal/Operation Contract + State Reconciliation | gap declara impacto, autoridade faltante e experimento que produz prova | protocolo `BLOCKED → experimento → evidência → PASS` | gap estruturado e runtime trace, quando autorizado | experimento em sandbox com read-back | garantia documentada/validada ou bloqueio honesto |

## 4. Longlist tipada e comparação por papel

As comparações abaixo só ocorrem entre objetos do mesmo papel. Um schema não “vence” uma metodologia; uma métrica não compete com uma auditoria.

### 4.1 Backbone

| Candidato | Tipo | Quando usar | Quando não usar | Fit | Decisão |
| --- | --- | --- | --- | --- | --- |
| Situational Method Engineering (SME) | meta-disciplina de construção de métodos | o próprio método precisa ser corrigido combinando fragmentos com interfaces explícitas | existe procedimento único pronto e adequado | alto: este é exatamente um problema de engenharia da skill | selecionado |
| DMAIC | lifecycle de melhoria de processo | processo estável tem defeitos mensuráveis e causas a controlar | contrato e processo ainda não estão corretamente definidos | médio: útil como linguagem de melhoria, mas não fecha as interfaces | rejeitado |
| V-Model | lifecycle de V&V | níveis estáveis de decomposição têm testes correspondentes | trabalho exploratório de pesquisa precisa iterar | médio: inspira rastreabilidade, mas seria backbone pesado | rejeitado |
| ISO/IEC/IEEE 12207 | padrão de lifecycle | governança completa do ciclo de software é necessária | correção localizada de uma skill | baixo por overhead | rejeitado |

### 4.2 Especialistas

| Candidato | Tipo | Quando usar | Quando não usar | Fit | Decisão |
| --- | --- | --- | --- | --- | --- |
| Protocolo de pesquisa auditável + link chaining + saturation rule | método local composto de busca e parada | superfície é aberta, fontes divergem e ausência precisa ser provada | corpus fechado e completo já existe | máximo | selecionado |
| Consumer-Driven Contracts | prática de contrato de integração | suficiência do produtor deve ser definida pelo consumidor | sem consumidor identificável ou sem interface estável | máximo; N2 é consumidor explícito | selecionado, adaptado sem Pact |
| Contract-Based Design + IOPE/Resolver Contract | família de contratos | operações e resolvers precisam de inputs, precondições, outputs e efeitos explícitos | schema sintático basta | máximo nos auxiliares | incorporado ao CDC, não contado como backbone separado |
| PRISMA / PRISMA-S | guideline de relato | uma revisão de literatura precisa reportar busca sistemática | usar checklist como método de descoberta de documentação de API | parcial; somente fragmentos de ledger e transparência | não selecionado como método |
| PRESS | revisão de estratégia de busca | queries de bases bibliográficas de alto risco precisam de peer review | navegação por catálogo oficial e links de API | baixo | rejeitado |
| FMEA | análise de falhas | modos de falha de componentes/processos precisam ser enumerados | falha principal é contrato incompleto já observado | médio; duplicaria o postmortem | rejeitado |

### 4.3 Representação

| Candidato | Tipo | Quando usar | Quando não usar | Fit | Decisão |
| --- | --- | --- | --- | --- | --- |
| Canonical Intermediate Representation em YAML | padrão arquitetural/artefato | múltiplas fontes precisam virar um único modelo analisável | IR não consegue expressar incerteza e origem | máximo | selecionado |
| JSON Schema Draft 2020-12 | linguagem de validação | estrutura, requiredness e vocabulários precisam ser verificáveis | provar verdade, efeitos ou integridade referencial sozinho | alto | selecionado como contrato estrutural complementar |
| Source Map / Field Provenance, perfil local inspirado em W3C PROV | artefato de rastreabilidade | cada fato precisa apontar para fonte, transformação e estado | ontologia RDF completa não traz benefício | máximo no perfil leve | selecionado |
| OpenAPI | especificação de API | o provedor possui contrato HTTP completo | representar investigação, gaps, fecho e múltiplas fontes | parcial; fonte de entrada, não IR do N1 | rejeitado como saída canônica |
| Arazzo | especificação de workflow | sequências de chamadas já estão definidas | modelar API antes de o N2 projetar workflow | fora da fronteira N1 | rejeitado |
| W3C PROV-O completo | ontologia de proveniência | interoperabilidade RDF entre sistemas é requisito | ledger YAML local é suficiente | overhead desproporcional | rejeitado; usa-se apenas o modelo entidade–atividade–agente como inspiração |

### 4.4 Assurance

| Candidato | Tipo | Quando usar | Quando não usar | Fit | Decisão |
| --- | --- | --- | --- | --- | --- |
| IV&V independente adaptada | governança de assurance | produtor não pode aprovar o próprio artefato e consequências downstream são materiais | “independência” não dá evidência ou acesso técnico ao auditor | máximo | selecionado |
| Eval-Driven Development | prática de engenharia de sistemas de IA | prompts/skills variam e decisões de promoção exigem evals da tarefa | um benchmark público ou uma execução final é tratado como prova | máximo | selecionado como rotina de promoção |
| Golden/snapshot test | teste de regressão | saídas complexas estáveis precisam detectar mudanças | snapshot antigo é assumido correto | médio; só para render e exemplos literais | complementar, não gate semântico principal |
| Property-based testing | teste generativo | invariantes têm geradores úteis | o problema principal ainda é contrato semântico | baixo nesta fase | adiado |
| LLM-as-judge | técnica de avaliação | rubricagem subjetiva é calibrada contra oracle | juiz compartilha viés e vira ground truth | médio para triagem, insuficiente para gates | somente apoio; nunca oracle único |

### 4.5 Métricas

| Métrica | Mede | Risco de gaming | Contramedida |
| --- | --- | --- | --- |
| taxa de PASS por execução | repetibilidade da skill | esconder severidade sob média | hard gates por execução antes da agregação |
| cobertura de candidatos | disciplina de inventário | escolher denominador pequeno | denominador = ledger reconciliado auditável |
| cobertura de contrato do fecho | endpoints e campos invocáveis | contar chave vazia como preenchida | suficiência demonstrada por consumer test |
| cobertura de proveniência | fatos com âncora localizável | citar heading genérico | auditor localiza trecho e testa a relação alegada |
| taxa de retorno ao raw pelo N2 | autonomia do consumidor | N2 inventar silenciosamente | acesso ao raw tecnicamente proibido e trajetória auditada |
| gaps bloqueantes | prontidão real | reclassificar impacto para melhorar número | auditor consumidor decide impacto com cenário concreto |
| escape rate | defeitos encontrados depois da promoção | subnotificação | preservar incidentes e transformá-los em regressão |

## 5. Stack mínimo selecionado e operacionalização

### 5.1 Situational Method Engineering — backbone

**Isso pode ser corrigido de tal forma que cada parte do N1 tenha trigger, pré-condição, procedimento, produto, verificação e consumidor, porque SME exige composição explícita de fragmentos; a prova será uma matriz sem saída órfã nem requisito sem gate.**

- **Usar quando:** a coisa corrigida é uma metodologia/skill e nenhum método pronto cobre descoberta, modelagem e handoff.
- **Não usar quando:** um único procedimento normativo já atende o contexto sem tailoring.
- **Pré-condições:** objetivo, consumidor, falhas observadas e restrições conhecidos; todos existem neste caso.
- **Procedimento adaptado:** enquadrar o contrato; selecionar somente fragmentos que fecham falhas; definir interface de cada um; aplicar teste de subtração; versionar; verificar numa bancada integral.
- **Output:** arquitetura do método N1 e matriz requisito–artefato–gate.
- **Consumidor:** autores da spec e da skill.
- **Verificação:** nenhuma regra runtime pode depender de documento não injetado; nenhum fragmento existe sem produto e teste.
- **Custo:** baixo a médio, concentrado no redesenho, não em cada execução.

### 5.2 Protocolo de pesquisa auditável com saturação — especialista

**Isso pode ser corrigido de tal forma que uma lacuna só seja declarada depois de esgotar uma fila registrada de fontes e candidatos, porque search protocols, link chaining e saturation rules exigem cobertura e critério marginal de parada; a prova será o ledger completo e duas expansões sucessivas sem mudança no fecho, nos gaps ou nos controles de risco.**

- **Usar quando:** a entrada é uma URL inicial e a superfície não é conhecida.
- **Não usar quando:** uma spec completa, versionada e autorizada é comprovadamente o universo fechado.
- **Pré-condições:** URL inicial, tarefa-alvo, regra de autoridade das fontes e acesso de leitura.
- **Procedimento adaptado:**
  1. registrar a URL inicial e todas as superfícies descobertas: índices, links, `.md`, OpenAPI, `llms.txt`, navegação e referências em prosa;
  2. criar fila de candidatos, cada um com estado `pendente | visitado | modelado_profundo | stub_externo | excluido | lacuna_acesso`;
  3. expandir por quatro famílias: índice/navegação, dependências de campos, condições/erros/side effects e necessidades do consumidor;
  4. reconciliar duplicatas e divergências, preservando linhagem;
  5. repetir a expansão após modelar o fecho e após revisar gaps;
  6. parar somente após duas expansões completas sucessivas sem novo endpoint do fecho, nova evidência que mude contrato/gap ou novo controle de risco;
  7. para ausência material, registrar consultas, páginas e evidência negativa; um registro só refuta a existência se sua cobertura para aquele atributo for demonstrada.
- **Output:** inventário, ledger de fontes/buscas, prova de saturação e gaps estruturados, todos embutidos no ODG.
- **Consumidor:** modelagem do fecho e auditor de conformidade.
- **Verificação:** auditor seleciona todos os links da raiz e amostra links de cada página; candidato pertinente sem classificação reprova.
- **Custo:** médio; proporcional ao fecho da tarefa, sem modelar profundamente a API inteira.

### 5.3 Consumer-Driven Contracts + resolver/operation contracts — especialista

**Isso pode ser corrigido de tal forma que a profundidade de cada endpoint seja determinada pelo que o N2 precisa invocar, porque CDC faz o consumidor declarar suas expectativas e Operation/Resolver Contracts exigem inputs, precondições, outputs, efeitos e ambiguidade; a prova será um N2 isolado construir o workflow apenas do `odg.yaml`.**

- **Usar quando:** existe consumidor concreto e o provider pode produzir estrutura aparentemente válida, porém insuficiente.
- **Não usar quando:** semântica não pode ser reduzida a contrato verificável ou consumidor/produtor mudam atomicamente sem fronteira.
- **Pré-condições:** tarefa `cadastrar pedido`, skill N2 e definição de “sem inventar, sem raw, sem bloqueio”.
- **Procedimento adaptado:**
  1. N2 declara necessidades de task kit: pivot, resolvers, read-back, duplicata, inputs, outputs, constraints, risco e gaps;
  2. cada necessidade vira caminho obrigatório do schema ODG e invariante;
  3. N1 descobre endpoints pelo fecho, não por lista prévia;
  4. todo endpoint do fecho recebe contrato invocável completo;
  5. todo resolver declara goal, query bindings, blocking keys, evidence, ambiguidade, paginação e outcomes;
  6. o consumer test tenta produzir o contrato N2 com acesso somente ao ODG e registra qualquer retorno ao raw ou inferência sem suporte.
- **Output:** matriz de consumo, nós/arestas fechados e relatório do consumer test.
- **Consumidor:** N2 e gate de prontidão.
- **Verificação:** zero leitura raw, zero campo implícito e zero gap bloqueante.
- **Custo:** médio, mas elimina retrabalho downstream.

### 5.4 Canonical IR + JSON Schema + provenance map — representação

**Isso pode ser corrigido de tal forma que nenhum fato operacional necessário exista fora do `odg.yaml`, porque Canonical IR normaliza fontes heterogêneas, JSON Schema exclui estruturas inválidas e source maps ligam cada campo à origem; a prova será validação estrutural/referencial e comparação dos renders contra o IR.**

- **Usar quando:** múltiplas fontes e inferências alimentam uma saída máquina-legível.
- **Não usar quando:** o IR vira segunda verdade sem versão ou não consegue expressar incerteza.
- **Pré-condições:** vocabulário de nós, campos, arestas, fontes, evidências e gaps aprovado semanticamente.
- **Procedimento adaptado:** definir primeiro em Markdown/YAML os significados e invariantes; congelar um exemplo completo; então codificar o schema Draft 2020-12; adicionar regras referenciais que o schema puro não cobre; embutir exemplos, ledger, métricas e prova de render no ODG.
- **Output:** `odg.yaml` versionado e schema canônico. O perfil de provenance fica em YAML com `source_id`, URL, captura, locator, excerpt, claim status e transformation; não exige RDF.
- **Consumidor:** N2, renderer e auditor.
- **Verificação:** parse/schema, referências campo-a-campo, mutações negativas e render 2× idêntico sem fatos extras.
- **Custo:** médio uma vez; baixo por execução.

### 5.5 IV&V independente + Eval-Driven Development — assurance

**Isso pode ser corrigido de tal forma que o executor não aprove sua própria interpretação e que uma boa amostra não seja confundida com confiabilidade, porque IV&V exige independência técnica e evidência objetiva, enquanto Eval-Driven Development exige avaliações específicas da tarefa e regressão; a prova será o conjunto preservado de execuções e dois vereditos externos por artefato.**

- **Usar quando:** erros podem contaminar escrita downstream e a execução é estocástica.
- **Não usar quando:** o auditor compartilha raciocínio/contexto ou apenas repete o checklist do executor.
- **Pré-condições:** cenário congelado, rubric, oracles e separação de contextos.
- **Procedimento adaptado:** executor produz ODG; auditor de fonte avalia fidelidade/saturação; auditor consumidor roda N2 isolado; coordenador agrega somente depois dos hard gates; falhas ficam imutáveis; consolidação usa N≥5 execuções.
- **Output:** auditorias de conformidade, prontidão, métricas e decisão de promoção.
- **Consumidor:** mantenedor da skill e ciclo de aperfeiçoamento.
- **Verificação:** auditor não vê raciocínio nem autoavaliação do executor; gabarito não é produzido pelo mesmo agente; resultados negativos permanecem.
- **Custo:** alto na consolidação, baixo em smoke tests; justificado pelo risco de propagação N1→N3.

## 6. Alternativas rejeitadas e teste de subtração

### 6.1 Alternativas sérias rejeitadas

- **DMAIC:** a cadeia Define–Measure–Analyze–Improve–Control é coerente, mas não especifica descoberta de fontes, contrato consumidor/produtor ou representação. Acrescentaria cerimônia sem uma capacidade exclusiva.
- **V-Model completo:** a correspondência requisito–teste é útil e foi absorvida na matriz de rastreabilidade; adotar o lifecycle inteiro restringiria cedo uma atividade ainda exploratória.
- **PRISMA/PRISMA-S como método:** são guidelines de relato de revisão, não um método para navegar documentação de API. Aproveitam-se transparência, ledger e exclusões; alegar conformidade seria incorreto.
- **Pact como ferramenta:** CDC é adequado, mas Pact testa interações de software provider/consumer. Aqui o “provider” é um artefato de conhecimento; um agente N2 isolado é o consumer test correto. Introduzir broker/tooling não agrega prova.
- **OpenAPI como saída:** descreve operações HTTP, mas não cobre satisfatoriamente pesquisa, provenance, divergências, resolvers, gaps e política de fecho. Pode ser fonte, não substituto do ODG.
- **W3C PROV completo:** o modelo de proveniência é relevante; RDF/OWL é custo sem requisito de interoperabilidade. Um perfil YAML local basta.
- **FMEA/HAZOP:** os modos de falha já foram observados em duas execuções e postmortem. Podem voltar quando surgirem riscos novos; não fecham o contrato atual.
- **pipeline determinístico de extração/matching:** automatizar antes de estabilizar semântica cristalizaria o contrato errado. Nesta correção, só validação de schema e integridade é indispensável.

### 6.2 Teste de subtração

| Elemento removido | Capacidade material perdida | Pode remover? |
| --- | --- | --- |
| SME | fragmentos voltam a ser uma lista sem interfaces e critérios de tailoring | não |
| protocolo de pesquisa/saturação | “não achei” volta a ser conclusão subjetiva; links pertinentes escapam | não |
| CDC + resolver contracts | producer volta a escolher profundidade; YAML pode passar sem servir ao N2 | não |
| Canonical IR + schema + provenance | fatos se espalham, referências quebram e origem não é auditável | não |
| IV&V + evals repetidas | autoavaliação e amostra única voltam a sustentar promoção | não |
| PRISMA, Pact tool, PROV-O, V-Model completo | nenhuma capacidade exclusiva do problema se perde | sim; por isso foram rejeitados |

## 7. Plano de correção ordenado

### Etapa 1 — congelar o contrato do consumidor

1. Criar na spec uma seção normativa `Contrato N1→N2` com a matriz de necessidades da tarefa e os dois vereditos.
2. Definir que o único input operacional do N2 é `odg.yaml`.
3. Transformar cada necessidade da skill N2 em campo ou invariante do ODG: pivot, resolvers, slots, bindings, defaults, constraints, errors, risk, side effects, duplicata e read-back.

Esse contrato **ainda não existe** no projeto. A skill N2 descreve necessidades em prosa, mas não há hoje schema N1→N2 que as torne completas ou verificáveis. A correção deve criar esse contrato, não documentá-lo como se já estivesse implementado.

**Isso pode ser corrigido de tal forma que o N1 pare de decidir sozinho o que é “completo”, porque CDC exige que a expectativa pertença ao consumidor; a prova será o consumer test isolado.**

### Etapa 2 — definir semanticamente o ODG canônico

1. Escrever o modelo e um exemplo completo em YAML, com comentários normativos em Markdown.
2. Incluir blocos obrigatórios: `contract`, `target_task`, `closure_policy`, `inventory`, `sources`, `search_ledger`, `nodes`, `edges`, `gaps`, `render_proof`, `metrics`, `verdict_claims`.
3. Definir invariantes campo-a-campo e estados epistemológicos.
4. Depois de o exemplo sobreviver à revisão N2, codificar JSON Schema Draft 2020-12 e regras referenciais mínimas.

Não escrever extrator, matcher ou renderer novo nesta etapa. O agente continuará pesquisando e preenchendo semanticamente. O validator pode ser ferramenta de prateleira; regras referenciais podem inicialmente ser uma auditoria semântica explícita na bancada. Script próprio só entra quando a estrutura estabilizada mostrar repetição mecânica indispensável.

### Etapa 3 — instituir pesquisa e fecho

1. A URL inicial gera a primeira fila; nenhum endpoint é pré-selecionado.
2. Cada candidato recebe estado e justificativa.
3. A tarefa gera questões de fecho: inclusão, resolução de cliente/produto e demais referências efetivamente usadas, duplicata/reconciliação e read-back.
4. Campos e prosa geram novas buscas.
5. Gaps geram uma última rodada dirigida.
6. Duas expansões sucessivas sem mudança material encerram a pesquisa; acesso bloqueado encerra apenas como `lacuna_acesso`.

### Etapa 4 — tornar todo nó do fecho invocável

1. Aplicar o mesmo contrato completo ao pivot e aos auxiliares.
2. Proibir `key_inputs`/`key_outputs` como substituto de fields tipados.
3. Resolver bindings com evidência da relação, não apenas da existência dos campos.
4. Diferenciar `papel` nativo documentado de uso que o N2 pode fazer de uma busca.
5. Exigir outcomes `sucesso | vazio | erro`, envelope e paginação para resolvers.

### Etapa 5 — fechar proveniência, erros, exemplos e gaps

1. Cada claim material aponta para `source_id + locator + excerpt`, com estado e transformation.
2. `documented` só vale quando o trecho sustenta a relação alegada; plausibilidade vira `inferred`, e inferência material exige procedimento e confidence.
3. Em erros, condição e ação têm proveniências independentes. Mensagem documentada não documenta a correção.
4. Exemplo real e envelope/serialização ficam embutidos. Tradução ou composição é rotulada, nunca `documented`.
5. Todo gap registra buscas, evidência negativa, impacto e bloqueio por tarefa.

### Etapa 6 — substituir checklist por gates

1. Gate estrutural: schema e referências.
2. Gate de fonte única: nenhum fato operativo existe só em relatório/render.
3. Gate de conformidade: pesquisa saturada e claims fiéis.
4. Gate consumidor: N2 isolado conclui sem raw/invenção/gap bloqueante.
5. Gate de repetibilidade: múltiplas execuções independentes.

### Etapa 7 — reescrever a skill, depois testar

- A spec contém justificativa, semântica completa e evolução.
- A skill contém somente o procedimento executável autocontido, formato mínimo obrigatório, regras de parada e gates que o executor consegue aplicar.
- A skill não manda ler a spec.
- A skill não ensina detalhes da Tiny; injeta método e entrega esperada.
- Exemplos de schema ficam genéricos e curtos; o exemplo completo normativo pode acompanhar a spec e a bancada, não o prompt do executor.

## 8. Matriz de fechamento de todos os gaps

| Gap | Ação exata | Artefato | Gate | Teste/prova |
| --- | --- | --- | --- | --- |
| skill não autocontida | mover todas as regras runtime indispensáveis para a skill e remover leitura obrigatória da spec | skill revisada | executor sem acesso ao repo | execução recebe só skill+URL+tarefa e não solicita arquivo local |
| ausência de schema canônico | definir vocabulário semântico, exemplo completo, JSON Schema e invariantes referenciais | spec de formato + schema + `odg.yaml` exemplo | schema/referential gate | instância válida passa; mutações de campos obrigatórios e refs falham |
| sem rotina de saturação | fila, quatro famílias de expansão e duas rodadas sem ganho | ledger/saturation no ODG | saturation gate | auditor encontra zero candidato pertinente sem classificação |
| denominador artificial | derivar denominador da união reconciliada de candidatos descobertos | `inventory.candidates` | coverage recomputation | auditor reproduz numerador/denominador sem relato do executor |
| fecho da tarefa incompleto | expandir a partir das necessidades do N2 até pivot, resolvers, duplicata e read-back | closure manifest no ODG | closure gate | todo requisito da tarefa mapeia a nó/aresta ou gap bloqueante |
| auxiliares não invocáveis | aplicar Operation/Resolver Contract completo a todo nó do fecho | `nodes[].operation_contract` | invocation assembly | consumidor monta request/outcomes de cada auxiliar só do ODG |
| bindings/default_source/match_role/papel sem evidência | provenance por relação; separar capacidade nativa de uso no workflow | fields/resolvers com evidence própria | claim-evidence audit | trecho sustenta a relação, não apenas os dois campos isolados |
| constraints/campos sem fechamento | todo field referido deve existir com tipo e path nos dois lados | nodes/edges/constraints | referential gate | mutação/remoção de field quebra a validação |
| erros sem condição/ação e action falsamente documented | provenance independente; `action.status: unknown` quando fonte não disser | `errors[]` | source audit | auditor localiza condição e ação separadamente; unknown não vira documented |
| exemplos sintetizados/externos/incompletos | embutir exemplar literal; separar body, envelope e transport serialization; rotular transformação | `examples[]` no ODG | example fidelity gate | diff semântico/literal conforme tipo; nenhum `ref` externo operativo |
| renders sem prova de derivação | manifestar input hash, template/version e igualdade de fatos; dois renders idênticos | `render_proof` | translation validation | zero fato extra e diff vazio na segunda renderização |
| checklist de presença | trocar por suficiência consumer-driven | matriz de consumo + consumer report | readiness gate | N2 termina sem raw/invenção |
| linter desconectado do enriquecimento | schema cobre fields, resolvers, provenance, gaps e examples; invariantes cobrem refs | schema/lint contract | conformance gate | defeitos das duas execuções viram casos negativos e são detectados |
| mistura conformidade/prontidão | dois vereditos independentes | resultados e ODG claims | dual verdict gate | gap legítimo pode produzir `PASS/BLOCKED`, nunca falso FAIL/PASS global |
| gaps sem impacto por tarefa | adicionar `impact`, `blocking_for` e rationale | `gaps[]` | gap classification gate | auditor consumidor confirma classificação para `cadastrar pedido` |
| promoção por patch estreito | patch test só autoriza patch; oficial exige suíte integral | política de promoção | promotion gate | v3.4 permanece evidência local, não certificado global |
| uma execução tratada como confiabilidade | N≥5 independentes por braço na consolidação | conjunto de runs | repeatability gate | taxa, mediana e falhas por execução publicadas |
| auditoria só de fonte | adicionar auditor consumidor N2 e auditor de intenção/contrato | dois relatórios externos | IV&V gate | fidelidade e fitness avaliados separadamente |
| idempotência/deduplicação Tiny | saturar docs de duplicidade/busca; modelar chave, escopo, read-back e unknown-commit; se garantia não estiver documentada, validar em sandbox | endpoint write/search/read-back, gap e trace | no-blind-retry gate | criar com chave única, repetir, induzir timeout, buscar por conteúdo e observar resultado |
| encoding/escaping Tiny | localizar chamada oficial e media type; testar caracteres `&`, `+`, `%`, acentos e JSON aninhado se docs não fecharem | serialização no exemplo ou gap runtime | serialization gate | request capturado e resposta/read-back preservam valores |
| ações corretivas Tiny | buscar páginas de erros e endpoints relacionados; manter action unknown quando ausente; N2 pode parar/HITL sem alegar ação da API | errors + gap | source/consumer gate | nenhuma ação inventada; workflow ainda tem saída segura ou fica BLOCKED |
| forma de frete/marcador/e-commerce/natureza/depósito/intermediador | percorrer páginas candidatas do índice e links de campo; classificar cada uma como resolver, tabela, literal, efeito ou gap | inventory + resolver contracts | saturation/closure gate | cada referência usada no payload tem fonte de valor invocável ou bloqueio explícito |
| vocabulários Tiny | procurar tabela/página irmã; se dinâmico, modelar resolver e OWA; se não documentado, experimentar endpoint autorizado | vocab/resolver/gap | vocabulary gate | N2 obtém valor válido sem enum inventado |
| arestas sem validação dinâmica | distinguir `documented/inferred` de `validated`; validar apenas as essenciais ao handoff com credencial sandbox | edge evidence + runtime trace | essential-edge gate | trace liga output real do produtor ao input do consumidor; sem credencial, readiness BLOCKED quando essencial |

### 8.1 Autoridade e experimentos de desbloqueio para gaps de domínio

Os gaps da Tiny não podem ser “fechados” por prosa metodológica. Primeiro, a nova rotina deve saturar toda a superfície oficial alcançável. Somente o residual que depende de comportamento vira experimento.

Autoridade adicional necessária, se o residual persistir:

- credencial Tiny/Olist de sandbox ou conta de teste;
- permissão para criar e consultar pedidos, clientes e produtos descartáveis;
- identificadores de teste e política de limpeza/isolamento;
- autorização para capturar request/response sem dados pessoais reais.

Experimento mínimo:

1. criar fixtures isoladas e chave externa única;
2. capturar request efetivamente enviado e response;
3. executar read-back por ID e por chave externa;
4. repetir a mesma criação e registrar rejeição, duplicação ou atualização;
5. simular perda da resposta após envio e reconciliar antes de qualquer retry;
6. repetir encoding com caracteres de risco;
7. consultar tabelas/resolvers de vocabulário e validar bindings;
8. anexar traces sanitizados como provenance `validated`.

Sem essa autoridade, aresta ou garantia essencial que permaneça apenas inferida produz `CONFORMIDADE_N1=PASS` quando a pesquisa estiver correta, mas `PRONTIDAO_N2=BLOCKED`. A prova acima, e somente ela ou documentação oficial equivalente, converte o bloqueio em PASS.

## 9. Contrato exato da futura entrega N1

### 9.1 Uma fonte única, dois recortes explícitos

O mesmo `odg.yaml` deve separar duas audiências sem criar duas verdades:

```yaml
odg:
  operational_core: {}  # único recorte entregue como input lógico ao N2
  assurance: {}         # prova do N1 para auditoria; não completa fatos operacionais
```

- `odg.operational_core` contém **tudo e somente o necessário para o N2 operar**: contrato/tarefa/fecho, endpoints invocáveis, fields, resolvers, arestas, exemplos e gaps com impacto operacional. O teste consumidor pode extrair esse subtree e ocultar todo o resto; se o N2 falhar, o core não é suficiente.
- `odg.assurance` contém **a prova de que o N1 pesquisou e modelou corretamente**: inventário reconciliado, candidatos e denominador, source/search ledger, evidência de saturação, âncoras/provenance detalhadas, divergências, métricas e prova de derivação dos renders.
- Um fato necessário ao workflow nunca pode existir apenas em `assurance`, log, relatório ou render. `operational_core` pode carregar `evidence_ref` para auditoria, mas seu significado e uso não podem depender de seguir essa referência.
- Um gap aparece no core com `id`, `impact`, `blocking_for` e comportamento seguro; sua busca, tentativas e evidência negativa ficam detalhadas em `assurance.gap_evidence` pelo mesmo `id`.
- O N2 recebe o arquivo `odg.yaml`, mas sua interface normativa é exclusivamente `odg.operational_core`. O auditor N1 lê os dois blocos.

Essa separação corrige uma ambiguidade importante: “somente `odg.yaml`” não significa obrigar o N2 a interpretar logs de pesquisa. Significa uma única fonte física com uma interface operacional delimitada e uma camada de assurance auditável.

### 9.2 O que a skill N2 exige hoje e o que precisa ser criado

Não há schema canônico atual. Há requisitos textuais espalhados na skill N2. A matriz abaixo os distingue dos novos requisitos necessários para tornar o handoff verificável.

| Necessidade | Exigida textualmente pela skill N2 atual | Novo requisito normativo do handoff |
| --- | --- | --- |
| grafo, IDs e arestas | sim; a skill recebe “grafo + metadados” e deriva `1 pivot + fecho transitivo de leituras` | tipar `consumes/produces/writes`, fechar refs campo-a-campo e declarar fecho/tarefa/versionamento |
| `slot` | sim, explicitamente | schema, enum, path estável e cobertura de todos os inputs do fecho |
| `match_role` e blocking key | sim, explicitamente; histórico usa blocking key do registro resolvido | contrato completo de resolver, bindings, ambiguidade, evidence e outcomes |
| `default_source` | sim, explicitamente | binding exato produtor→campo→consumidor, provenance da relação e condição de validade |
| `risk` | sim, explicitamente | provenance e separação entre fato da API e classificação por chamada que pertence ao N2 |
| `constraints` | sim, explicitamente | todos os fields referidos existentes, operador/vocabulário canônico e evidência localizável |
| `errors` | sim, explicitamente; N2 precisa carregar correção no erro | condição e ação com proveniências independentes, envelopes e outcomes por endpoint |
| `semantics`/side effects | sim na prática normativa: o N2 classifica chamadas, neutraliza e mostra side effects | estrutura canônica, provenance e condições de ocorrência por endpoint |
| `papel` | sim; N2 usa endpoint nativo de validação/preview/match e `next_steps.papel` | distinguir capacidade nativa documentada de papel escolhido pelo workflow |
| `idempotent`, duplicata e reconciliação | sim como necessidade operacional; N2 proíbe retry cego e usa busca antes de reenviar | chave/escopo, unknown-commit, endpoint de read-back e evidência de garantia |
| lacunas | sim; N2 manda varrer lista-mestra e transformar cada uma em warning/absorvida/não-operativa | gaps embutidos no core com impacto e bloqueio por tarefa; evidência de busca no assurance |
| inputs/outputs invocáveis | implícito para formar passos, resoluções e envelopes, mas não há contrato de formato N1→N2 | método/path/auth/encoding, fields tipados, required, defaults, paginação, envelopes e outcomes para **cada** nó do fecho |
| inventário, ledger e saturação | não são inputs operacionais exigidos pelo N2 | novos requisitos de `odg.assurance` para provar conformidade do N1 |
| exemplo real embutido | N2 precisa montar payload, mas a interface atual não o formaliza | novo requisito do core: exemplo, envelope e serialização sustentados pela fonte |
| provenance granular | N2 exige âncoras para afirmações e warnings, porém não define schema | novo source map no assurance e refs estáveis no core |
| prova de render e coverage | não | novos requisitos de assurance; nunca são dependência operacional do N2 |
| dois vereditos | não há separação formal atual | novo contrato: conformidade N1 lê core+assurance; prontidão N2 testa somente core |

**Isso pode ser corrigido de tal forma que a fronteira entre operação e prova fique explícita, porque Contract-Based Design exige interfaces e garantias enquanto IV&V exige evidência independente; a prova será o N2 passar recebendo apenas `operational_core` e o auditor reproduzir a conformidade usando `operational_core + assurance`.**

### 9.3 Resultado integral esperado

O resultado abaixo é o contrato de aceitação e não pode ser reduzido pela implementação:

1. **Input do executor:** somente a skill N1 revisada + tarefa `cadastrar pedido` + URL inicial oficial da Tiny/Olist. Nenhuma spec local, modelo histórico, pesquisa ou resposta no prompt.
2. **Saída operacional entregue ao N2:** somente `odg.yaml`. Relatórios, renders e logs podem existir para humanos, mas nenhum fato necessário à execução pode morar somente neles.
3. **O `odg.yaml` deve conter**, distribuído entre `operational_core` e `assurance` conforme a seção 9.1:
   1. no core, versão do contrato, tarefa-alvo e política de fecho;
   2. no assurance, inventário reconciliado da superfície descoberta desde a URL inicial, com **todos** os candidatos classificados como modelado profundamente, stub externo, excluído com justificativa ou lacuna de acesso; denominador e cobertura auditáveis;
   3. no assurance, ledger de fontes e buscas: URL/fonte, autoridade, data, páginas/consultas seguidas, evidência, divergências e provenance;
   4. no core, todos os endpoints necessários a `cadastrar pedido`, sem lista pré-selecionada, descobertos pelo fecho; no mínimo inclusão, resolução de cliente/produto e demais referências usadas, detecção/reconciliação de duplicata e read-back do pedido criado;
   5. no core, para **cada endpoint do fecho**, não apenas o write focal: método/path/auth/encoding, todos os inputs e outputs necessários com tipo/required/format/vocab/constraints/defaults, paginação, envelopes, erros, risco, idempotência, semantics, side effects, exemplos reais e refs de provenance localizável no assurance;
   6. no core, para **cada resolver:** goal/capability, query bindings completos, blocking keys, match evidence, ambiguidades, outcomes vazio/erro/sucesso, campos produzidos e ligação exata ao consumidor;
   7. no core, arestas `consumes`/`produces`/`writes` referencialmente íntegras, com campos existentes nos dois lados, provenance/confidence e status de validação;
   8. no core, exemplo concreto e fiel de escrita **embutido no ODG**, incluindo envelope e serialização realmente sustentados pela fonte; nenhum placeholder ou síntese classificada como `documented`;
   9. no core, gaps com impacto na tarefa e classificação `bloqueante_para_cadastrar_pedido` ou `nao_bloqueante`; no assurance, para os mesmos IDs, `searched_sources`, tentativas, evidência negativa e critério de saturação;
   10. no assurance, prova de derivação dos renders a partir do ODG e métricas que não usem denominador escolhido pelo executor.
4. **Gate de conformidade N1:** PASS somente se pesquisa saturada, afirmações fiéis, formato completo e todos os itens acima auditáveis. Gap legítimo pode coexistir com PASS de conformidade se a saturação e a classificação estiverem provadas.
5. **Gate de prontidão N2:** PASS somente se um agente N2 isolado consegue, recebendo **apenas `odg.yaml`**, projetar o workflow completo sem inventar, sem consultar raw e sem gap bloqueante. Se existir gap bloqueante verdadeiramente insolúvel, N1 pode passar conformidade, mas o handoff N2 deve ser BLOCKED, nunca maquiado.
6. **Critério final esperado para este caso:** `CONFORMIDADE_N1=PASS` e `PRONTIDAO_N2=PASS`. Caso a evidência demonstre que isso é impossível sem credencial/runtime ou ampliação autorizada de fontes, a entrega deve dizer exatamente qual autoridade/input falta, qual fragmento metodológico trata isso e qual prova converterá BLOCKED em PASS; não pode inventar o dado.
7. **Repetibilidade de consolidação:** múltiplos executores independentes; mediana/taxa de passagem e falhas preservadas. Auditor independente não compartilha raciocínio do executor.

Os dois vereditos são campos separados e eliminatórios. Não existe média que transforme um FAIL individual em PASS:

```yaml
verdicts:
  n1_conformance:
    result: PASS | FAIL
    evidence: []
  n2_readiness:
    result: PASS | BLOCKED | FAIL
    evidence: []
    blocking_gaps: []
```

## 10. Bancada futura

### 10.1 Baseline e candidatos

- **Baseline:** skill v3.4 oficial, executada novamente sob o mesmo input justo: skill + tarefa + URL inicial. As execuções históricas são evidência e casos de regressão, não substituem o baseline pareado.
- **Candidato A:** primeira skill revisada com contrato, saturação e formato novo.
- **Candidato B:** somente se A revelar uma hipótese específica; não criar variantes cosméticas.
- **Casos negativos obrigatórios:** reproduzir, como fixtures de auditoria, denominador artificial, resolver com `key_inputs`, constraint para field ausente, `papel: match` sem evidência, ação de erro falsamente documentada, exemplo externo/sintetizado e render com fato extra.

### 10.2 Número de execuções

- desenvolvimento: três smoke runs independentes do candidato; qualquer hard FAIL volta ao ciclo antes da consolidação;
- consolidação Tiny: cinco execuções baseline e cinco candidato, contextos independentes;
- generalização: cinco execuções do candidato numa segunda API ou segunda tarefa sem adaptar a skill;
- cada execução gera um artefato imutável e recebe auditoria própria.

### 10.3 Auditores e oracles

1. **Auditor de conformidade:** lê skill, ODG e fontes navegadas/preservadas; refaz cobertura, amostra claims e ataca saturação. Não vê raciocínio nem autoavaliação.
2. **Auditor consumidor:** executa N2 com acesso técnico somente ao `odg.yaml`; toda tentativa de raw é registrada como FAIL.
3. **Oracle estrutural:** schema, invariantes referenciais e casos negativos.
4. **Oracle de fonte:** anchors e exemplos oficiais preservados; tradução só passa com rótulo correto.
5. **Oracle de intenção:** contrato da seção 9, não a saída histórica.

### 10.4 Métricas e gates

- PASS/FAIL por requisito e por execução;
- taxa de `CONFORMIDADE_N1=PASS`;
- taxa de `PRONTIDAO_N2=PASS`;
- candidatos descobertos/classificados e cobertura reproduzida;
- claims materiais auditados, sem âncora e com classificação errada;
- referências inválidas;
- gaps bloqueantes e não bloqueantes;
- acessos ao raw do N2;
- fatos encontrados fora do ODG;
- divergência entre execuções e custo/tempo como métricas secundárias.

### 10.5 Regra de promoção

A versão só vira oficial quando:

1. todas as cinco execuções candidatas Tiny obtêm `CONFORMIDADE_N1=PASS` e `PRONTIDAO_N2=PASS`;
2. nenhum hard gate é compensado por mediana;
3. a mediana candidata melhora o baseline nos critérios semânticos e não regride fidelidade;
4. todos os casos negativos são detectados;
5. a segunda API/tarefa obtém os dois PASS nas cinco execuções sem mudança da skill;
6. auditorias são independentes e todos os resultados, inclusive falhas, permanecem preservados.

Se credencial/runtime for comprovadamente necessário para o caso Tiny, a skill pode ser aprovada em conformidade, mas não pode ser declarada apta ao E2E `cadastrar pedido` até o experimento de desbloqueio produzir `PRONTIDAO_N2=PASS`.

## 11. Sequência mínima de implementação e encerramento

1. corrigir o status documental: N1 não está consolidado para consumo N2;
2. escrever a matriz normativa de consumo N1→N2;
3. escrever o contrato semântico completo do ODG e um exemplar YAML;
4. revisar o exemplar com um agente N2 isolado antes de escrever a skill;
5. codificar schema e invariantes somente após o modelo semântico fechar;
6. incorporar à spec o protocolo de pesquisa, fecho, gaps e dois vereditos;
7. reescrever a skill como briefing autocontido e KISS;
8. criar `cenario.md` imutável com baseline, candidatos, oracles e hard gates;
9. executar três smoke runs; corrigir em nova versão/bancada, nunca na evidência;
10. executar consolidação 5+5, depois segunda API/tarefa;
11. promover somente pela regra da seção 10.5;
12. fechar o postmortem quando os dois gates e a generalização passarem.

O trabalho encerra quando não resta requisito da seção 9 sem campo, procedimento, gate e evidência; quando o N2 isolado produz o workflow completo sem raw/invenção; e quando a repetição demonstra que isso não foi uma amostra feliz.

## 12. Fontes metodológicas, status e limites

Verificação de status em **2026-08-13**. As fontes abaixo sustentam a seleção; elas não substituem a adaptação local nem provam eficácia universal.

| Fonte | Tipo e status | Uso neste plano | Limite |
| --- | --- | --- | --- |
| `select-methodologies` fornecida pelo usuário, snapshot 2026-08-13 | skill/router e catálogo local | protocolo de seleção, SME, taxonomia, subtraction test e saturação | catálogo de decisão; não executa a correção sozinho |
| IEEE/ISO/IEC 29148-2018, IEEE SA, **Active Standard** em 2026-08-13 | padrão de requirements engineering | rastreabilidade, completude, consistência e testabilidade do contrato | não prescreve descoberta de docs de API nem skill de agente |
| JSON Schema Draft 2020-12, publicado em 2022 | linguagem/schema oficial | validação estrutural do ODG | não prova verdade, semântica operacional nem integridade referencial sozinho |
| W3C PROV-DM/PROV-O/PROV-CONSTRAINTS, Recommendations de 2013; PROV Overview é Note | padrão de proveniência | perfil leve entidade–atividade–agente e derivação | provenance não prova correção; RDF completo foi rejeitado |
| Pact documentation, consultada em 2026-08-13 | implementação oficial de CDC, prática estabelecida | princípio de o consumidor definir e verificar expectativas | Pact é code-first para software; não foi adotado como ferramenta |
| NASA-STD-8739.8B e NASA SWEHB, vigentes nas páginas oficiais consultadas | padrão/guidance de assurance e IV&V | independência técnica, evidência objetiva e V&V ao longo do ciclo | contexto NASA é mais crítico; aplicam-se fragmentos proporcionais, não alegação de conformidade |
| PRISMA-S 2021, extensão oficial de relato | reporting guideline | inspiração para registro de fontes, buscas e limites | não é método de busca nem gate de qualidade por si só |
| `references/31-research-evidence-investigation.md` do snapshot | catálogo metodológico local | claim–evidence, source lineage e saturation rule | catálogo, não padrão normativo |
| `references/04-software-systems-architecture.md` do snapshot | catálogo metodológico local | Canonical IR, compiler pipeline, translation validation, CDC e schema | opções requerem tailoring; não usar como checklist |
| `references/09-ai-ml-agents.md` do snapshot | catálogo metodológico local | resolver contracts, eval-driven development, trajectory evaluation e repetição | práticas de agentes variam em maturidade; hard gates locais continuam necessários |

Links primários verificados:

- IEEE 29148-2018: <https://standards.ieee.org/ieee/29148/6937/>
- JSON Schema Draft 2020-12: <https://json-schema.org/draft/2020-12>
- W3C PROV: <https://www.w3.org/TR/prov-overview/>
- Pact Consumer-Driven Contracts: <https://docs.pact.io/>
- NASA Software Assurance and Software Safety: <https://sma.nasa.gov/sma-disciplines/software-assurance-and-software-safety>
- PRISMA-S: <https://www.prisma-statement.org/prisma-search>

### Distinção final dos objetos usados

- **Método/meta-método:** SME e protocolo de pesquisa adaptado.
- **Prática/padrão de integração:** Consumer-Driven Contracts.
- **Representação:** Canonical IR em YAML, JSON Schema e perfil de provenance.
- **Teste/assurance:** consumer test, source audit, IV&V independente e evals repetidas.
- **Métricas:** taxa de passagem, cobertura reproduzível, retorno ao raw, gaps e escape rate.

Essa separação é essencial: o schema garante forma; a auditoria testa fidelidade; o consumidor testa suficiência; a repetição mede confiabilidade. Nenhum deles pode aprovar sozinho o resultado que ajudou a produzir.
