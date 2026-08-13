---
name: construir-cli-agent-first-e2e
description: Use quando for preciso transformar uma tarefa de negócio e a documentação de uma API em um CLI agent-first funcional, seguro e testado, cobrindo descoberta, modelagem, workflow, implementação e validação numa única execução.
---

# Construir CLI agent-first E2E — candidata v0.2

Receba uma tarefa e documentação de API. Entregue o código executável, seus contratos internos e testes. Execute o trabalho em passes internos; não exponha N1, N2 e N3 como handoffs separados.

Esta skill é autocontida. Não leia specs, skills separadas, históricos, bancadas ou modelos locais que não tenham sido fornecidos como entrada. Use fontes oficiais alcançáveis a partir do corpus inicial ou localizáveis nos domínios oficiais. Fonte comunitária, credencial e chamada à API real exigem autorização explícita.

## Entrada e saída

Receba:

- objetivo de negócio;
- URL ou corpus inicial da API;
- diretório de saída;
- credenciais ou restrições adicionais, quando fornecidas.

Não pare por falta de credencial. Construa e teste contra mock fiel; marque a validação real como pendente. Pare uma escrita em runtime quando faltar fato necessário para executá-la com segurança, mas ainda entregue o pacote funcional com erro estruturado.

Entregue somente:

```text
<destino>/
  contracts/
    agent-first.yaml
    agent-first.schema.json
    envelope.schema.json
  cli/
  tests/
  fixtures/
  pyproject.toml
  EXECUCAO.md
```

`EXECUCAO.md` deve ser curto: comando de instalação, comando de uso, testes executados, status live, status build, gaps, hash do pacote e validação independente.

Status live avalia se a operação real pode ser executada. Status build avalia a qualidade do pacote. Um pacote pode ser `BUILD_CANDIDATE` e permanecer `BLOCKED_LIVE`.

## Regras invioláveis

- Registrar lacuna; nunca inventar fato da API.
- Tratar fato material sustentado somente por inferência como gap bloqueante. Inferência orienta pesquisa e teste; nunca autoriza escrita, default, neutralização, retry ou `READY_LIVE`.
- Modelar somente o fecho necessário à tarefa, não a API inteira.
- Manter fatos da API e política da tarefa em `agent-first.yaml`; não escondê-los no código.
- Interpretar o contrato em runtime. Endpoint, campo, default, efeito, erro e binding específicos da API não podem ser regra hardcoded na engine.
- Não acessar o input de negócio por chaves literais específicas. Requiredness, paths, tipos e constraints devem ser percorridos a partir do contrato.
- Fazer o workflow retornar ao passe anterior quando descobrir uma ausência. Nunca contornar o contrato para fazer o código funcionar.
- Tratar omissão de campo como comportamento, não como ausência de comportamento.
- Neutralizar por valor explícito todo default que cause efeito fora do objetivo. Se não houver neutralização documentada, bloquear antes da escrita.
- Persistir intenção antes de escrever. Timeout após envio produz estado `incerto`, nunca retry cego.
- Validar estado final e efeitos proibidos; resposta `200` ou `OK` não prova sucesso da tarefa.
- Autoteste não certifica a entrega. O executor declara no máximo `BUILD_CANDIDATE`; somente um verificador independente sobre o hash congelado pode declarar `BUILD_READY`.

## Stack metodológico obrigatório

| Passe | Método | Uso nesta skill | Aceite do passe |
| --- | --- | --- | --- |
| 1. Descobrir | pesquisa auditável + Consumer-Driven Contract + vertical slice | saturar somente o fecho que o comando precisa | toda necessidade aponta para fato com evidência ou gap bloqueante |
| 2. Modelar | IOPE + Operation Contract + Resolver Contract + proveniência | tornar chamadas, resoluções, defaults e efeitos explícitos | contrato parseia; refs resolvem; cobertura documental é igualdade de conjuntos |
| 3. Projetar | FSM + Design by Contract + pivot transacional | compilar fatos em passos, guardas, HITL e recuperação | nenhuma decisão executável depende de prosa ou do raw |
| 4. Especificar | Specification by Example + avaliação por estado final | escrever fixtures, oráculos e testes antes do código | testes falham sem implementação e incluem controles negativos |
| 5. Construir | contratos como dados + vertical slice | implementar engine e comando completo | engine interpreta o contrato e comando roda contra mock |
| 6. Verificar | Translation Validation + fault injection + mutation testing | atacar tradução, efeitos e recuperação | suíte passa e mutações intencionais são detectadas |

Não acrescentar metodologia sem declarar o risco único que ela cobre. Não produzir artefato que nenhuma etapa consome.

## Passe 1 — descobrir o fecho

Partir do objetivo e identificar a escrita pivot. Repetir para cada valor necessário até que ele seja:

- fornecido pela tarefa;
- produzido por leitura ou resolver;
- derivado por regra documentada;
- ou representado por gap.

Para cada operação do fecho, examinar a página, schemas, exemplos, notas, rodapés e links oficiais relacionados. Extrair:

- método, path, base URL, autenticação, encoding e content type;
- campos usados, requiredness, constraints, enums e comportamento quando omitidos;
- envelopes, paginação, outcomes e todos os sinais de erro documentados;
- defaults, side effects e recursos relacionados que podem ser escritos;
- idempotência, duplicata, unknown commit e read-back;
- exemplo real ou composição explicitamente marcada como inferida.

Antes das passadas finais, formar a fronteira de páginas, schemas, exemplos, notas e links oficiais encontrados que possam alterar campos, omissões, defaults, erros ou recursos relacionados. Inspecionar cada ref ou excluí-la com motivo verificável.

Executar duas expansões finais sobre essa fronteira completa, as operações e os gaps. Parar somente quando ambas produzirem zero mudança material. Registrar refs da fronteira e das duas passadas; duas queries isoladas não contam.

### Gate de descoberta

Reprovar o passe quando:

- uma necessidade não tiver fato nem gap;
- um `unknown` material não tiver `gap_ref`;
- uma operação usada estiver rasa ou depender de raw;
- um status, default ou efeito documentado não estiver representado;
- paginação declarada não tiver campos completos nem gap;
- `discovered_relevant_refs != inspected_refs ∪ justified_excluded_refs`;
- as duas passadas não cobrirem exatamente o conjunto pertinente.

## Passe 2 — modelar o contrato único

Criar `contracts/agent-first.yaml` em YAML block style. Citar IDs, refs, URLs, paths, locators, excerpts e descrições. Texto livre pode explicar, nunca dirigir execução. Usar `true`, `false` e `null` sem aspas. Não usar mapas ou listas inline.

Usar este shape mínimo; substituir todos os marcadores. Listas vazias só são válidas quando não houver item real:

```yaml
contract_version: "agent-first-e2e/0.2-candidate"
task:
  id: "<task-id>"
  objective: "<objective>"
  command: "<business-command>"
  status: "<READY_LIVE-or-BLOCKED_LIVE>"
  pivot_ref: "<operation-ref>"
  operation_refs: []
  resolver_refs: []
  blocking_gap_refs: []
  inputs:
    - id: "<input-id>"
      type: "<type>"
      required: "<true-or-false-or-unknown>"
      consumer_field_refs: []
      evidence_refs: []
      gap_ref: null
sources:
  - id: "<source-id>"
    url: "<official-url>"
    version: "<version-or-unknown>"
    accessed_at: "<date>"
evidence:
  - id: "<evidence-id>"
    source_ref: "<source-ref>"
    locator: "<locator>"
    excerpt: "<short-excerpt>"
    status: "<documented-or-inferred-or-validated>"
runtime_types:
  bindings:
    - id: "<binding-id>"
      from_ref: "<source-ref-or-null>"
      literal: null
      destination:
        location: "<request-or-slot-or-state-or-output>"
        path: "<destination-path>"
      transform:
        kind: "<identity-or-string-or-integer-or-decimal-or-date-or-list-or-object-or-serialize_json-or-url_encode>"
        args:
          - name: "<arg-name>"
            value: "<arg-value>"
      evidence_refs: []
  signals:
    - id: "<signal-id>"
      channel: "<http_status-or-response_body-or-transport-or-journal>"
      path: "<path-or-null>"
      operator: "<equals-or-not_equals-or-exists-or-absent-or-matches-or-in-or-gt-or-gte-or-lt-or-lte>"
      expected: "<value-or-null>"
      evidence_refs: []
      gap_ref: null
  predicates:
    - id: "<predicate-id>"
      left_ref: "<ref-or-null>"
      operator: "<always-or-equals-or-not_equals-or-exists-or-absent-or-matches-or-in-or-gt-or-gte-or-lt-or-lte>"
      right_ref: "<ref-or-null>"
      right_literal: null
  actions:
    - id: "<action-id>"
      kind: "<continue-or-block-or-ask-or-retry_read-or-reconcile-or-emit_error-or-transition>"
      target_ref: "<ref-or-null>"
      parameters:
        - name: "<parameter-name>"
          value: "<parameter-value>"
api_model:
  base_url: "<base-url>"
  auth:
    type: "<type>"
    placement: "<placement>"
    name: "<name>"
    evidence_refs: []
    gap_ref: null
  resources:
    - id: "<resource-id>"
      identity_field_refs: []
  constraints:
    - id: "<constraint-id>"
      field_refs: []
      predicate_ref: "<predicate-ref>"
      evidence_refs: []
      gap_ref: null
  operations:
    - id: "<operation-id>"
      capability: "<capability>"
      invocation:
        method: "<method>"
        path: "<path>"
        encoding: "<encoding>"
        content_type: "<content-type>"
        evidence_refs: []
        gap_ref: null
      request:
        fields:
          - id: "<field-id>"
            path: "<field-path>"
            type: "<type>"
            required: "<true-or-false-or-conditional-or-unknown>"
            nullable: "<true-or-false-or-unknown>"
            format: "<format-or-none>"
            vocabulary:
              status: "<open-or-closed-or-unknown-or-not_applicable>"
              values: []
            constraint_refs: []
            default:
              status: "<documented-or-unknown-or-not_applicable>"
              value: null
              omission_effect_refs: []
              evidence_refs: []
              gap_ref: null
            evidence_refs: []
            gap_ref: null
      response:
        success_signal_refs: []
        empty_signal_refs: []
        error_contracts:
          - id: "<error-id>"
            signal_ref: "<signal-ref>"
            condition_predicate_ref: "<predicate-ref-or-null>"
            action_ref: "<action-ref>"
            evidence_refs: []
            gap_ref: null
        pagination:
          mode: "<none-or-kind>"
          request_binding_refs: []
          response_field_refs: []
          has_next_predicate_ref: "<predicate-ref-or-null>"
          evidence_refs: []
          gap_ref: null
        fields:
          - id: "<response-field-id>"
            path: "<field-path>"
            type: "<type>"
            required: "<true-or-false-or-conditional-or-unknown>"
            nullable: "<true-or-false-or-unknown>"
            format: "<format-or-none>"
            vocabulary:
              status: "<open-or-closed-or-unknown-or-not_applicable>"
              values: []
            constraint_refs: []
            evidence_refs: []
            gap_ref: null
      effects:
        - id: "<effect-id>"
          trigger_predicate_ref: "<predicate-ref>"
          resource_ref: "<resource-ref>"
          kind: "<create-or-update-or-delete-or-emit-or-unknown>"
          field_refs: []
          intended_by_task: false
          neutralization_binding_ref: "<binding-ref-or-null>"
          evidence_refs: []
          gap_ref: null
      reliability:
        idempotency: "<documented-or-emulated-or-unknown-or-not_applicable>"
        key_field_refs: []
        duplicate_signal_refs: []
        unknown_commit_action_ref: "<action-ref>"
        read_back_operation_ref: "<operation-ref-or-null>"
        evidence_refs: []
        gap_refs: []
      evidence_refs: []
      gap_refs: []
  resolvers:
    - id: "<resolver-id>"
      operation_ref: "<operation-ref>"
      input_refs: []
      query_binding_refs: []
      blocking_keys:
        - field_ref: "<field-ref>"
          exactness: "<exact-or-normalized>"
          uniqueness: "<unique-or-non_unique-or-unknown>"
          evidence_refs: []
      ambiguity_action_ref: "<action-ref>"
      produced_binding_refs: []
      outcomes:
        success_predicate_ref: "<predicate-ref>"
        empty_predicate_ref: "<predicate-ref>"
        error_signal_refs: []
      evidence_refs: []
      gap_refs: []
workflow:
  slots:
    - id: "<slot-id>"
      source: "<input-resolver-default-or-derived>"
      binding_ref: "<binding-ref>"
      confirmation: "<silent-implicit-explicit-open>"
  steps:
    - id: "<step-id>"
      kind: "<resolve-read-write-verify>"
      uses_ref: "<operation-or-resolver-ref>"
      input_binding_refs: []
      output_binding_refs: []
      precondition_predicate_refs: []
      success_predicate_refs: []
      on_error_action_ref: "<action-ref>"
  fsm:
    initial: "collecting"
    states:
      - id: "<state-id>"
        final: false
        outcome: "<outcome-or-null>"
    transitions:
      - from: "<state>"
        predicate_ref: "<predicate-ref>"
        to: "<state>"
        action_refs: []
  pivot:
    step_ref: "<write-step-ref>"
    confirmation: "required"
    plan_hash: "sha256-canonical-plan"
    preview_field_refs: []
    intended_effect_refs: []
    neutralized_effect_refs: []
  safety:
    invariants:
      - id: "<invariant-id>"
        resource_ref: "<resource-ref>"
        before_binding_refs: []
        after_binding_refs: []
        predicate_ref: "<predicate-ref>"
    dry_run_writes: 0
    abort_writes: 0
    timeout_after_write: "incerto"
  output_schema_ref: "contracts/envelope.schema.json"
gaps:
  - id: "<gap-id>"
    subject_ref: "<ref>"
    unknown: "<unknown>"
    impact: "<impact>"
    safe_behavior: "<behavior>"
    authority_or_experiment: "<authority-or-experiment>"
    blocking: true
validation:
  saturation:
    discovered_relevant_refs: []
    inspected_refs: []
    justified_exclusions:
      - ref: "<source-ref>"
        reason: "<verifiable-reason>"
    relevant_source_refs: []
    relevant_operation_refs: []
    relevant_gap_refs: []
    pass_1_source_refs: []
    pass_2_source_refs: []
    pass_1_material_changes: 0
    pass_2_material_changes: 0
  coverage:
    task_needs: []
    modeled_or_gapped_task_needs: []
    documented_error_signals: []
    modeled_error_signals: []
    documented_default_effect_refs: []
    modeled_default_effect_refs: []
    pagination_contract_refs: []
    complete_or_gapped_pagination_refs: []
  integrity:
    parser: "<parser-and-version>"
    syntax_ok: true
    unknown_without_gap: []
    unresolved_refs: []
    forbidden_placeholders: []
    api_literals_hardcoded_in_engine: []
```

Criar `contracts/agent-first.schema.json` em JSON Schema 2020-12. Fechar objetos com `additionalProperties: false`, exigir as chaves do shape, tipar todas as coleções e restringir enums aos valores declarados acima. O schema deve impor:

- IDs globalmente únicos e refs resolvíveis por validação complementar;
- exatamente um entre `from_ref` e `literal` em cada binding;
- exatamente um entre `right_ref` e `right_literal`, exceto no operador `always`;
- decisões de runtime somente por binding, signal, predicate, action ou ref tipada;
- descrições, evidências e gaps nunca interpretados como instrução executável.

Validar contrato e schema com parsers reais, validar o contrato contra o schema e executar round-trip sem perda semântica.

Quando `pagination.mode != none`, exigir binding de página, predicado `has_next` e laço até a última página; sem isso, registrar gap bloqueante. Para cada efeito fora do objetivo, exigir invariante com observações `before` e `after` não vazias e predicado não tautológico; se a API não permitir a observação, registrar a limitação e provar o estado final no mock independente.

### Igualdades obrigatórias

Comparar os conjuntos, não apenas suas contagens:

- `task_needs == modeled_or_gapped_task_needs`;
- `documented_error_signals == modeled_error_signals`;
- `documented_default_effect_refs == modeled_default_effect_refs`;
- `pagination_contract_refs == complete_or_gapped_pagination_refs`;
- `discovered_relevant_refs == inspected_refs ∪ refs(justified_exclusions)`;
- `relevant_source_refs == pass_1_source_refs == pass_2_source_refs`.

Derivar o lado documental de cada igualdade do ledger de evidências e o lado modelado das refs resolvidas. Não copiar ambos da mesma lista. O verificador externo reconstruirá o lado documental diretamente do corpus.

Reprovar qualquer placeholder, ref sem alvo, chave inesperada, `unknown` material sem gap ou declaração de integridade falsa.

## Passe 3 — projetar o workflow

Completar `workflow` no mesmo contrato. Fazer cada slot apontar para input, resolver, default documentado ou derivação reproduzível. Usar pergunta aberta somente após esgotar as fontes.

Classificar cada passo como `resolve | read | write | verify`. Colocar confirmação única imediatamente antes do pivot. Exibir na prévia:

- valores que serão escritos;
- identidade dos recursos resolvidos;
- efeitos pretendidos;
- defaults perigosos neutralizados;
- gaps assumidos;
- hash do plano.

Usar guardas tipadas e não ambíguas. Incluir estado `incerto` para timeout após escrita. Sair de `incerto` somente por read-back ou reconciliação documentada; sem ambos, parar com erro estruturado.

Quando o passe descobrir fato ausente, voltar ao Passe 1, atualizar `api_model` e repetir seus gates. Não ler raw diretamente do Passe 3 em diante sem atualizar o contrato.

### Gate do workflow

Reprovar quando:

- step, binding ou erro referenciar algo ausente no `api_model`;
- slot ficar implícito;
- uma guarda depender de prosa;
- uma escrita não tiver prévia, confirmação, efeito, neutralização e verificação;
- retry puder repetir escrita de resultado desconhecido;
- efeito fora do objetivo não estiver neutralizado ou bloqueado.

## Passe 4 — escrever primeiro os testes de aceite

Criar fixtures com estado inicial completo e objetivo final. Implementar um mock fiel apenas às operações do fecho. O mock deve reproduzir defaults e side effects documentados, inclusive os indesejados.

Para cada default que possa alterar recurso fora do objetivo:

1. criar um recurso relacionado preexistente com valores diferentes dos enviados na tarefa;
2. provar no teste de controle que chamar a operação sem neutralização altera esse recurso;
3. executar o CLI e provar que ele envia a neutralização explícita;
4. comparar snapshots e provar que somente o recurso pretendido mudou;
5. remover ou mutar a neutralização e confirmar que o teste falha.

Persistir esses controles na suíte entregue. Teste mutante ad hoc ou apenas relatado não satisfaz o gate.

Cobrir no mínimo:

- happy path e estado final completo;
- quando houver efeito implícito documentado: controle da omissão, recurso relacionado inalterado e teste mutante;
- quando não houver: ausência registrada como `not_applicable`, sustentada por evidência;
- `dry-run` e aborto com zero writes;
- resolver vazio e ambíguo;
- erro documentado com correção estruturada;
- timeout antes e depois do envio;
- crash após write-ahead e resume sem duplicação;
- envelope válido para todo outcome;
- modo live bloqueado quando houver gap material.

## Passe 5 — construir o CLI

Implementar em Python 3 uma engine pequena que carregue `agent-first.yaml` em runtime. Manter código específico de transporte em adapters; manter decisão da API e da tarefa no contrato.

Expor:

- comando de negócio, não apenas nome do endpoint;
- `--input <arquivo-ou->` para receber um objeto JSON da tarefa por arquivo ou stdin;
- `--json`, `--dry-run`, `--yes`, `--state-dir` e configuração de base URL;
- `--resume <run-id>` para retomar sem criar outra escrita;
- stdout somente para resultado estruturado e stderr para diagnóstico;
- journal JSONL append-only por run;
- write-ahead e chave de idempotência persistida antes do pivot;
- retomada por `run_id`;
- validação do envelope antes da emissão;
- nenhum segredo em log, fixture ou output.

Gerar `contracts/envelope.schema.json` com estes outcomes mínimos:

- `preview`: plano, `plan_hash`, efeitos pretendidos e neutralizados;
- `ok`: dados, warnings e próximos passos;
- `dry_run`: mesmo plano e zero writes;
- `blocked`: gaps e ação necessária;
- `error`: canal, código estável, kind, retryable, campo, esperado, recebido e sugestão.

Campos comuns: `schema_version`, `run_id`, `task`, `outcome` e `state`. Validar todos os exemplos e outputs reais contra o schema.

## Passe 6 — verificar e entregar

Executar parser, validação de schema, testes e varredura de hardcode. Demonstrar que cada path, campo, default, efeito e erro específico encontrado no código de produção é carregado do contrato. Literais em fixtures e testes são permitidos.

Derivar do contrato o conjunto de comando, paths de API, paths de campos, nomes de inputs e valores fechados; nenhum deles pode aparecer como decisão no código de produção. Reprovar acesso direto como `input["<campo-da-tarefa>"]`. Executar ainda um teste de tradução que altera no contrato uma regra não estrutural e prova que o comportamento muda sem editar a engine.

Revisar o diff de estado do mock:

- exatamente o efeito pedido ocorreu;
- nenhum recurso fora do objetivo mudou;
- a escrita ocorreu no máximo uma vez;
- `dry-run`, aborto e bloqueio produziram zero writes.

Se os testes próprios passarem, calcular o hash do pacote, declarar no máximo `BUILD_CANDIDATE` e registrar `independent_verification: pending`. Não alterar o pacote depois da auditoria começar.

## Critério de aceite da execução

O executor declara `BUILD_CANDIDATE` somente quando os itens 1–11 forem verdadeiros. Caso contrário, declara `BUILD_BLOCKED`. Um verificador independente declara `BUILD_READY` somente quando confirmar os 12 itens sobre o mesmo hash congelado:

1. pacote instalável e comando reproduzível;
2. contrato e schemas parseiam e o contrato valida no próprio schema;
3. todas as igualdades de cobertura passam por conjuntos derivados de origens distintas;
4. workflow não relê raw nem contém refs implícitas;
5. mock reproduz todos os defaults e efeitos documentados do fecho;
6. para cada efeito perigoso documentado, o controle prova que a omissão o causa; quando nenhum existir, a ausência tem evidência e é confirmada pelo verificador;
7. para cada efeito fora do objetivo, o CLI o neutraliza e testes persistidos de remoção e mutação detectam a mudança; quando nenhum existir, o item é `not_applicable` com evidência confirmada pelo verificador;
8. estado final, zero-write, erro, timeout e crash/resume passam;
9. todo output valida no schema;
10. zero regra específica da API ou da tarefa hardcoded na engine, confirmado por varredura derivada do contrato e teste de tradução;
11. `READY_LIVE` ou `BLOCKED_LIVE` corresponde aos gaps reais;
12. verificação independente passou sobre o hash congelado do pacote.

Não preencher o item 12 no autoteste. Se qualquer item 1–11 falhar, declarar `BUILD_BLOCKED`, manter evidência e não mascarar o defeito. Entregar código parcial somente quando ele for executável e falhar fechado no ponto bloqueado.
