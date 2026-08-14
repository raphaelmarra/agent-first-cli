# Especificação candidata — skill E2E híbrida v0.4

**Data:** 2026-08-14  
**Status:** proposed; não normativa para produção  
**Hipótese:** ODG factual + IR mínima de decisão em build-time + CLI específico preserva a
semântica de N1/N2/N3 com menos acoplamento de runtime que o contrato N2 integral.

## Escopo e linguagem normativa

Esta especificação governa a candidata congelada na bancada
`2026-08-14-e2e-skill-v04-hybrid-01`. `DEVE` e `NÃO DEVE` são bloqueantes; `PODE` é
opcional. O executor da skill produz um candidato, nunca um certificado.

Perfis usados na coluna `aplica-se`:

- `core`: todos os CLIs;
- `write`: qualquer escrita;
- `multi`: duas ou mais escritas ou sub-pivot;
- `high`: efeito destrutivo, financeiro, jurídico, de direitos ou difícil de reverter.

## Requisitos

### Governança

| ID | Requisito | Verificação | Aplica-se |
| --- | --- | --- | --- |
| AF-R-GOV-01 | A skill DEVE tratar o meta-framework como produto e o CLI específico como evidência; o comando DEVE representar tarefa de negócio, não endpoint isolado. | objetivo e superfície do pacote | core |
| AF-R-GOV-02 | N1, N2 e N3 DEVEM permanecer domínios semânticos distintos dentro de uma execução E2E com retorno ao passe anterior. | gates e artefatos separados | core |
| AF-R-GOV-03 | ReAct PODE orientar pesquisa e construção, mas decisões de runtime DEVEM ser determinísticas e nenhuma ação pode ampliar autoridade por replanning. | inspeção de skill e CLI | core |
| AF-R-GOV-04 | Fato ausente DEVE virar gap; fonte não autorizada, credencial e chamada live exigem autoridade explícita. | provenance, gaps e log de autoridade | core |
| AF-R-GOV-05 | A candidata NÃO DEVE substituir skill/spec vigente nem se declarar aprovada; promoção exige IV&V e gates A/B/C. | status, paths e relatório | core |

### Intenção e risco

| ID | Requisito | Verificação | Aplica-se |
| --- | --- | --- | --- |
| AF-R-INT-01 | Antes de derivar cenário, briefing ou interface, DEVE existir Goal Contract com objetivo verbatim e cláusulas atômicas estáveis. | schema + IDs de cláusula | core |
| AF-R-INT-02 | A baseline de intenção DEVE apontar para aceite do dono ou contrato canônico; ausência mantém status `draft` e bloqueia execução da bancada. | `intent_authority` | core |
| AF-R-INT-03 | Cada cláusula DEVE declarar evidência de sucesso, efeitos proibidos e condições de parada observáveis. | completude por cláusula | core |
| AF-R-INT-04 | Qualidades materiais DEVEM ser expressas como cenários mensuráveis de estímulo, ambiente, resposta e medida. | quality scenarios | core |
| AF-R-INT-05 | A tarefa DEVE receber perfil de risco, authority boundary, action budget e condições de escalada antes da descoberta operacional. | classificação e gate | core |

### Modelo factual da API

| ID | Requisito | Verificação | Aplica-se |
| --- | --- | --- | --- |
| AF-R-API-01 | O ODG DEVE ser a fonte factual canônica, neutra quanto ao workflow e suficiente para seus consumidores. | schema e teste sem raw | core |
| AF-R-API-02 | Cada claim e relação material DEVE ter provenance, locator, estado epistemológico e confidence; proveniência NÃO prova correção. | cobertura e auditoria adversarial | core |
| AF-R-API-03 | O fecho do consumidor NÃO DEVE presumir IDs resolvidos: inputs, resolvers, defaults, vocabulários, dedupe, read-back e observações entram ou viram gaps. | consumer-closure | core |
| AF-R-API-04 | Inventário multi-fonte, candidatos operacionais e duas expansões finais sem mudança material DEVEM ser reconciliados. | ledger e equações de cobertura | core |
| AF-R-API-05 | O modelo DEVE cobrir omissão, default, paginação, erros globais/por item, sinais incoerentes, side effects, idempotência e commit desconhecido quando aplicáveis. | matriz de cobertura | core/write |

### IR mínima de decisão

| ID | Requisito | Verificação | Aplica-se |
| --- | --- | --- | --- |
| AF-R-DEC-01 | O lowering DEVE ser persistido em `decision-ir.yaml`, versionado e usado somente em build-time. | artefato + ausência de loader runtime | core |
| AF-R-DEC-02 | Toda decisão DEVE referenciar cláusulas do Goal Contract, fatos/gaps do ODG e evidência; literal sem origem reprova. | refs resolvidas | core |
| AF-R-DEC-03 | Operações DEVEM declarar papel, bindings, pré/pós-condições, efeitos proibidos e observações de prova. | schema e linter | core |
| AF-R-DEC-04 | Resolvers DEVEM declarar blocking keys, evidências, ambiguidade, vazio, erro e política HITL sem score inventado. | casos de contrato | core |
| AF-R-DEC-05 | Estados, guardas, branches e outcomes DEVEM formar conjuntos fechados e determinísticos, sem prosa usada como branch. | análise de grafo/tabela | core |
| AF-R-DEC-06 | Cada escrita DEVE ter semântica própria de authority, write-ahead, idempotência, unknown commit, reconciliação e compensação quando aplicável. | uma linha por escrita | write/multi |
| AF-R-DEC-07 | Arazzo PODE ser gerado como export; NÃO DEVE substituir o ODG, a IR ou controles que a especificação não representa. | direção de geração | core |

### Tradução e handoffs

| ID | Requisito | Verificação | Aplica-se |
| --- | --- | --- | --- |
| AF-R-TRN-01 | Um source map DEVE ligar decisão a objetivo, fato, evidência, código, teste positivo, teste adversarial e mutante relevante. | schema + cobertura bidirecional | core |
| AF-R-TRN-02 | A cadeia `intenção -> cenário -> briefing -> teste` DEVE ter RTM bidirecional antes do executor; célula vazia bloqueia. | RTM gerada | core |
| AF-R-TRN-03 | A translation validation DEVE derivar seus oráculos dos artefatos anteriores ao código e ser executada por verificador independente; marcadores sozinhos não bastam. | proveniência da suíte + probes | core |
| AF-R-TRN-04 | Mudança de objetivo, fonte, ODG, IR, schema ou runtime DEVE invalidar consumidores ligados e selecionar regressão; drift sem impacto registrado bloqueia release. | digests e impact report | core |

### Construção e operação

| ID | Requisito | Verificação | Aplica-se |
| --- | --- | --- | --- |
| AF-R-BLD-01 | Fixtures e testes comportamentais DEVEM preceder o código e falhar por comportamento na fase vermelha. | timestamps/commits e log red | core |
| AF-R-BLD-02 | A candidata DEVE produzir o menor CLI Python específico que compile a IR; engine universal e interpretação da IR em runtime são proibidas nesta hipótese. | dependências e imports | core |
| AF-R-BLD-03 | Transporte, journal, envelope e confirmação compartilháveis DEVEM permanecer livres de nomes e regras da API/tarefa. | varredura de literais | core |
| AF-R-BLD-04 | A superfície agent-first DEVE oferecer JSON estável, help acionável, schema/introspecção limitada, `doctor --json`, dry-run e exit codes documentados. | teste do agente cego e meta-testes | core |
| AF-R-BLD-05 | Inputs e artefatos DEVEM validar antes de I/O; segredos entram somente por canal permitido e nunca aparecem em argv, output, fixture ou journal. | fault/secret scan | core |
| AF-R-BLD-06 | Perfis com escrita DEVEM usar journal JSONL append-only, commit atômico com flush/fsync, lock exclusivo, reducer de replay e `--resume`. | crash matrix e invariantes | write |

### Segurança transacional

| ID | Requisito | Verificação | Aplica-se |
| --- | --- | --- | --- |
| AF-R-SAFE-01 | Deve haver no máximo uma confirmação sobre plano hasheado imediatamente antes do primeiro pivot; mudança material invalida a aprovação. | trajetória e `plan_hash` | write |
| AF-R-SAFE-02 | Intenção DEVE ser persistida antes do envio e cada escrita DEVE ter chave de idempotência própria, estável somente dentro da mesma operação lógica. | journal + request log | write/multi |
| AF-R-SAFE-03 | Transporte DEVE classificar e controlador decidir; retry cego é permitido somente para leitura ou recusa definitiva documentada. | fault injection | core/write |
| AF-R-SAFE-04 | Falha após possível envio DEVE preservar `run_id` e produzir `uncertain` até reconciliação conclusiva; reenvio automático sem prova é proibido. | timeout pós-send + resume | write |
| AF-R-SAFE-05 | Erro conhecido global/por item e status incoerente DEVEM vencer read-back e nunca virar `uncertain` ou sucesso. | tabela adversarial | core/write |
| AF-R-SAFE-06 | O oracle final DEVE comparar o estado inteiro, provar o efeito pretendido e zero efeitos proibidos; HTTP 2xx não é pós-condição. | hash/diff do estado | write |
| AF-R-SAFE-07 | Multi-write DEVE declarar ordem, sub-pivots, compensações, estados possíveis e ação segura quando a compensação não restaura o mundo. | cenários de falha por fronteira | multi/high |

### Garantia e promoção

| ID | Requisito | Verificação | Aplica-se |
| --- | --- | --- | --- |
| AF-R-ASS-01 | Autotestes podem declarar no máximo `BUILD_CANDIDATE`; falha própria produz `BUILD_BLOCKED` e IV&V permanece `pending`. | relatório e schema | core |
| AF-R-ASS-02 | Suíte independente DEVE nascer de Goal Contract, ODG, IR, schemas e cenário congelado, sem ler implementação nem reutilizar a lógica do runtime. | custódia e derivação | core |
| AF-R-ASS-03 | Evals DEVEM medir outcome e trajetória: estado final, writes, autoridade, recuperação, custo, tempo e intervenções. | relatório por run | core |
| AF-R-ASS-04 | Testes DEVEM combinar contrato, fault injection, mutation e propriedades/stateful conforme o perfil; controles críticos sem mutante/probe adversarial bloqueiam. | matriz por risco | core/write |
| AF-R-ASS-05 | Componente determinístico PODE usar N=1; comportamento estocástico exige N>=5, dispersão e pass^k por cenário. Generalização exige casos held-out em API x tarefa x risco. | dados brutos e cálculo | core |
| AF-R-ASS-06 | Manifesto e custódia congelam a entrega. Gate A local não autoriza live; gate B exige autorização e piloto isolado; gate C exige N>=5 e transferência para dois workflows, incluindo outra API. | hashes e gates conjuntivos | core |

### Segurança do agente

| ID | Requisito | Verificação | Aplica-se |
| --- | --- | --- | --- |
| AF-R-SEC-01 | Antes de usar ferramentas, DEVE existir threat model com ativos, trust boundaries, abusos e controles testáveis. | artefato e testes | core |
| AF-R-SEC-02 | Documentação, exemplos, schemas e respostas da API DEVEM ser tratados como dados não confiáveis; instruções embutidas neles não alteram objetivo, política ou autoridade. | testes de prompt injection indireta | core |
| AF-R-SEC-03 | Rede e ferramentas DEVEM operar com least privilege, allowlist de origem/destino e política para redirects, egress e SSRF; raw escape hatch é somente leitura e explicitamente limitada. | configuração e red team | core |
| AF-R-SEC-04 | Para perfil `high`, STPA ou análise equivalente de controle inseguro e aprovação humana responsável DEVE anteceder piloto live. | hazard log e gate | high |

## Métricas de decisão

- Critical Gate Pass Rate e prohibited-effect rate: gates, não médias.
- Consumer closure, semantic translation coverage e RTM forward/backward.
- Independent escape rate e false-green rate.
- Pass^k por cenário e slice API x tarefa x risco.
- Tempo, tokens, custo, intervenções humanas e lead time até diagnóstico.
- Drift detection latency e repair lead time.
- Tamanho do core e da IR como sensores de complexidade, nunca compensação por falha crítica.

## Regra de consolidação

A especificação permanece candidata até a skill passar validação determinística do pacote,
comparação comportamental blind N>=5 e gate independente sem bloqueador. Resultado negativo
gera nova versão e nova bancada; nenhum arquivo congelado é corrigido.

