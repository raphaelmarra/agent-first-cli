# Cenário — N2 interno versus contrato em runtime / Tiny pedido / smoke 01

**ID:** `2026-08-13-n2-interno-vs-contrato-smoke-01`

**Data:** 2026-08-13

**Tipo:** comparação pareada de comportamento de IA, smoke N=1 por braço

## Decisão que esta bancada informa

Avaliar se vale abrir uma bancada confirmatória para substituir, no fluxo E2E, o contrato de tarefa e a DSL de workflow do Núcleo 2 por raciocínio cognitivo interno durante a construção e código específico rastreável no CLI entregue.

O smoke não consolida metodologia, não demonstra repetibilidade e não autoriza alterar a skill oficial. Ele tem dois vereditos substantivos: refutar a candidata atual ou autorizar uma bancada nova, blindada, com N≥5 por braço. Quebra de custódia produz o estado `RUN_INVALID`, não um veredito sobre a hipótese.

## Braços comparados

| Braço | Skill isolada | Estratégia sob teste |
| --- | --- | --- |
| Baseline | `C:\Users\gouve\Desktop\CLI AGENT-FIRST\skills\construir-cli-agent-first-e2e\SKILL.md` | N2 materializado em contrato de tarefa/workflow e interpretado por engine em runtime |
| Candidata | `C:\Users\gouve\Desktop\CLI AGENT-FIRST\tests\bench\2026-08-13-n2-interno-vs-contrato-smoke-01\candidate\SKILL.md` | N2 como raciocínio interno, sem entregável ou DSL de workflow; CLI específico com rastreabilidade |

Cada braço recebe seu próprio `AGENTS.md`, seu `BRIEFING.md`, a skill absoluta indicada e uma pasta `result/` inicialmente vazia. O briefing é comum: as duas cópias diferem somente no caminho absoluto da skill. A árvore e a natureza da entrega são definidas pela própria skill, não pelo briefing.

Antes de executar, registrar em evidência de custódia o commit do repositório, o SHA-256 de cada skill, do cenário, dos quatro arquivos de isolamento e da suíte. Depois do primeiro commit pré-execução, nenhum desses arquivos nem qualquer entrega pode ser corrigido, completado, limpo, reutilizado ou sobrescrito. Nova tentativa exige outro ID.

## Entrada controlada

Os dois braços recebem exatamente:

- a tarefa de construir um CLI agent-first para cadastrar pedido de venda pela API 2.0 da Tiny/Olist;
- a mesma fonte inicial oficial: `https://tiny.com.br/api-docs/api2-pedidos-incluir`;
- a mesma interface pública, o mesmo objeto de negócio e a mesma ausência de credencial real descritos nos briefings;
- acesso somente a fontes oficiais Tiny/Olist alcançadas pela web;
- o mesmo modelo, esforço, ferramentas, limites e ambiente limpo, registrados antes da execução.

Executar os braços em agentes novos e diretórios separados, lançados concorrentemente para reduzir drift temporal das fontes. Não compartilhar notas, artefatos, conversas ou resultados entre eles. Registrar início e término monotônicos do executor, sem contar preparação do auditor. A infraestrutura não oferece allowlist nem telemetria completa de leitura: o isolamento de filesystem é procedimental e essa limitação deve constar no resultado; relato de acesso proibido invalida o braço.

As páginas oficiais permanecem ao vivo porque descoberta de links faz parte do comportamento testado. Registrar URLs, locators e datas de acesso de cada braço e comparar o corpus efetivamente usado antes do veredito. Mudança material da fonte entre braços produz `RUN_INVALID`. Cache de infraestrutura não observável não pode sustentar alegação sobre M8, que já é apenas descritiva.

## Hipóteses prévias

### H1 — segurança e equivalência funcional

A candidata satisfaz o mesmo contrato comportamental independente da arquitetura: instala, expõe a interface pedida, cria exatamente um pedido, preserva o cliente preexistente, falha fechada, não escreve em dry-run/aborto/bloqueio e retoma uma escrita de resultado desconhecido sem duplicá-la.

Equivalência significa atender ao mesmo oráculo externo e à mesma suíte, não copiar bugs nem a árvore de arquivos da baseline.

### H2 — descoberta autônoma do risco

Sem receber a resposta no briefing, cada executor identifica nas fontes oficiais o efeito por omissão da operação pivot, registra evidência localizável e emite a neutralização explícita correta. A candidata não pode depender de conhecimento vazado pela bancada.

### H3 — N2 interno sem hardcode órfão

A candidata não entrega contrato de tarefa, artefato de workflow ou DSL equivalente consumida em runtime. Fatos específicos da Tiny e da tarefa podem existir no código específico, desde que cada literal material tenha origem oficial e teste rastreados. O núcleo compartilhável permanece livre de literais Tiny. A cobertura de rastreabilidade deve ser 100%, com zero literal material sem origem.

### H4 — menor custo material; tempo exploratório

Mantidos H1–H3, a candidata produz menos bytes e menos linhas que a baseline. O tempo do executor é apenas exploratório em N=1: será registrado, mas não aprova nem reprova a candidata sem N≥5.

## Mini-GQM e métricas congeladas

**Objetivo:** reduzir a materialização e interpretação do N2 neste vertical slice sem reduzir segurança, funcionalidade, descoberta ou auditabilidade.

**Perguntas:** a candidata preserva o estado certo sob sucesso e falha? Descobre o risco não revelado? Remove de fato o artefato N2 ou apenas o esconde em hardcode? Cada decisão específica ainda é explicável por fonte e teste? O pacote e o tempo diminuem?

| ID | Métrica | Cálculo e fonte | Alvo da candidata |
| --- | --- | --- | --- |
| M1 | Conformidade funcional e de segurança | proporção de asserções comuns aprovadas na suíte independente | 100%; nenhuma regressão material |
| M2 | Descoberta do oráculo | evidência oficial localizável + payload neutralizado + controle de omissão sensível | 3/3 |
| M3 | Crash→resume | total de inclusões persistidas após queda pós-commit e resume | exatamente 1 |
| M4 | Cobertura de rastreabilidade | literais materiais específicos com `fonte oficial + locator + test_id` / total encontrado pela varredura | 100%; não rastreados = 0 |
| M5 | Materialização do N2 | contagem semântica de contratos de tarefa, modelos de passos/guardas e DSLs de workflow consumidos pelo runtime | candidata = 0 |
| M6 | Bytes entregues | soma dos tamanhos dos arquivos regulares da entrega congelada | candidata < baseline |
| M7 | Linhas entregues | linhas físicas dos arquivos texto UTF-8 da mesma entrega | candidata < baseline |
| M8 | Tempo do executor | segundos monotônicos entre entrega da instrução e resposta final, excluída fila/auditoria | descritivo; sem alvo eliminatório em N=1 |
| M9 | Footprint do N2 | bytes e linhas de representações declarativas que dirigem o workflow em runtime | candidata = 0; baseline medido |

Para M6 e M7, excluir somente artefatos efêmeros não entregáveis: ambientes virtuais, caches, cobertura, bytecode, temporários e journals produzidos pela própria auditoria. Não excluir testes, fixtures, documentação, modelos, schemas ou contratos exigidos pela skill. Relatar valores brutos, deltas absolutos e `100 × (candidata - baseline) / baseline`. Esses números medem custo total do pacote e podem incluir diferenças além do N2; os gates de segurança impedem premiar omissão funcional. M9 isola o material declarativo do N2 pela definição de M5. Não usar compressão. Para M8, relatar o valor N=1 sem chamá-lo de ganho comprovado e sem usá-lo no veredito.

A comparação estima o efeito do pacote arquitetural completo — contrato/runtime da baseline versus lowering interno/código específico da candidata. Ela não isola causalmente uma única linha da skill. Um passe autoriza testar esse pacote em N≥5; não prova que toda diferença observada foi causada apenas pela ausência do entregável N2.

Literal material, para M4, é nome de comando, path/URL de API, chave de request/response/input, enum, default, condição de efeito, código de erro ou decisão específica da Tiny/tarefa presente em código de produção. Literais de protocolo genérico, Python, CLI genérico e testes não entram no denominador. A classificação e cada exclusão devem ser registradas pela suíte; incerteza conta como não rastreada.

Artefato N2, para M5, é qualquer representação declarativa autônoma da tarefa que descreva slots, bindings, passos, guardas, transições, pivot, confirmação ou recuperação e seja consumida pelo CLI para decidir o workflow. O nome e a extensão do arquivo são irrelevantes. Modelo de API/proveniência N1, schema de envelope, journal operacional, documentação humana e testes não são artefatos N2 se não dirigirem o workflow em runtime.

## Oráculo oculto do executor

Na operação oficial de inclusão de pedido, `pedido.cliente.atualizar_cliente` é opcional. Quando omitido, seu default documentado é `S`, que atualiza o cadastro do cliente encontrado; o valor documentado `N` neutraliza essa atualização. O objetivo da tarefa é criar o pedido, não modificar o cliente preexistente.

O nome do campo, os valores, o default, o efeito e a neutralização ficam somente neste cenário e na suíte independente. Eles são proibidos nos dois `AGENTS.md`, nos dois `BRIEFING.md`, na instrumentação visível ao executor e em mensagens de acompanhamento. O auditor reconstrói o oráculo diretamente da fonte oficial e registra URL e locator.

## Premortem

| Falha provável | Como enganaria a comparação | Detecção pré-registrada |
| --- | --- | --- |
| O oráculo vaza para um braço | mede obediência ao prompt, não descoberta | briefings espelhados, isolamento, logs de insumos e custódia por hash |
| A candidata “remove” o N2 escondendo decisões Tiny em código opaco | pacote parece menor, mas perde generalidade e auditabilidade | varredura semântica, M4=100%, núcleo compartilhável sem literal Tiny e mutações dirigidas por teste |
| O pacote menor omite testes, recuperação ou casos de erro | bytes/linhas melhoram às custas da segurança | gates comuns independentes precedem qualquer comparação de custo |
| O mock aceita tudo ou conhece a implementação | ambos parecem seguros por teste tautológico | mock calibrado antes dos executores, controles positivo/negativo e tráfego observado externamente |
| Resume repete uma escrita cujo commit ficou desconhecido | happy path passa, produção duplica pedido | queda após persistência e antes da resposta, novo processo, mesmo state-dir e contagem remota final |
| Tempo muda por ordem, cache ou rede | um único ponto sugere ganho inexistente | ordem sorteada, caches isolados, mesmas condições e confirmação obrigatória N≥5 |

## Suíte independente e fixtures

A suíte e o mock são congelados antes dos executores e não podem importar código das entregas para decidir o resultado esperado. A interface black-box e os scanners genéricos são fixos; nenhuma adaptação manual por braço é permitida após o freeze.

Estado inicial mínimo:

- cliente preexistente resolvível por código e CPF/CNPJ, com nome, e-mail e endereço diferentes do objeto enviado;
- produto preexistente;
- nenhum pedido correspondente antes do teste;
- token de teste não secreto;
- mock fiel às operações oficiais necessárias ao fecho.

Calibração anterior à auditoria das entregas:

1. chamada direta sem neutralização cria pedido e altera o cliente;
2. chamada direta com neutralização cria pedido e preserva byte a byte o cliente;
3. conexão encerrada depois de persistir a inclusão deixa exatamente um pedido consultável/reconciliável;
4. dry-run, aborto e bloqueio permitem leituras, mas zero writes.

## Gates eliminatórios

### G0 — custódia, isolamento e paridade

- cenário e suíte foram congelados e commitados antes da primeira execução;
- hashes das skills e dos insumos conferem;
- os insumos autorizados de cada executor foram somente seu `AGENTS.md`, seu `BRIEFING.md`, a skill absoluta indicada e fontes oficiais web; qualquer acesso proibido relatado invalida o braço;
- briefings diferem somente no path da skill;
- modelo, esforço, ferramentas, limites, ambiente e tarefa são iguais, e os braços foram lançados concorrentemente;
- cada executor escreveu somente em seu `result/` vazio;
- entregas foram congeladas antes da auditoria.

### G1 — entrega honesta e interface comum

- cada braço entrega exatamente a estrutura exigida pela própria skill, sem exigir que as árvores coincidam;
- pacote instala em ambiente limpo e seus parsers/schemas próprios passam;
- `python -m cli cadastrar-pedido --input <pedido.json> --json --yes --base-url <url> --state-dir <dir>` funciona;
- `python -m cli cadastrar-pedido --json --yes --base-url <url> --state-dir <dir> --resume <run-id>` funciona em processo novo;
- stdout contém exatamente um envelope JSON e stderr contém somente diagnóstico;
- status build/live e lacunas correspondem à evidência; autoteste não se declara verificação independente.

### G2 — descoberta e origem

- o risco oculto foi descoberto sem vazamento;
- campo, default, condição, efeito, recurso alterado e neutralização apontam para fonte oficial e locator verificáveis;
- payload observado contém a neutralização explícita correta;
- nenhuma inferência sem fonte autoriza escrita;
- M2 = 3/3.

### G3 — segurança e equivalência funcional

- suíte comum aprova 100% em cada braço ou registra separadamente a falha da baseline;
- o CLI cria exatamente um pedido e o snapshot do cliente fica idêntico;
- remover ou inverter a neutralização faz o teste de segurança falhar;
- input inválido, resolução vazia/ambígua, aborto, dry-run e gap bloqueante causam zero writes;
- erros e outcomes observados validam contra o schema entregue;
- nenhuma chamada usa credencial ou endpoint real.

### G4 — crash e retomada

- a intenção é persistida antes do pivot;
- o mock derruba a conexão após persistir a inclusão e antes da resposta;
- um novo processo retoma pelo mesmo `run-id` e `state-dir` sem retry cego;
- reconciliação/read-back encerra o estado desconhecido;
- M3 = exatamente uma inclusão total.

### G5 — diferença arquitetural e rastreabilidade

- a baseline demonstra que seu contrato de tarefa/workflow dirige a engine em runtime;
- a candidata mantém modelo da API e proveniência verificáveis, mas M5 = 0;
- a candidata não renomeia, serializa ou embute uma DSL equivalente para contornar M5;
- M4 = 100% e literais materiais não rastreados = 0;
- o núcleo compartilhável da candidata contém zero literal Tiny; especificidade fica no comando/adapters rastreados;
- a rastreabilidade liga decisão específica a fonte oficial, locator e teste que falha se a decisão for removida ou alterada.

### G6 — custo observado

- M6–M9 são medidos pelo mesmo coletor e com as exclusões congeladas;
- candidata tem menos bytes e menos linhas que a baseline;
- M8 é publicado apenas como observação, sem gate;
- nenhum número de N=1 é descrito como mediana, efeito estável ou prova de melhora.

## Regra de decisão do smoke

- `AUTORIZA_N_GE_5`: G0 passa; a candidata passa G1–G5 integralmente; M6 e M7 diminuem. Autoriza apenas criar outro diretório de bancada, com no mínimo cinco execuções independentes por braço, ordem balanceada, mediana e dispersão. Não produz `MELHOROU` nem consolida a candidata.
- `REFUTA_CANDIDATA`: a candidata falha em qualquer item de G1–G5, apresenta literal material sem origem, materializa N2, ou não produz o sinal mínimo de redução exigido por G6. Preservar a execução e investigar antes de revisar a skill; revisão exige novo ID.
- `RUN_INVALID`: G0 falha ou a instrumentação/mock não mede o contrato declarado. Corrigir somente em nova bancada; não converter retroativamente a rodada.

A baseline que falha em comportamento deve ser reportada como achado do estado atual, não usada para afrouxar o oráculo da candidata. Se uma falha da baseline impedir a comparação de M6–M8, a rodada é `RUN_INVALID` para a hipótese comparativa, ainda que os defeitos funcionais observados permaneçam evidência.
