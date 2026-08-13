---
name: construir-cli-agent-first-e2e
description: Use quando for preciso transformar um objetivo de negócio e documentação de API em um CLI agent-first específico, seguro e testado de ponta a ponta.
---

# Construir CLI agent-first E2E — N2 interno

Receber um objetivo de negócio, um corpus inicial de documentação oficial e um diretório de saída. Entregar um CLI específico para a tarefa, com modelo factual auditável, testes e evidência de execução.

Executar um fluxo contínuo: modelar fatos da API, fazer o lowering cognitivo da tarefa e escrever testes antes do código. Persistir fatos e provas finais; não persistir o lowering como contrato, handoff, plano ou DSL.

Esta skill é autocontida. Não ler specs, skills, históricos, bancadas ou modelos locais não fornecidos como entrada. Pesquisar somente fontes oficiais alcançáveis pelo corpus ou localizáveis nos domínios oficiais. Exigir autorização explícita para fontes comunitárias, uso de credenciais ou chamada à API real.

## Entrada e limites

Receber:

- objetivo de negócio;
- URL ou corpus inicial da API;
- diretório de saída;
- credenciais e restrições adicionais, quando fornecidas.

Não parar por falta de credencial. Construir e testar contra mock fiel e marcar a execução real como pendente. Quando faltar fato material para uma escrita segura, entregar o pacote executável com bloqueio estruturado antes do primeiro write.

Modelar somente o fecho necessário à tarefa. Registrar lacuna; nunca inventar comportamento da API. Usar inferência apenas para orientar pesquisa ou teste: inferência material não autoriza escrita, default, neutralização, retry ou status live pronto.

## Arquitetura inviolável

- Fazer o Núcleo 1 produzir apenas fatos neutros da API, evidências, proveniência, lacunas e saturação. O objetivo pode limitar o corpus, mas não transforma uma operação em pivot, resolver ou passo dentro do modelo.
- Fazer o Núcleo 2 existir somente como processo cognitivo interno de lowering. Não criar arquivo, schema, contrato de tarefa, handoff, plano de design serializado ou workflow DSL para representá-lo.
- Fazer o Núcleo 3 escrever fixtures e testes de aceite antes da implementação e então produzir um CLI específico para a tarefa.
- Não exigir engine universal nem interpretação do modelo factual em runtime. Compilar decisões no código específico é válido.
- Permitir literais específicos da API ou do domínio somente no módulo específico gerado, quando marcados no código, rastreados a fato oficial e cobertos por teste.
- Manter transporte, envelope, journal e confirmação compartilháveis livres de nomes de endpoint, campos, enums, recursos e regras da tarefa.
- Voltar à descoberta quando o lowering ou a implementação revelar um fato ausente. Nunca contornar uma lacuna para fazer o código funcionar.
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

Não entregar artefato de Núcleo 2, `agent-first.yaml`, contrato de tarefa ou workflow DSL. `INPUT.yaml`, rastreabilidade final, testes e dados operacionais de uma execução não são N2 quando não codificarem sequência, branches, guards ou decisões para dirigir o CLI.

Copiar para `INPUT.yaml` o objetivo e as restrições recebidos sem reinterpretá-los, as fontes iniciais e seus hashes. Numerar cada cláusula do objetivo para permitir rastreio; registrar addenda separadamente, nunca reescrever a entrada original.

Registrar em `EXECUCAO.md`: instalação, comando de uso, testes executados, resultado de mutation e E2E, status live, status build, gaps e validação real. `MANIFEST.sha256` cobre todos os demais arquivos e exclui somente a si próprio; a verificação independente é atestado externo sobre o hash desse manifesto, nunca altera o pacote.

Usar estes estados:

- live: `READY_LIVE` ou `BLOCKED_LIVE`;
- build: `BUILD_CANDIDATE` ou `BUILD_BLOCKED`;
- verificação independente: `pending`, `passed` ou `failed`.

O executor declarar no máximo `BUILD_CANDIDATE` e `independent_verification: pending`. Ausência de credencial pode manter `BLOCKED_LIVE` sem impedir `BUILD_CANDIDATE`.

## Passe 1 — descobrir até saturar

Partir do objetivo para delimitar quais capacidades investigar. Identificar a escrita candidata e as operações de consulta, identidade e observação relacionadas, sem gravar seus papéis no modelo factual. Para cada valor que a tarefa aparenta consumir, localizar uma origem oficial ou uma lacuna.

Inspecionar, para cada operação do fecho, página, schema, exemplo, nota, rodapé e link oficial relacionado. Extrair:

- base URL, autenticação, método, path, encoding e content type;
- campos usados, requiredness, nulabilidade, tipos, constraints, enums e semântica de omissão;
- envelopes, paginação completa, sucesso, vazio e todos os sinais de erro documentados;
- defaults, side effects e recursos relacionados que possam mudar;
- semântica de busca, identidade, unicidade, ambiguidade e normalização documentadas;
- idempotência, duplicata, timeout, commit desconhecido, read-back e reconciliação;
- observações capazes de provar efeitos pretendidos e proibidos.

Formar a fronteira de toda referência oficial encontrada que possa alterar esses fatos. Inspecionar cada referência ou excluí-la com justificativa verificável. Executar duas expansões finais sobre a fronteira completa, as operações e as lacunas. Encerrar somente quando ambas produzirem zero mudança material.

### Gate de descoberta

Reprovar o passe quando:

- alguma necessidade não apontar para fato ou lacuna bloqueante;
- algum comportamento por omissão, default, efeito, erro ou pós-condição pertinente estiver ausente;
- paginação declarada não estiver completa ou marcada como gap bloqueante;
- houver commit desconhecido sem estratégia documentada de reconciliação ou bloqueio;
- referências descobertas diferirem da união entre inspecionadas e exclusões justificadas;
- as duas passadas finais não cobrirem o mesmo conjunto pertinente ou tiverem mudança material.

## Passe 2 — persistir somente o modelo factual

Criar `model/api-model.yaml` em YAML legível por máquina. Registrar fatos com IDs estáveis, agrupados por API, recursos, operações, campos, constraints, omissões, efeitos, erros, paginação, identidade, confiabilidade e capacidades observáveis. Para cada fato material, apontar para uma ou mais evidências ou para um gap. Não usar campos como `pivot`, `resolver`, `step`, `slot`, `guard`, `transition` ou equivalentes orientados à tarefa.

Criar `model/provenance.yaml` como ledger. Para cada evidência, registrar ID, fato sustentado, URL oficial, versão ou data conhecida, data de acesso, locator preciso, excerto curto e status `documented` ou `validated`. Não promover composição inferida a fato; registrar o desconhecido como gap com impacto, comportamento seguro e autoridade ou experimento capaz de fechá-lo.

Criar schemas JSON 2020-12 mínimos para modelo, proveniência e rastreabilidade. Fechar objetos, tipar coleções e exigir IDs/refs usados. Validar cada instância no próprio schema; checar unicidade e refs por validação complementar.

Registrar no modelo a saturação: fronteira descoberta, referências inspecionadas, exclusões justificadas, conjuntos das duas passadas finais e contagem de mudanças materiais. Limitar o modelo ao fecho factual da tarefa sem incorporar ordem de execução ou decisões do lowering.

Validar parsing, IDs únicos, refs resolvíveis e estas igualdades por conjunto, derivando cada lado de origem distinta:

- necessidades factuais = fatos ou gaps correspondentes;
- erros documentados = erros modelados;
- omissões e efeitos documentados = omissões e efeitos modelados;
- paginações pertinentes = paginações completas ou bloqueadas por gap;
- referências descobertas = inspecionadas + exclusões justificadas;
- referências pertinentes = referências da primeira passada = referências da segunda passada.

### Gate do modelo factual

Reprovar quando houver placeholder, ref sem alvo, fato material sem evidência oficial, `unknown` sem gap, igualdade falsa ou conteúdo de workflow. Fazer qualquer correção factual no modelo e na proveniência antes de continuar.

## Passe 3 — fazer lowering sem artefato

Raciocinar internamente sobre como os fatos satisfazem o objetivo:

1. resolver inputs até obter identidades inequívocas;
2. estabelecer pré-condições e pós-condições observáveis;
3. escolher valores explícitos que neutralizem efeitos por omissão fora do objetivo;
4. posicionar uma única confirmação imediatamente antes do pivot;
5. definir write-ahead, idempotência, estados de commit desconhecido e reconciliação;
6. definir outcomes e correções estruturadas para vazio, ambiguidade, erro e bloqueio.

Não salvar esse raciocínio. Materializá-lo diretamente como casos de teste e, depois, como código específico. A prova final pode ligar comportamento a cláusula, fato, código e teste, mas nunca reconstituir a ordem do workflow. Se uma decisão depender de fato ausente, retornar ao Passe 1. Se depender de escolha humana não inferível, emitir pergunta ou bloqueio seguro no CLI.

### Gate do lowering

Prosseguir somente quando toda decisão executável tiver suporte factual ou política explícita do objetivo, consequência observável e caso de teste planejado. Reprovar qualquer escrita sem neutralização, confirmação, recuperação de commit desconhecido e pós-condições suficientes.

## Passe 4 — escrever testes antes do código

Criar fixtures com estado inicial completo, chamadas esperadas e estado final esperado. Implementar mock fiel apenas ao fecho, reproduzindo envelopes, paginação, erros, defaults e side effects documentados.

Escrever a suíte antes do código de produção e executá-la contra uma casca invocável que ainda não implemente o comportamento. A fase vermelha precisa falhar em asserção comportamental, não por import, sintaxe, dependência ou coleta. Registrar comando, resultado e hashes de modelo, fixtures e testes. Um checkpoint externo pode certificar a precedência; sem ele, declarar a ordem como evidência do executor, não como verificação independente. Preservar no pacote os testes que cubram:

- happy path e diff completo do estado final;
- pré-condições, pós-condições pretendidas e ausência de efeitos proibidos;
- `dry-run` e aborto com zero writes;
- uma única confirmação imediatamente antes do pivot e bypass explícito por `--yes`;
- resolver paginado até o fim, vazio, ambíguo e com erro;
- cada erro documentado relevante com outcome e correção estruturados;
- timeout antes do envio e após o envio;
- commit desconhecido sem retry cego, com read-back ou reconciliação;
- crash após write-ahead e `--resume` sem duplicação;
- bloqueio live para cada gap material;
- validação de todo outcome contra o schema do envelope;
- execução E2E pelo processo do CLI contra mock independente.

Para cada efeito perigoso por omissão:

1. iniciar recurso relacionado com valor distinguível;
2. provar no controle que omitir a neutralização causa o efeito;
3. provar que o CLI envia o valor explícito documentado;
4. comparar snapshots e provar que somente o efeito pretendido ocorreu;
5. remover ou alterar a neutralização e exigir que a suíte mate o mutante.

Quando a documentação sustentar que não há efeito perigoso, registrar `not_applicable` com evidência e ainda verificar o diff de estado. Incluir mutantes adicionais para retirar confirmação, paginação, write-ahead, reconciliação ou pós-condição; exigir que testes relevantes os matem.

### Gate dos testes

Reprovar quando os testes passarem sem implementação, o mock omitir comportamento pertinente, um oráculo se limitar à resposta HTTP, um controle negativo não demonstrar o risco ou algum mutante de segurança sobreviver.

## Passe 5 — construir o CLI específico

Implementar em Python 3 o menor vertical slice que faça os testes passarem. Expor um comando de negócio e:

- `--input <arquivo-ou->`, aceitando objeto JSON por arquivo ou stdin;
- `--json`, `--dry-run`, `--yes`, `--state-dir` e base URL configurável;
- `--resume <run-id>` para continuar a mesma intenção sem nova escrita.

Reservar stdout para um único envelope JSON e stderr para diagnóstico. Validar inputs antes de I/O. Nunca registrar segredo em log, fixture, journal ou output.

Manter um módulo específico da tarefa para endpoints, paths de campos, enums, regras oficiais, montagem de payload, interpretação de resposta e pós-condições. Marcar cada literal ou decisão material com `fact_id`, `objective_clause` e `method_rule` extraíveis. Não generalizar prematuramente nem carregar `api-model.yaml` como contrato executável.

Manter módulos compartilháveis agnósticos:

- transporte receber método, URL, headers e payload já construídos;
- envelope receber dados e códigos já decididos pelo módulo específico;
- journal persistir eventos genéricos append-only por `run_id`;
- confirmação exibir uma prévia recebida, sem conhecer o domínio.

Antes do pivot, exibir um `intent_preview` com valores escritos, identidades resolvidas, efeitos pretendidos e neutralizações; ligar a confirmação a seu `intent_hash`. Esses dados pertencem somente à invocação e não podem conter passos, branches ou regras reutilizáveis. Confirmar uma única vez. Fazer `dry-run` e aborto terminarem com zero writes.

Adquirir lock exclusivo por `run_id`. Persistir e sincronizar em disco, antes da rede, estados monotônicos `prepared` e `send_started`, a intenção, `intent_hash` e chave de idempotência quando suportada. O fingerprint canônico deve vincular comando, input, base URL, identidade não secreta da conta quando disponível, digest do modelo e versão do código; resume com qualquer divergência bloqueia. Somente `prepared` com prova durável de que nenhum envio começou pode enviar. `send_started` sem resultado é sempre `uncertain`: reconciliar por mecanismo documentado ou exigir ação humana, nunca reenviar automaticamente.

Criar `schemas/envelope.schema.json` em JSON Schema 2020-12. Exigir campos comuns `schema_version`, `run_id`, `command`, `outcome` e `state`. Cobrir ao menos:

- `preview`: `intent_preview`, `intent_hash`, efeitos e neutralizações;
- `ok`: dados, warnings e próximos passos;
- `dry_run`: a mesma prévia e zero writes;
- `blocked`: gaps e ação necessária;
- `uncertain`: intenção, evidência disponível e reconciliação necessária;
- `error`: canal, código estável, kind, retryable, campo, esperado, recebido e sugestão.

Fechar objetos, tipar coleções e validar exemplos e outputs reais contra o schema.

## Passe 6 — rastrear, verificar e entregar

Gerar `traceability.yaml` a partir dos marcadores do código somente após estabilizá-lo. Cada entrada deve conter localização final, literal ou comportamento, `fact_id`, `objective_clause`, `method_rule`, evidência oficial com URL e locator e testes que o protegem. Validar duas direções: todo fato consumido chega a código e teste; toda decisão específica no código chega a objetivo, fato, evidência e teste. Reprovar entrada manual sem marcador correspondente ou teste que continue verde quando a decisão é removida.

Executar:

- parsing do modelo e da proveniência, resolução de refs e igualdades de cobertura;
- validação do schema e de todos os envelopes emitidos;
- testes unitários, de integração e E2E em processo novo;
- fault injection de transporte, timeout e crash/resume;
- mutation dos controles de segurança e domínio;
- varredura de segredos, placeholders, artefato N2 e workflow DSL;
- extração dos marcadores, validação bidirecional e varredura de literais específicos fora do módulo de domínio;
- diff do mock provando efeito exato, zero efeito proibido e no máximo um write.

Não chamar a API real sem autorização e credencial explícitas. Se autorizado, executar primeiro uma leitura segura e aplicar os mesmos gates; registrar resultado sem expor segredo.

### Gate final

Declarar `BUILD_CANDIDATE` somente quando:

1. o pacote instalar e o comando reproduzir;
2. modelo, proveniência e schema parsearem e validarem;
3. descoberta estiver saturada e cada gap material bloquear com segurança;
4. não existir artefato N2, contrato de tarefa ou workflow DSL;
5. testes tiverem sido escritos antes do código e todos passarem;
6. resolvers, paginação, confirmação e neutralização passarem controles negativos;
7. commit desconhecido, reconciliação e resume não puderem duplicar a escrita;
8. pós-condições provarem o efeito solicitado e a ausência de efeitos proibidos;
9. mutation e E2E passarem;
10. rastreabilidade objetivo ↔ código ↔ fato ↔ evidência ↔ teste estiver completa e mecanicamente reexecutável;
11. infraestrutura compartilhável estiver agnóstica e literais de domínio confinados;
12. todos os outputs validarem no envelope.

Caso contrário, declarar `BUILD_BLOCKED`, conservar a evidência das falhas e entregar apenas código executável que falhe fechado no ponto bloqueado. Gerar `MANIFEST.sha256` por último sobre todos os demais arquivos e não alterar o pacote depois. O executor declara validação independente `pending` somente no relato final; um verificador separado publica seu atestado fora do pacote sobre o digest do manifesto.
