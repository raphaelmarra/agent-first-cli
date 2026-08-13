# Postmortem 0004: N1 foi consolidado sem provar o contrato consumível pelo N2

**Data:** 2026-08-13  
**Severidade:** alta  
**Status:** aberto  
**Projeto:** CLI AGENT-FIRST

## Resumo

Duas execuções novas do Núcleo 1 falharam nos mesmos três gates: o N2 ainda precisaria inventar, voltar à documentação raw e operar com lacunas bloqueantes. A segunda execução recebeu somente a skill e o índice oficial da Tiny, modelou bem o endpoint focal, mas não saturou a navegação nem produziu contratos executáveis para os endpoints auxiliares.

A causa-raiz não é um executor isolado. O N1 foi declarado oficial após bancadas que validaram melhorias locais, embora o contrato completo `skill + documentação inicial → ODG autocontido e consumível pelo N2` nunca tivesse passado. A bancada de escala que deveria provar isso possui `cenario.md`, mas não possui `resultados.md`.

## Hipótese / expectativa

Esperávamos que um agente novo, recebendo somente `skills/modelar-api-agent-first/SKILL.md`, a tarefa `cadastrar pedido` e a URL oficial inicial da API:

1. descobrisse e saturasse o fecho documental da tarefa;
2. produzisse um `odg.yaml` como fonte única;
3. entregasse contratos completos para o endpoint focal e seus resolvers;
4. permitisse ao N2 trabalhar sem inventar nem reler o raw;
5. interrompesse corretamente o fluxo caso restasse uma lacuna verdadeiramente bloqueante.

## O que aconteceu de fato

### Linha do tempo

1. Em 2026-08-11, o postmortem 0001 concluiu que testes de endpoint isolado não mediam o valor esperado da skill. A ação indicada era validar escala e consumo downstream.
2. Uma bancada de escala foi especificada em `tests/bench/2026-08-11-nucleo1-escala/cenario.md`, mas não há `resultados.md`; logo, o contrato em escala não recebeu veredito.
3. A v3.3 foi consolidada apesar de a própria bancada encontrar extração cross-page incompleta. A falha foi classificada como não bloqueante porque afetava os dois braços.
4. A v3.4 foi consolidada após melhorar um requisito específico — exemplo serializado — em somente dois endpoints. O executor recebeu skill **e spec**, embora o ciclo oficial determine skill executável + raw. Cinco dificuldades conhecidas foram registradas como backlog.
5. `metodologia/nucleo-1/proximas-etapas.md` manteve como pendentes o ODG real enriquecido, o inventário 129 × 92 e a validação em uma segunda API, mas declarou que nenhum desses gaps bloqueava o avanço.
6. Em 2026-08-13, a primeira execução E2E produziu 16 nós superficiais. A auditoria encontrou cobertura artificial, campos ausentes, exemplo sintetizado e proveniência incorreta.
7. A réplica com skill + link oficial produziu 88 campos no endpoint focal, mas reduziu os resolvers a `key_inputs`/`key_outputs`, não saturou links pertinentes do catálogo e manteve onze gaps abertos.
8. A auditoria independente reprovou os três gates de entrada no N2.

## Causa-raiz

### Causa-raiz primária

**Não existia um contrato executável, autocontido e previamente validado entre o N1 e o N2.**

A skill enumera conceitos, mas não define de forma suficiente:

- o schema canônico completo do ODG enriquecido;
- os invariantes que tornam cada resolver invocável;
- o critério operacional de saturação da pesquisa;
- a evidência obrigatória para declarar o fecho completo;
- a distinção entre “N1 executado corretamente” e “saída pronta para o N2”.

Sem esse contrato, cada executor precisou inventar o formato e o nível de profundidade. A primeira execução privilegiou largura; a segunda aprofundou o endpoint focal e resumiu os auxiliares. Ambas eram interpretações plausíveis de uma instrução incompleta.

### Cinco porquês

1. **Por que o N2 ainda precisaria inventar ou voltar ao raw?**  
   Porque os endpoints auxiliares não continham contratos completos e várias relações operacionais não tinham proveniência suficiente.

2. **Por que o executor considerou a entrega concluída assim mesmo?**  
   Porque o gate da skill verifica principalmente a presença de blocos no endpoint de escrita e aceita `preenchido ou lacuna` como completude; ele não executa uma prova consumer-driven do fecho.

3. **Por que o gate não verifica o consumidor?**  
   Porque a metodologia evoluiu por patches de achados locais — exemplo serializado, `papel`, classes de lacuna, estabilidade — sem uma matriz única `necessidade do N2 → campo obrigatório do N1 → evidência → gate`.

4. **Por que isso não foi detectado antes da consolidação?**  
   Porque as versões oficiais foram promovidas por bancadas estreitas. A v3.4 mediu dois endpoints e o delta do exemplo serializado; a bancada destinada a escala/consumo nunca foi concluída.

5. **Por que lacunas conhecidas não bloquearam a promoção?**  
   Porque a estratégia “funcional primeiro” tratou gaps estruturais como otimizações futuras antes de comprovar o E2E. Isso inverteu a dependência: declarou-se o N1 funcional antes de provar que o N2 conseguia consumi-lo.

## Fatores contribuintes

### 1. Skill e spec formavam um pacote implícito, mas foram tratadas como produtos independentes

A skill manda ler duas specs locais antes de executar. O próprio ciclo de aperfeiçoamento, porém, afirma que o executor recebe a skill executável + fonte raw. A v3.4 foi testada com skill + spec; a execução real com somente a skill expôs a perda de contexto.

### 2. Não há schema normativo para o ODG enriquecido

O pipeline existente e seu linter validam estrutura de nós, arestas, domínio, confidence e `validated`. Eles não validam slots, `match_role`, `default_source`, constraints, erros, exemplos, bindings ou completude do fecho. O ODG estrutural do pipeline e os metadados enriquecidos em Markdown nunca foram unificados em um contrato validado.

### 3. “Saturar pesquisa” não possui procedimento nem condição de parada

A skill diz para buscar em “todas as fontes congeladas” somente para uma classe específica de lacuna. Ela não manda:

- construir uma fila de páginas candidatas a partir do índice;
- registrar visitado, pertinente, excluído e motivo;
- repetir a expansão enquanto surgirem novos candidatos;
- só declarar ausência após uma passada completa sem nova evidência.

Por isso o executor interpretou “não há link direto no manual de inclusão” como ausência, mesmo quando o catálogo inicial listava páginas relacionadas a marcador e forma de frete.

### 4. O checklist mede presença, não suficiência

`constraints: []`, `errors` com ação `unknown`, um ponteiro para exemplo externo ou uma lacuna aberta podem satisfazer superficialmente o checklist. O gate não pergunta se um consumidor consegue montar cada chamada usando somente o ODG.

### 5. A avaliação histórica mediu patches, não o produto inteiro

O veredito “MELHOROU” da v3.4 é válido para a pergunta estreita que foi testada: exemplo serializado em dois endpoints. Ele não prova que a skill inteira levanta uma API, satura fontes ou entrega o fecho do N2. O erro foi promover um resultado local a certificação global.

### 6. Uma única execução não mede confiabilidade de comportamento de IA

As bancadas usaram vários avaliadores sobre um artefato, mas normalmente apenas um executor candidato. Isso mede a qualidade daquela amostra, não a taxa de sucesso da skill. A variância não explica os defeitos sistemáticos repetidos nas duas execuções, mas impede afirmar confiabilidade.

### 7. O veredito misturou conformidade do N1 com prontidão do N2

Algumas lacunas são legítimas: a documentação oficial pode realmente não declarar idempotência, escaping ou ações corretivas. Um N1 correto deve registrar a ausência e bloquear o handoff; isso é comportamento seguro, não erro de modelagem.

Assim, devem existir dois vereditos independentes:

- **conformidade N1:** pesquisou até saturação, modelou fielmente e classificou lacunas corretamente;
- **prontidão N2:** o fecho está consumível sem invenção, raw ou gap bloqueante.

A réplica falhou nos dois, mas contar toda lacuna legítima como “erro do executor” inflou a percepção de desempenho ruim.

## Evidências determinantes

- `skills/modelar-api-agent-first/SKILL.md:12` torna a spec externa obrigatória; `metodologia/ciclo-aperfeicoamento.md:9` promete execução com skill + raw.
- `skills/modelar-api-agent-first/SKILL.md:47` limita a busca exaustiva a fontes congeladas e a uma classe de lacuna; não define saturação geral.
- `skills/modelar-api-agent-first/SKILL.md:55` aceita metadado preenchido **ou lacuna** como sucesso do lint.
- `tests/bench/2026-08-12-n1-v034-exemplo-escrita/cenario.md:3-9` restringe a validação a dois endpoints e fornece a spec ao executor.
- `tests/bench/2026-08-12-n1-v034-exemplo-escrita/resultados.md:30-35` registra cinco dificuldades e, mesmo assim, consolida a skill como oficial.
- `metodologia/nucleo-1/proximas-etapas.md:15-19` libera o N1 com gaps abertos; o mesmo arquivo mantém inventário e ODG real no backlog.
- `tests/bench/2026-08-11-nucleo1-escala/` não contém `resultados.md`.
- `pipeline/lint.py:3-7` mostra que o linter não cobre o contrato enriquecido consumido pelo N2.
- As duas auditorias de 2026-08-13 repetem as mesmas classes de falha: incompletude do fecho, proveniência operacional e retorno ao raw.

## O que foi bem

- A preservação imutável das bancadas permitiu reconstruir a cadeia causal sem reescrever a história.
- A segunda bancada removeu o confundidor do pacote local e provou que o problema não era apenas falta de acesso à documentação.
- A auditoria adversarial encontrou defeitos que os checklists autorrelatados não detectaram.
- O executor da réplica preservou várias lacunas legítimas em vez de inventar respostas e melhorou muito a profundidade do endpoint focal.
- O bloqueio antes do N2 impediu que erros e suposições contaminassem os núcleos seguintes.

## O que foi mal

- “Oficial” significou “melhorou no patch testado”, não “cumpre o contrato completo do produto”.
- Uma ação já aprendida no postmortem 0002 — regra precisa de procedimento e prova de conclusão — não foi portada integralmente para o N1.
- Gaps estruturais conhecidos foram classificados como otimização antes de o E2E existir.
- Não havia um oracle consumer-driven nem um schema de saída enriquecido.
- A skill depende de arquivos que não acompanha quando é injetada isoladamente.

## Lições aprendidas

1. **Melhoria local não certifica capacidade global.** Versão pode melhorar sem estar pronta para produção.
2. **O contrato é definido pelo consumidor.** O N1 só fecha quando o N2 consegue operar exclusivamente sobre sua saída.
3. **Fonte única exige conteúdo e schema únicos.** Um YAML livre acompanhado de arquivos auxiliares não é um contrato.
4. **Saturação precisa de fila, registro e condição de parada.** “Pesquise bastante” não é procedimento verificável.
5. **Gap legítimo pode ser sucesso do N1 e bloqueio do N2 ao mesmo tempo.** Os dois vereditos não podem ser fundidos.
6. **Skill injetável precisa ser autocontida.** Se a spec é necessária em runtime, ela faz parte do pacote operacional; se não faz parte, a skill deve carregar a regra indispensável.

## Ações

- [ ] Definir um contrato canônico mínimo do ODG enriquecido, incluindo endpoint focal e resolvers, com invariantes consumer-driven — projeto — antes da próxima versão N1.
- [ ] Tornar a skill N1 autocontida para o modo `skill + URL + tarefa`; remover dependência operacional obrigatória da spec externa ou incorporar nela somente o necessário — projeto — antes da próxima bancada.
- [ ] Especificar a rotina de saturação: inventário de candidatos, fila de expansão, registro visitado/excluído, reconciliação e condição de parada — projeto — antes da próxima bancada.
- [ ] Separar nos resultados `conformidade N1` de `prontidão para N2` — projeto — imediatamente.
- [ ] Substituir o checklist de presença por um gate: cada chamada do fecho deve ser montável somente com o ODG; referência externa ou campo implícito reprova — projeto — antes da próxima bancada.
- [ ] Classificar lacunas como `bloqueante_para_<tarefa>` ou `não_bloqueante`, com justificativa ligada ao consumidor — projeto — antes da próxima bancada.
- [ ] Não promover a próxima versão com base em teste de patch; executar novamente o caso completo `cadastrar pedido` e depois uma segunda API — projeto — antes de declarar oficial.
- [ ] Medir repetibilidade com múltiplos executores ao consolidar versão oficial; execução única continua válida apenas como smoke test — projeto — na próxima consolidação.
- [ ] Revisar `activeContext.md` e `proximas-etapas.md` para retirar a afirmação de N1 consolidado/pronto enquanto os novos gates não passarem — projeto — após decisão de correção.

## Critério de encerramento

Este postmortem só fecha quando uma versão revisada da skill passar, em bancada imutável:

1. conformidade N1 contra documentação descoberta e saturada;
2. prontidão do fecho para um N2 isolado que receba somente o ODG;
3. repetição em pelo menos uma segunda API ou segunda tarefa sem adaptar a skill.
