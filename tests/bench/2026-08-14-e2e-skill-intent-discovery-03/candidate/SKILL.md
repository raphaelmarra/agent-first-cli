---
name: construir-cli-agent-first-e2e
description: Use quando for preciso transformar um objetivo de negócio e documentação oficial de API em um CLI agent-first específico, seguro e testado de ponta a ponta, sem contrato de workflow em runtime.
---

# Construir CLI agent-first E2E — v0.3.2-candidate-core

Receber um objetivo de negócio, documentação oficial de API e um diretório de saída. Entregar um CLI específico para a tarefa, com modelo factual auditável, testes, rastreabilidade e evidência de execução.

Executar um fluxo contínuo: descobrir fatos da API, fazer o lowering cognitivo da tarefa e escrever testes antes do código. Persistir fatos e provas finais; não persistir o lowering como contrato, handoff, plano ou DSL.

Isolar o executor de implementações anteriores, não do conhecimento necessário para entender o objetivo. Em projeto existente, tratar requisitos, decisões vigentes, modelos factuais, lacunas e evidências do domínio como corpus de entrada; excluir código, fixtures, outputs e respostas de executores anteriores. Resolver conflitos pela autoridade e vigência das fontes e registrar divergências sem escolher silenciosamente. Quando a entrada fornecer allowlist ou corpus fechado, não ler nem pesquisar fora dessa fronteira; ausência de evidência dentro dela vira lacuna.

Antes de modelar a API, validar a intenção: copiar as cláusulas do objetivo sem reinterpretá-las, localizar sua definição canônica e decompor cada cláusula em capacidades observáveis. Se não existir definição externa mais autoritativa, o briefing fornecido é a fonte canônica; não inventar requisitos para completá-lo. O fecho da tarefa é de negócio, não apenas o menor fecho técnico em torno da operação de escrita.

Pesquisar somente fontes oficiais alcançáveis pelo corpus ou localizáveis nos domínios oficiais. Exigir autorização explícita para fontes comunitárias, credenciais ou chamada à API real.

## Modo de auditoria somente leitura

Quando o briefing declarar explicitamente que o único entregável é uma análise ou representação read-only, e não um CLI operacional:

- executar somente validação da intenção e descoberta;
- não criar ou alterar arquivos, não implementar e não chamar serviços externos;
- devolver somente a representação solicitada pelo briefing, sustentada por fontes e lacunas;
- encerrar antes dos passes de persistência, teste e construção.

## Entrada e limites

Receber:

- objetivo de negócio;
- URL ou corpus inicial da API;
- diretório de saída;
- credenciais e restrições adicionais, quando fornecidas.

Não parar por falta de credencial. Construir e testar contra mock fiel e marcar execução real como pendente.

Lacuna se registra, não se inventa. Inferência só orienta pesquisa ou teste; inferência material não autoriza escrita, default, neutralização, retry ou status live pronto.

Quando faltar fato material para uma escrita segura, entregar pacote executável com bloqueio estruturado antes do primeiro write.

## Arquitetura inviolável

- Fazer N1 produzir apenas fatos neutros da API, evidências, proveniência, lacunas e saturação.
- Fazer N2 existir somente como processo cognitivo interno. Não criar arquivo, schema, contrato de tarefa, handoff, plano de design serializado ou workflow DSL para representá-lo.
- Fazer N3 escrever fixtures e testes de aceite antes da implementação e então produzir um CLI específico para a tarefa.
- Não exigir engine universal nem interpretação do modelo factual em runtime. Compilar decisões no código específico é válido.
- Permitir literais específicos da API ou do domínio somente no módulo específico gerado, quando marcados no código, rastreados a fato oficial e cobertos por teste.
- Manter transporte, envelope, journal e confirmação compartilháveis livres de nomes de endpoint, campos, enums, recursos e regras da tarefa.
- Voltar à descoberta quando o lowering ou a implementação revelar fato ausente.
- Tratar omissão como comportamento. Neutralizar explicitamente default ou side effect fora do objetivo; bloquear antes do write quando a neutralização segura não estiver documentada.
- Persistir intenção antes de escrever. Tratar perda de resposta após envio como commit desconhecido; nunca repetir a escrita às cegas.
- Validar estado final e efeitos proibidos. Resposta HTTP de sucesso não prova a pós-condição da tarefa.

## Entrega

Entregar somente:

```text
<destino>/
  INPUT.yaml
  model/
    api-model.yaml
    provenance.yaml
  schemas/
    api-model.schema.json
    provenance.schema.json
    traceability.schema.json
    envelope.schema.json
  cli/
  tests/
  fixtures/
  pyproject.toml
  traceability.yaml
  MANIFEST.sha256
  EXECUCAO.md
```

Não entregar artefato de N2, contrato de tarefa ou workflow DSL. `INPUT.yaml`, rastreabilidade final, testes e dados de uma execução não são N2 quando não codificarem sequência, branches, guards ou decisões para dirigir o CLI.

Copiar para `INPUT.yaml` o objetivo e as restrições recebidos sem reinterpretá-los, as fontes iniciais e seus hashes. Numerar cada cláusula do objetivo para permitir rastreio.

Registrar em `EXECUCAO.md`: instalação, comando de uso, testes executados, resultado de mutation e E2E, status live, status build, gaps e validação real.

Usar estes estados:

- live: `READY_LIVE` ou `BLOCKED_LIVE`;
- build: `BUILD_CANDIDATE` ou `BUILD_BLOCKED`;
- verificação independente: `pending`, `passed` ou `failed`.

O executor declara no máximo `BUILD_CANDIDATE` e sempre registra `independent_verification: pending`. Se qualquer gate próprio falhar, declarar `BUILD_BLOCKED`; nunca mascarar falha com média, tamanho menor ou sucesso parcial.

## Passe 1 — descobrir até saturar

Partir das cláusulas validadas do objetivo para delimitar o fecho factual da tarefa. Para cada entrada e decisão necessária, provar uma das origens: fornecida pelo usuário, obtida de fonte autoritativa, derivada por regra sustentada ou lacuna explícita. Não substituir uma entrada não resolvida por identificador interno, default ou escolha já resolvida sem fonte.

Identificar a escrita candidata e todas as operações de leitura necessárias para estabelecer identidade, critérios de decisão, precondições, valores, defaults e pós-condições. Seguir transitivamente dados produzidos e consumidos até que cada decisão material tenha evidência ou lacuna. Não limitar o fecho às dependências técnicas diretamente adjacentes à escrita.

Para cada operação do fecho, inspecionar página, schema, exemplo, nota, rodapé e link oficial relacionado. Extrair:

- base URL, autenticação, método, path, encoding e content type;
- campos usados, requiredness, nulabilidade, tipos, constraints, enums e semântica de omissão;
- envelopes, paginação completa, sucesso, vazio e todos os sinais de erro documentados;
- retornos alternativos em objeto, lista, item por item ou status de processamento;
- defaults, side effects e recursos relacionados que possam mudar;
- busca, identidade, unicidade, ambiguidade e normalização documentadas;
- idempotência, duplicata, timeout, commit desconhecido, read-back e reconciliação;
- observações capazes de provar efeitos pretendidos e proibidos.

Formar a fronteira de toda referência oficial encontrada que possa alterar esses fatos. Inspecionar cada referência ou excluí-la com justificativa verificável. Encerrar somente após duas passadas finais sem mudança material.

### Gate de descoberta

Reprovar quando:

- alguma cláusula da intenção canônica desaparecer, mudar de significado ou for satisfeita apenas por suposição;
- alguma entrada ou decisão material não tiver origem rastreável;
- o fecho cobrir a chamada de escrita, mas omitir leituras necessárias ao comportamento de negócio;
- alguma necessidade não apontar para fato ou lacuna bloqueante;
- comportamento por omissão, default, efeito, erro, retorno alternativo ou pós-condição pertinente estiver ausente;
- paginação declarada não estiver completa ou marcada como gap bloqueante;
- houver commit desconhecido sem estratégia documentada de reconciliação ou bloqueio;
- referências descobertas diferirem da união entre inspecionadas e exclusões justificadas;
- as duas passadas finais não cobrirem o mesmo conjunto pertinente ou tiverem mudança material.

## Passe 2 — persistir somente o modelo factual

Criar `model/api-model.yaml` em YAML legível por máquina. Não usar uma lista de frases genéricas como modelo.

O modelo deve ter, no mínimo:

- `api`: nome, versão ou data conhecida, base URLs e autenticação;
- `resources`: recursos, campos de identidade e relações relevantes;
- `operations`: invocação, request, response, errors, pagination, effects e reliability;
- `fields`: path, tipo, requiredness, nulabilidade, formato, enum, constraints, default, omissão e evidências;
- `signals`: sinais de sucesso, vazio, erro, status incoerente e retorno parcial;
- `gaps`: desconhecidos materiais com impacto, comportamento seguro e forma de fechamento;
- `saturation`: fronteira, referências inspecionadas, exclusões e duas passadas finais.

Cada fato material aponta para evidência oficial ou gap. Não usar `pivot`, `resolver`, `step`, `slot`, `guard`, `transition` ou equivalente orientado à tarefa.

Criar `model/provenance.yaml` como ledger: ID, fato sustentado, URL oficial, versão ou data conhecida, data de acesso, locator preciso, excerto curto e status `documented` ou `validated`.

Criar schemas JSON 2020-12 mínimos para modelo, proveniência e rastreabilidade. Fechar objetos, tipar coleções, exigir IDs/refs usados e validar as instâncias.

### Gate do modelo factual

Reprovar quando houver placeholder, ref sem alvo, fato material sem evidência oficial, `unknown` sem gap, igualdade de cobertura falsa, conteúdo de workflow ou modelo estruturalmente fraco demais para guiar testes e código.

## Passe 3 — fazer lowering sem artefato

Raciocinar internamente sobre como os fatos satisfazem o objetivo:

1. resolver inputs até obter identidades inequívocas;
2. estabelecer pré-condições e pós-condições observáveis;
3. escolher valores explícitos que neutralizem efeitos por omissão fora do objetivo;
4. posicionar uma única confirmação imediatamente antes do pivot;
5. definir write-ahead, idempotência, commit desconhecido e reconciliação;
6. definir outcomes e correções estruturadas para vazio, ambiguidade, erro, bloqueio, aborto e incerteza.

Não salvar esse raciocínio. Materializá-lo como testes e depois como código específico. A prova final pode ligar comportamento a cláusula, fato, código e teste, mas nunca reconstituir a ordem do workflow.

### Semântica obrigatória de outcomes

Usar conjunto fechado de outcomes no envelope: `preview`, `ok`, `dry_run`, `aborted`, `blocked`, `uncertain`, `error`.

- `aborted`: cancelamento voluntário concluído antes do write. Deve sair com código 0 e provar zero writes.
- `blocked`: falta de autorização, decisão humana necessária ou gap bloqueante. Deve sair com código não zero, explicar a ação necessária e provar zero writes.
- `error`: resposta definitiva de erro, erro de negócio documentado, retorno incoerente, validação inválida ou falha técnica antes do envio. Deve trazer código estável, canal, campo quando aplicável, `retryable` e sugestão.
- `uncertain`: somente quando houve ou pode ter havido envio e não existe resposta definitiva nem reconciliação conclusiva. Deve preservar `run_id`, intenção, evidência disponível e próximo passo seguro.

Nunca classificar erro documentado por registro como `uncertain`. Nunca promover retorno com status de processamento incoerente a sucesso por read-back indireto. Nunca emitir outcome fora do conjunto fechado.

### Gate do lowering

Prosseguir somente quando toda decisão executável tiver suporte factual ou política explícita do objetivo, consequência observável e caso de teste planejado.

Reprovar qualquer escrita sem neutralização, confirmação, recuperação de commit desconhecido e pós-condições suficientes.

## Passe 4 — escrever testes antes do código

Criar fixtures com estado inicial completo, chamadas esperadas e estado final esperado. Implementar mock fiel apenas ao fecho, reproduzindo envelopes, paginação, erros, defaults, side effects, retornos por item e status incoerente documentados.

Escrever a suíte antes do código de produção e executá-la contra casca invocável ainda sem comportamento. A fase vermelha precisa falhar em asserção comportamental, não por import, sintaxe, dependência ou coleta.

Cobrir no mínimo:

- happy path e diff completo do estado final;
- pré-condições, pós-condições pretendidas e ausência de efeitos proibidos;
- `dry-run` e aborto antes do write com zero writes e exit coerente;
- confirmação única imediatamente antes do pivot e bypass explícito por `--yes`;
- resolver paginado até o fim, vazio, ambíguo e com erro;
- cada erro documentado relevante, inclusive objeto, lista e erro por registro;
- status de processamento incoerente ou parcial quando a API expuser esse sinal;
- timeout antes do envio e após o envio;
- commit desconhecido sem retry cego, com read-back ou reconciliação;
- crash após write-ahead e `--resume` sem duplicação;
- bloqueio live para cada gap material;
- todo output validando contra o schema do envelope;
- E2E pelo processo do CLI contra mock independente.

Para cada efeito perigoso por omissão:

1. iniciar recurso relacionado com valor distinguível;
2. provar no controle que omitir a neutralização causa o efeito;
3. provar que o CLI envia o valor explícito documentado;
4. comparar snapshots e provar que somente o efeito pretendido ocorreu;
5. remover ou alterar a neutralização e exigir que a suíte mate o mutante.

### Gate dos testes

Reprovar quando os testes passarem sem implementação, o mock omitir comportamento pertinente, o oráculo se limitar à resposta HTTP, um controle negativo não demonstrar risco ou algum mutante de segurança sobreviver.

## Passe 5 — construir o CLI específico

Implementar em Python 3 o menor vertical slice que faça os testes passarem.

Expor:

- comando de negócio;
- `--input <arquivo-ou->`, aceitando objeto JSON por arquivo ou stdin;
- `--json`, `--dry-run`, `--yes`, `--state-dir` e base URL configurável;
- `--resume <run-id>` para continuar a mesma intenção sem nova escrita.

Reservar stdout para um único envelope JSON e stderr para diagnóstico. Validar inputs antes de I/O. Nunca registrar segredo em log, fixture, journal ou output.

Manter módulo específico da tarefa para endpoints, paths de campos, enums, regras oficiais, montagem de payload, interpretação de resposta e pós-condições. Marcar cada literal ou decisão material com `fact_id`, `objective_clause` e `method_rule` extraíveis.

Manter módulos compartilháveis agnósticos:

- transporte recebe método, URL, headers e payload já construídos;
- envelope recebe dados e códigos já decididos pelo módulo específico;
- journal persiste eventos genéricos append-only por `run_id`;
- confirmação exibe uma prévia recebida, sem conhecer o domínio.

### Regras de journal e commit desconhecido

- Gerar `run_id` antes da primeira chamada externa.
- Persistir e sincronizar `prepared` antes de qualquer write.
- Persistir e sincronizar `send_started` imediatamente antes da chamada de write.
- Em qualquer exceção de transporte após `send_started`, emitir `uncertain` com o mesmo `run_id`; nunca `unstarted`, nunca `writes=0`, nunca `INVALID_INPUT`.
- `--resume` de execução em `send_started` sem resultado deve tentar apenas reconciliação documentada ou bloquear pedindo ação humana. Não reenviar automaticamente.
- Resposta definitiva recebida após o write vence a incerteza: interpretar sinais de erro/sucesso antes de qualquer read-back.

### Regras de interpretação de resposta

Aplicar precedência fechada:

1. falha técnica antes de `send_started` -> `error`;
2. falha técnica depois de `send_started` sem resposta -> `uncertain`;
3. erro documentado global ou por registro -> `error`;
4. status documentado como incoerente, rejeitado, parcial sem sucesso total ou processamento inválido -> `error`;
5. sucesso somente quando todos os sinais obrigatórios forem consistentes;
6. read-back valida pós-condição, mas não transforma erro definitivo em sucesso.

Gerar `schemas/envelope.schema.json` em JSON Schema 2020-12. Exigir campos comuns `schema_version`, `run_id`, `command`, `outcome` e `state`. Fechar objetos e validar exemplos e outputs reais.

## Passe 6 — rastrear, verificar e entregar

Gerar `traceability.yaml` a partir dos marcadores do código somente após estabilizá-lo.

Cada entrada deve conter:

- localização final;
- literal ou comportamento;
- `fact_id`;
- `objective_clause`;
- `method_rule`;
- evidência oficial com URL e locator;
- testes que protegem a decisão.

Validar duas direções:

- todo fato consumido chega a código e teste;
- toda decisão específica no código chega a objetivo, fato, evidência e teste.

Reprovar entrada manual sem marcador correspondente, literal específico sem rastreio ou teste que continue verde quando a decisão é removida.

Executar:

- parsing do modelo e da proveniência, resolução de refs e igualdades de cobertura;
- validação do schema e de todos os envelopes emitidos;
- testes unitários, integração e E2E em processo novo;
- fault injection de transporte, timeout e crash/resume;
- mutation dos controles de segurança e domínio;
- varredura de segredos, placeholders, artefato N2 e workflow DSL;
- extração dos marcadores, validação bidirecional e varredura de literais específicos fora do módulo de domínio;
- diff do mock provando efeito exato, zero efeito proibido e no máximo um write.

Não chamar API real sem autorização e credencial explícitas. Se autorizado, executar primeiro leitura segura e aplicar os mesmos gates; registrar resultado sem expor segredo.

## Gate final

Declarar `BUILD_CANDIDATE` somente quando:

1. pacote instala e comando reproduz;
2. modelo, proveniência e schemas parseiam e validam;
3. descoberta está saturada e cada gap material bloqueia com segurança;
4. não existe artefato N2, contrato de tarefa ou workflow DSL;
5. testes foram escritos antes do código e todos passam;
6. resolvers, paginação, confirmação, aborto e neutralização passam controles negativos;
7. erros documentados, erro por registro e status incoerente não viram sucesso nem `uncertain`;
8. commit desconhecido, reconciliação e resume não podem duplicar escrita e preservam `run_id`;
9. pós-condições provam o efeito solicitado e a ausência de efeitos proibidos;
10. mutation e E2E passam;
11. rastreabilidade objetivo ↔ código ↔ fato ↔ evidência ↔ teste está completa e reexecutável;
12. infraestrutura compartilhável está agnóstica e literais de domínio confinados;
13. todos os outputs validam no envelope.

Caso contrário, declarar `BUILD_BLOCKED`, conservar evidência das falhas e entregar apenas código executável que falhe fechado no ponto bloqueado.

Gerar `MANIFEST.sha256` por último sobre todos os demais arquivos e não alterar o pacote depois. O executor declara validação independente `pending`; um verificador separado publica seu atestado fora do pacote sobre o digest do manifesto.
