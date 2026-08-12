# Desenho — ciclo evolutivo rastreável do N3

> **Status:** Draft v0.1, aprovado conceitualmente pelo Gouve em 2026-08-12; aguarda revisão deste artefato escrito antes da implementação.
> **Escopo:** especializa, sem substituir, o ciclo geral de `metodologia/ciclo-aperfeicoamento.md` para a evolução do Núcleo 3.

## 1. Objetivo

Evoluir o N3 por execuções reais e reproduzíveis até que ele implemente com segurança os workflows produzidos pelo N2 sobre os modelos do N1. Cada mudança deve nascer de um gap observado, ter causa raiz demonstrada, virar uma hipótese versionada e vencer uma nova bancada comparável antes de ser consolidada.

O objeto avaliado é o **processo N3** — spec, skill executável e artefatos normativos — e não a habilidade de corrigir artesanalmente um CLI depois que o executor o entregou.

## 2. Invariável de rastreabilidade

Nenhuma execução, hipótese, gap, causa, decisão, alteração ou regressão existe sem artefato versionado e vínculo rastreável.

A cadeia mínima obrigatória é:

```text
fonte N1/N2
  -> requisito N3
  -> briefing congelado
  -> teste independente
  -> execução bruta
  -> evidência
  -> gap confirmado
  -> causa raiz
  -> hipótese de melhoria
  -> diff da spec/skill
  -> nova execução
  -> veredito
  -> consolidação ou regressão registrada
```

Um elo ausente invalida a alegação causal. O material pode continuar útil como exploração, mas não promove uma versão do N3.

## 3. Identidades estáveis

Cada entidade recebe ID único, estável e nunca reutilizado:

- ciclo: `N3-CYCLE-AAAA-MM-DD-NNN`;
- execução: `<cycle-id>-RUN-NNN`;
- gap: `<cycle-id>-GAP-NNN`;
- investigação causal: `<gap-id>-RCA-NNN`;
- hipótese: `<cycle-id>-HYP-NNN`;
- versão candidata: `N3-v<major>.<minor>.<patch>-candidato.N`.

Todo documento derivado referencia esses IDs e o commit Git exato dos seus pais. Renomear um título não altera a identidade.

## 4. Pacote canônico de uma bancada

Cada ciclo ocupa um diretório imutável depois do veredito:

```text
tests/bench/AAAA-MM-DD-n3-<versao>-<workflow>/
  cenario.md
  manifest.yaml
  briefing/
    executor.md
    avaliador.md
    investigador.md
  inputs/
    lock.yaml
  suite/
  runs/
    <run-id>/
      comando.txt
      ambiente.json
      stdout.jsonl
      stderr.log
      exit-code.txt
      artefatos.sha256
  gaps/
    <gap-id>/
      registro.yaml
      reproducao.md
      evidencias/
      rca.md
      pesquisa.md
      decisao.md
  hipoteses/
    <hypothesis-id>.md
  resultados.md
```

Regras do pacote:

1. `cenario.md` e `manifest.yaml` são commitados antes de qualquer executor receber o briefing.
2. `manifest.yaml` fixa workflow/endpoint, versões e commits do N1, N2, N3, schema de envelope, suíte, skill, modelo, configuração do agente, ferramentas, limites, seed e data.
3. `inputs/lock.yaml` registra caminhos, commits e SHA-256 dos artefatos efetivamente entregues.
4. Os briefings exatos são preservados; resumo posterior não os substitui.
5. Saídas brutas nunca são reescritas. Correção factual vira nota adjacente.
6. Segredos são redigidos antes do versionamento; o manifesto registra a transformação, nunca o segredo.
7. `resultados.md` só cita evidência localizável no pacote.

## 5. Sequência obrigatória do ciclo

As etapas abaixo são estritamente sequenciais. Só as investigações independentes de uma mesma etapa podem ocorrer em paralelo.

### Fase 0 — congelar a experiência

1. Selecionar um workflow/endpoint já modelado no N1 e projetado no N2.
2. Fixar a versão do N3 a testar.
3. Escrever `cenario.md`, rubrica, gates e critérios de promoção antes da execução.
4. Criar o manifesto e o lock dos insumos.
5. Commitar o pacote inicial.

Falha nesta fase invalida a comparação; não se “completa depois”.

### Fase 1 — execução isolada

1. Entregar ao executor apenas a spec/skill N3 candidata, o contrato N2, o modelo N1 e os schemas declarados no manifesto.
2. Proibir acesso ao gabarito, à rubrica reservada, a resultados anteriores e à implementação de referência.
3. Registrar o briefing e a configuração exatos.
4. Preservar código, relatório, logs e saídas como entrega bruta.
5. Não corrigir o candidato entregue durante a avaliação.

### Fase 2 — avaliação independente

1. O avaliador deriva a suíte apenas da spec e dos artefatos normativos permitidos.
2. A suíte é executada em estado fresco e produz evidência por cenário.
3. Gates binários são avaliados antes da rubrica agregada.
4. Todo requisito em escopo liga-se a pelo menos um teste e todo teste liga-se a requisito ou hipótese explícita.
5. O veredito inicial registra também falhas da própria bancada e limitações de validade.

### Fase 3 — confirmação e triagem dos gaps

Um relato do executor não é automaticamente um gap confirmado. Para cada candidato:

1. reproduzir de forma independente;
2. reduzir ao menor caso observável;
3. registrar esperado, observado e evidência;
4. atribuir provisoriamente o dono: N1, N2, N3, suíte, infraestrutura ou desvio do executor;
5. rejeitar falso positivo com justificativa preservada.

Somente gaps confirmados avançam à investigação causal.

### Fase 4 — investigação da causa raiz

Cada gap confirmado recebe investigadores isolados, sem uma solução imposta no briefing. A investigação combina:

- reprodução mínima e rastreamento do fluxo de dados;
- árvore de falhas para enumerar causas concorrentes;
- 5 Whys como técnica de aprofundamento, nunca como prova isolada;
- hipótese falsificável para cada causa candidata;
- teste contrafactual ou ablação de uma variável por vez;
- triangulação entre requisito, artefato, execução e fonte externa quando aplicável;
- matriz de evidências com causas confirmadas, refutadas e inconclusivas.

Uma causa raiz só é aceita quando explica o mecanismo, prevê o sintoma e sobrevive a pelo menos uma tentativa explícita de refutação. “A spec não estava clara” sem localizar a ambiguidade e demonstrar duas interpretações plausíveis não é causa raiz.

### Fase 5 — classificação da correção

Uma correção é **trivial** somente quando todas as condições forem verdadeiras:

1. altera uma única instrução normativa ou um único valor de dados;
2. não muda schema, interface, estado, compatibilidade ou decisão arquitetural;
3. possui interpretação única;
4. os testes existentes já demonstram o comportamento correto;
5. não transfere o problema para N1, N2 ou bancada.

Nesse caso, a linha é alterada na próxima versão candidata da spec e refletida na skill no mesmo commit.

Qualquer outro caso é **não trivial** e exige pesquisa antes de alterar a metodologia.

### Fase 6 — pesquisa para correção não trivial

1. Dividir o problema em frentes independentes: literatura/método científico, padrões de mercado, ferramentas/frameworks e engenharia reversa do caso.
2. Usar fontes primárias para afirmações técnicas sempre que existirem.
3. Registrar consulta, fonte, data, achado, limitação e implicação normativa.
4. Comparar pelo menos duas alternativas reais e a opção de não mudar.
5. Selecionar a menor intervenção capaz de falsificar a hipótese.

Pesquisa que não vira requisito, decisão de descarte ou hipótese explícita está perdida.

### Fase 7 — versão candidata

1. Formular uma única hipótese causal: “a mudança X deve melhorar Y porque Z”.
2. Definir antes do teste o ganho material e as regressões proibidas.
3. Atualizar primeiro a referência normativa do N3.
4. Reescrever a skill executável para refletir a referência, sem conhecimento adicional oculto.
5. Versionar ambas e registrar diff semântico requisito por requisito.
6. Auditar coerência e coesão antes da nova bancada.

Uma candidata não se torna oficial só porque parece melhor em revisão.

### Fase 8 — nova bancada comparável

1. Criar novo pacote e commit pré-execução.
2. Manter iguais workflow, fontes, modelo, ferramentas, limites, tarefa e rubrica, exceto pela mudança declarada.
3. Usar novo executor isolado.
4. Preservar outputs antes da interpretação.
5. Comparar candidata e anterior pela evidência pré-declarada.

### Fase 9 — veredito e transição

- **Melhorou materialmente:** promover a candidata; registrar como versão oficial.
- **Empatou ou ganho pequeno:** hipótese não demonstrada; não promover.
- **Regrediu:** preservar a versão e a regressão; abrir novos gaps e reiniciar da Fase 3.
- **Condições desiguais ou contaminadas:** comparação inválida; corrigir a bancada, não interpretar causalmente.

Nenhuma regressão é apagada ou sobrescrita.

## 6. Separação de papéis e acesso

| Papel | Pode ler | Não pode ler antes de entregar |
|---|---|---|
| Coordenador | todos os artefatos | — |
| Executor | N3 candidato + N1/N2/schema pinados | rubrica reservada, suíte, saídas anteriores, solução de referência |
| Autor da suíte | spec + N1/N2/schema + cenário | código e testes do executor |
| Avaliador | suíte, rubrica e outputs opacos | identidade anterior/candidata antes da pontuação |
| Investigador causal | registro do gap e evidências autorizadas | solução sugerida pelo coordenador como fato |
| Pesquisador | pergunta causal delimitada | implementação de mudança antes de comparar alternativas |

Violações de fronteira são registradas como contaminação e podem invalidar o braço afetado.

## 7. Versionamento

- **Patch:** esclarecimento normativo sem mudança de contrato observável.
- **Minor:** novo comportamento, requisito, método de verificação ou estrutura compatível.
- **Major:** quebra de compatibilidade dos artefatos N1/N2/N3 ou mudança arquitetural.
- Candidatas recebem sufixo `-candidato.N`; somente bancada válida remove o sufixo.
- Spec e skill têm versões próprias, mas o manifesto registra o par exato.
- ADR aceito nunca é reescrito; mudança incompatível cria ADR novo e marca supersedência bidirecional.

## 8. Gates de integridade do processo

Um ciclo não pode ser declarado completo se qualquer gate falhar:

1. cenário e critérios commitados antes da execução;
2. inputs e briefings pinados por commit e hash;
3. entrega bruta preservada;
4. suíte independente da implementação;
5. RTM bidirecional sem órfãos no escopo;
6. gap confirmado antes da RCA;
7. causa raiz com tentativa de refutação;
8. mudança normativa refletida na skill;
9. nova bancada comparável;
10. índices, memória, roadmap e registros de decisão sincronizados.

## 9. Aplicação ao piloto atual

O primeiro ciclo formal usa `criar-pedido` e os artefatos já existentes do N1/N2. A implementação atual em `cli/` é congelada como entrega bruta do executor; seus gaps não serão corrigidos retroativamente.

As tentativas de teste iniciadas durante a retomada da sessão e interrompidas antes de um resultado integral são classificadas como **execuções inválidas, sem veredito**. Elas devem ser registradas numa nota de retomada do pacote antes da próxima execução, para que o histórico não seja apagado nem confundido com evidência de conformidade.

A próxima ação após aprovação deste desenho é criar o plano executável, materializar o manifesto/locks que ainda faltam e reiniciar a avaliação limpa em sequência.

## 10. Critério de conclusão do N3

O N3 só pode ser chamado de completo quando:

1. todos os requisitos `tier: nucleo` têm cobertura bidirecional requisito↔teste;
2. todos os gates críticos passam em suítes independentes;
3. os workflows representativos selecionados passam ponta a ponta sem correção artesanal;
4. nenhum gap crítico confirmado permanece sem decisão rastreável;
5. a execução é reproduzível a partir dos artefatos pinados;
6. a spec e a skill executável produzem resultados equivalentes em agentes isolados;
7. regressões conhecidas estão resolvidas ou explicitamente excluídas do escopo por decisão aceita.

“Todos os testes do executor passaram” não satisfaz esse critério sem IV&V, rastreabilidade e reprodução independente.
