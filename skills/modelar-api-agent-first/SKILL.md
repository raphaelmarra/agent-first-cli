---
name: modelar-api-agent-first
description: Use quando o usuário pedir para levantar ou modelar uma API, transformar documentação raw em ODG, executar o Núcleo 1 ou preparar o insumo do Núcleo 2 para uma tarefa de negócio.
---

# Modelar API agent-first — N1 v4.2-candidate

Produza um `odg.yaml` suficiente para o Núcleo 2 ou prove, sem inventar, por que o handoff está bloqueado.

Esta skill é autocontida. Não leia spec, histórico, bancada, modelo anterior ou arquivo local que não tenha sido fornecido como fonte da execução.

## Contrato da execução

Receba:

- uma tarefa de negócio;
- uma URL ou corpus inicial de documentação;
- autorizações adicionais explícitas, se houver.

Quando receber somente uma URL oficial, use apenas superfícies do provedor alcançáveis pela URL ou localizáveis nos domínios oficiais. Busca restrita a esses domínios é permitida. Fonte comunitária, tráfego e runtime exigem autorização explícita.

Não interrompa para pedir nova fonte, credencial ou autoridade. Esgote o escopo autorizado e, se faltar algo essencial, entregue `BLOCKED` com a autoridade e o experimento necessários.

Entregue somente `odg.yaml`. Não gere render, relatório ou arquivo auxiliar salvo solicitação explícita.

## Regras invioláveis

- Lacuna se registra; nunca se inventa.
- Classifique cada claim como `documented`, `inferred` ou `validated`; não misture os estados.
- Todo claim material aponta para fonte, locator e excerpt curto. Relações exigem evidência da relação.
- `odg.operational_core` deve bastar ao N2 sem raw, render, relatório ou ledger.
- Valor vazio não simula completude. Ausência material exige gap.
- N1 descreve fatos e capacidades. Sequência, FSM, gates, scorer, retries e risco por chamada pertencem ao N2.
- O executor emite uma alegação `READY | BLOCKED`; somente auditores externos emitem os vereditos do N1 e N2.

## Método por etapa

| Etapa | Método aplicado | Validação da etapa |
| --- | --- | --- |
| Pesquisa | protocolo auditável, link chaining e saturação | todo candidato classificado; duas expansões finais sem mudança material |
| Fecho | Consumer-Driven Contract | toda necessidade do N2 aponta para operação, resolver, recurso ou gap |
| Modelagem | Operation Contract e Resolver Contract | cada chamada é montável e cada resolução tem bindings e outcomes completos |
| Persistência | Canonical IR em YAML + proveniência por campo/relação | uma fonte única; refs íntegras; nenhum fato operativo só fora do core |
| Garantia | autochecagem + auditoria independente posterior | executor não se autoaprova; `READY` ou `BLOCKED` é atacado externamente |

## Execução

### 1. Pesquisar até saturar

Mantenha duas coleções distintas:

- `source_queue`: documentos e superfícies a visitar — navegação, índices, specs/OpenAPI, `llms.txt`, sitemaps, páginas irmãs e links em tabelas, exemplos, erros e prosa;
- `operation_candidates`: operações/capacidades descobertas, que formam o denominador de cobertura operacional.

Expanda a fila por quatro perguntas:

1. quais superfícies e versões oficiais ainda não foram classificadas?;
2. de onde vêm entidades, referências, defaults e vocabulários da tarefa?;
3. como funcionam erros, side effects, duplicata, unknown commit, idempotência e read-back?;
4. que fonte oficial ainda poderia responder cada gap material?

Toda fonte termina em `visited | excluded | access_gap`. Toda operação candidata entra no denominador operacional e termina em `modeled_deep | stub_external | excluded | access_gap`. Nenhuma operação descoberta pode desaparecer do denominador; `pending` não é estado final.

Registre buscas, visitas, versões, duplicatas e divergências. Pare apenas após duas expansões completas consecutivas sem novo candidato pertinente, operação/resolver, evidência que altere contrato/gap, divergência ou controle de risco.

Cada expansão final deve revisitar a fila inteira ainda pertinente: superfícies/versões, candidatos operacionais, dependências do fecho e gaps materiais. Duas queries diferentes não equivalem a duas expansões. Registre a fronteira examinada antes da passada e o que foi descoberto depois; só aceite a passada quando `material_changes` estiver vazio.

Só declare ausência com fontes e queries tentadas, resultado negativo e razão de cobertura. Bloqueio de acesso encerra apenas o ramo bloqueado.

### 2. Derivar o fecho da tarefa

Identifique a capacidade pivot pelo objetivo. Para cada input ou referência necessária, descubra como coletar, resolver ou derivar o valor e repita para as novas dependências.

Não transforme a tarefa em “payload pronto” nem presuma IDs já resolvidos. Cada input da tarefa deve apontar para os campos consumidores. Marque sua obrigatoriedade apenas quando ela vier do briefing ou de evidência da API; caso contrário use `unknown` com gap. Identificador não fornecido exige resolver completo ou gap bloqueante.

Quando houver escrita, inclua no fecho:

- resolução de entidades e referências realmente usadas;
- fontes de defaults e vocabulários;
- detecção de duplicata e reconciliação depois de resposta perdida;
- read-back da escrita;
- side effects, recursos escritos e escritas aninhadas candidatas a sub-pivot.

Em tarefa somente de leitura, declare controles de escrita como `not_applicable`; não crie gaps artificiais.

Encerre quando toda necessidade apontar para operação, resolver, recurso ou gap classificado. Não receba uma lista pré-selecionada como resposta e não resuma auxiliares como `key_inputs`/`key_outputs`.

### 3. Modelar o core operacional

Em `odg.operational_core`, registre obrigatoriamente:

- `api`: identidade, versão, base URLs e autenticação;
- `target_task`: objetivo, pivot, política de fecho, inputs e refs do fecho;
- `operations`: contratos invocáveis de todas as operações do fecho;
- `resolvers`: contratos de resolução completos;
- `resources`: entidades afetadas que não são endpoints;
- `edges`: relações `consumes`, `produces` e `writes` campo a campo;
- `examples`: exemplos embutidos;
- `gaps`: desconhecidos com impacto operacional;
- `handoff_claim`: `READY | BLOCKED`, gaps bloqueantes e auditoria externa pendente.

Cada operação deve declarar capacidade; método/path/base URL/auth/encoding/content type; envelopes e campos de request/response; paginação e outcomes; constraints; erros; when-to-use/not-to-use; side effects; risco `read|write|destructive`; papel nativo documentado; idempotência, duplicata, unknown commit e read-back; evidências e gaps.

Cada campo necessário deve ter ID/path estável, tipo, requiredness, nullability, formato, vocabulário aberto/fechado, default documentado, `slot`, `match_role` e refs de constraints, bindings, evidências e gaps.

Use `slot: informable` para valor fornecido que restringe uma busca, `requestable` para valor recuperável da API e `data` para dado de payload sem papel de busca. Use `match_role: blocking-key` para chave exata que bloqueia/estreita candidatos, `match-evidence` para evidência de comparação, `none` quando não participa do match e `unknown` com gap quando não for determinável.

Cada resolver deve declarar objetivo, operação usada, query bindings, blocking keys, exatidão/unicidade conhecida, match evidence, sinais de ambiguidade, outcomes `success|empty|error` e bindings do campo produzido ao consumidor.

`native_role: match` só vale quando a API documenta match nativo. Usar uma busca como geradora de candidatos pertence ao resolver.

Cada aresta aponta para operações/recursos e campos existentes nos dois lados e declara propósito, evidência da relação, confidence e validação. Use um recurso como destino de `writes` quando o efeito não for outro endpoint.

Use `confidence: high` quando a relação estiver explícita na fonte ou validada em runtime; `medium` quando for inferência reproduzível apoiada por schemas/campos compatíveis; `low` quando for apenas plausível. Relação material `medium|low` exige gap; se o N2 depender dela, o gap é bloqueante. `validated: true` exige evidência `validated` e trace autorizado.

Oriente toda aresta da origem do dado/efeito para seu destino. Em `consumes`, `from` fornece dado já existente que `to` consome. Em `produces`, executar `from` produz o dado que habilita `to`. Em `writes`, `from` é a operação que muta e `to` é o recurso/campo afetado; nunca use endpoint como substituto do recurso.

Em `consumes|produces`, ambos os `field_ref` são obrigatórios. Em `writes`, use `field_ref: null` na origem para representar a operação inteira e no destino para representar o recurso inteiro.

Separe em cada erro o sinal, a condição e a ação corretiva. Condição e ação têm evidências independentes; sem fonte da ação, registre-a como `unknown`.

Todo sinal documentado em outcome `error` deve apontar para um contrato em `errors[]`. Se a fonte trouxer apenas o status, crie o contrato com esse sinal e gaps próprios para condição ou ação desconhecidas; não agregue sinais e omita seus contratos.

Para escrita, embuta valor estruturado, envelope, serialização no wire e content type sustentados pela fonte. Rotule a transformação como `literal`, `normalized`, `translated` ou `composed`; composição nunca é `documented`.

### 4. Registrar a prova

Em `odg.assurance`, registre obrigatoriamente:

- escopo, fontes autorizadas e restrições;
- candidatos reconciliados e seus estados finais;
- ledger de pesquisa;
- regra e duas passadas finais de saturação;
- mapa de evidências;
- divergências;
- pesquisa negativa por gap;
- cobertura reproduzível: descobertos, classificados, pendentes e estado final.

Todo gap do core deve declarar sujeito, pergunta, impacto, `blocking_for`, comportamento seguro e ref da prova. A prova do gap inclui buscas, resultado negativo, autoridade adicional necessária, experimento exato e critério que o converteria.

Um gap é obrigatoriamente bloqueante para a tarefa quando força o N2 a reler raw, inventar um fato ou executar escrita sem controle seguro. Isso inclui ausência material de autenticação, serialização, requiredness, binding, outcome, duplicata/unknown commit ou read-back aplicável. Dúvida sobre o impacto bloqueia; não maquie `READY`.

Se o acesso impedir até identificar o pivot, use `pivot_ref: null`, registre o gap bloqueante e entregue `BLOCKED`. Nunca invente uma operação para preencher o contrato.

## Contrato estrutural embutido

Esta forma é parte da skill; não depende de schema ou exemplo externo. Substitua os marcadores e não deixe lista vazia quando houver conteúdo material.

Emita somente YAML em *block style*. Não use `{...}` nem coloque itens dentro de `[...]`; `[]` é permitido apenas para uma lista realmente vazia. Coloque entre aspas todo ID, ref, URL, path, locator, shape, pattern, excerpt e texto livre. Use `true`, `false` e `null` sem aspas. Essas regras também valem para valores aninhados em exemplos.

Todo `id` é globalmente único, minúsculo e qualificado por ponto. Use estes prefixos: `api.`, `base.`, `auth.`, `task.`, `slot.`, `op.`, `field.`, `resolver.`, `resource.`, `edge.`, `binding.`, `constraint.`, `error.`, `effect.`, `outcome.`, `signal.`, `example.`, `gap.`, `evidence.`, `source.`, `candidate.`, `search.`, `divergence.` e `gap-evidence.`. Toda chave terminada em `_ref` contém o ID exato do alvo; `_refs` contém apenas esses IDs. Nunca use nome curto, YAML path ou texto livre como ref. IDs de campo incluem o dono e o lado `request|response|resource`.

```yaml
odg:
  contract_version: "n1-odg/4.2-candidate"
  operational_core:
    api:
      id: "<api-id>"
      version:
        value: "<version-or-unknown>"
        evidence_refs: []
        gap_ref: null
      base_urls:
        - id: "<base-url-id>"
          url: "<url>"
          evidence_refs:
            - "<evidence-ref>"
      auth_schemes:
        - id: "<auth-id>"
          type: "<type>"
          fields:
            - id: "<auth-field-id>"
              name: "<name>"
              placement: "<header-or-query-or-body-or-cookie>"
              required: true
              evidence_refs:
                - "<evidence-ref>"
              gap_ref: null
          evidence_refs:
            - "<evidence-ref>"
          gap_ref: null
    target_task:
      id: "<task-id>"
      objective: "<objective>"
      pivot_ref: "<operation-ref-or-null-when-BLOCKED>"
      closure_policy: "<policy>"
      input_slots:
        - id: "<slot-id>"
          type: "<type>"
          cardinality: "<one-or-many>"
          description: "<text>"
          requiredness:
            value: "<true-or-false-or-unknown>"
            epistemic_status: "<documented-or-inferred-or-validated-or-unknown>"
            evidence_refs: []
            gap_ref: null
          consumer_field_refs:
            - "<request-field-ref>"
      operation_refs: []
      resolver_refs: []
      resource_refs: []
      blocking_gap_refs: []
    operations:
      - id: "<operation-id>"
        capability:
          action: "<action>"
          resource: "<resource>"
          evidence_refs:
            - "<evidence-ref>"
        invocation:
          method: "<method>"
          path: "<path>"
          base_url_ref: "<base-url-ref>"
          auth_ref: "<auth-ref>"
          encoding: "<encoding>"
          content_type: "<content-type>"
          evidence_refs:
            - "<evidence-ref>"
          gap_refs: []
        request:
          envelope:
            shape: "<shape-or-null>"
            evidence_refs: []
            gap_ref: null
          fields:
            - id: "<field-id>"
              path: "<path>"
              type: "<type>"
              required: "<true-or-false-or-conditional-or-unknown>"
              nullable: "<true-or-false-or-unknown>"
              format: null
              vocab:
                mode: "<open-or-closed-or-unknown>"
                values: []
              documented_default: null
              slot: "<informable-or-requestable-or-data>"
              match_role: "<blocking-key-or-match-evidence-or-none-or-unknown>"
              constraint_refs: []
              default_binding_refs: []
              evidence_refs: []
              gap_ref: null
        response:
          success_envelope:
            shape: "<shape>"
            evidence_refs: []
            gap_ref: null
          error_envelope:
            shape: "<shape>"
            evidence_refs: []
            gap_ref: null
          parser_layers:
            - "<layer>"
          pagination:
            mode: "<none-or-kind>"
            request_field_refs: []
            response_field_refs: []
            evidence_refs: []
            gap_ref: null
          outcomes:
            - id: "<outcome-id>"
              kind: "<success-or-empty-or-error>"
              signals:
                - kind: "<http-status-or-body-code-or-message-pattern-or-empty-collection>"
                  path: null
                  value: "<value>"
                  evidence_refs:
                    - "<evidence-ref>"
              field_refs: []
              error_refs: []
              evidence_refs: []
              gap_ref: null
          fields:
            - id: "<field-id>"
              path: "<path>"
              type: "<type>"
              required: "<true-or-false-or-conditional-or-unknown>"
              nullable: "<true-or-false-or-unknown>"
              format: null
              vocab:
                mode: "<open-or-closed-or-unknown>"
                values: []
              documented_default: null
              slot: "<informable-or-requestable-or-data>"
              match_role: "<blocking-key-or-match-evidence-or-none-or-unknown>"
              constraint_refs: []
              default_binding_refs: []
              evidence_refs: []
              gap_ref: null
        semantics:
          when_to_use:
            value: "<text>"
            evidence_refs:
              - "<evidence-ref>"
            gap_ref: null
          when_not_to_use:
            value: "<text-or-unknown>"
            evidence_refs: []
            gap_ref: null
          side_effects:
            - id: "<effect-id>"
              resource_ref: "<resource-ref>"
              effect: "<effect>"
              evidence_refs:
                - "<evidence-ref>"
              gap_ref: null
        api_risk:
          value: "<read-or-write-or-destructive>"
          evidence_refs:
            - "<evidence-ref>"
        native_role:
          value: null
          evidence_refs: []
          gap_ref: null
        idempotency:
          value: "<true-or-false-or-unknown-or-not_applicable>"
          epistemic_status: "<documented-or-inferred-or-validated-or-unknown>"
          scope: null
          key_field_ref: null
          duplicate_signal_ref: null
          unknown_commit:
            reconciliation_operation_ref: null
            query_binding_refs: []
            safe_behavior: "<behavior-or-not_applicable>"
          read_back_ref: null
          evidence_refs: []
          gap_ref: null
        constraints:
          - id: "<constraint-id>"
            type: "<requires-or-only_one-or-all_or_none-or-zero_or_one-or-at_least_one>"
            field_refs:
              - "<field-ref>"
            predicate: null
            evidence_refs:
              - "<evidence-ref>"
            gap_ref: null
          - id: "<relational-constraint-id>"
            type: "relational"
            field_refs:
              - "<field-ref>"
            predicate:
              left_field_ref: "<field-ref>"
              operator: "<eq-or-ne-or-gt-or-gte-or-lt-or-lte-or-in-or-not_in-or-matches>"
              right_field_ref: null
              literal: null
            evidence_refs:
              - "<evidence-ref>"
            gap_ref: null
        errors:
          - id: "<error-id>"
            signal:
              http_status: null
              api_code: null
              message_pattern: null
              location: "<global-or-item>"
              evidence_refs:
                - "<evidence-ref>"
            condition:
              value: "<condition>"
              evidence_refs:
                - "<evidence-ref>"
              gap_ref: null
            corrective_action:
              status: "<documented-or-unknown>"
              value: null
              evidence_refs: []
              gap_ref: null
        example_refs: []
        evidence_refs: []
        gap_refs: []
    resolvers:
      - id: "<resolver-id>"
        goal: "<goal>"
        operation_ref: "<operation-ref>"
        query_bindings:
          - id: "<binding-id>"
            from: "<source-ref>"
            to: "<request-field-ref>"
            transform: "<transform>"
            condition: "<condition>"
            required: true
            evidence_ref: "<evidence-ref>"
            gap_ref: null
        blocking_keys:
          - field_ref: "<field-ref>"
            exactness: "<exact-or-partial-or-unknown>"
            uniqueness_value: "<true-or-false-or-unknown>"
            uniqueness_epistemic_status: "<documented-or-inferred-or-validated-or-unknown>"
            evidence_refs: []
            gap_ref: null
        match_evidence:
          - field_ref: "<field-ref>"
            semantics: "<meaning>"
            evidence_refs:
              - "<evidence-ref>"
        ambiguity:
          signals_available:
            - id: "<signal-id>"
              kind: "<candidate-count-or-score-gap-or-exact-key-collision-or-field-disagreement>"
              source_field_refs: []
              evidence_refs: []
              gap_ref: null
          behavior: "<behavior-or-unknown>"
          evidence_refs: []
          gap_ref: null
        outcomes:
          success:
            condition: "<condition>"
            produced_field_refs: []
          empty:
            condition: "<condition>"
            produced_field_refs: []
          error:
            condition: "<condition>"
            produced_field_refs: []
        produced_bindings:
          - id: "<binding-id>"
            from: "<response-field-ref>"
            to: "<consumer-field-ref>"
            transform: "<transform>"
            condition: "<condition>"
            evidence_ref: "<evidence-ref>"
            gap_ref: null
        evidence_refs: []
        gap_refs: []
    resources:
      - id: "<resource-id>"
        type: "<type>"
        fields:
          - id: "<field-id>"
            path: "<path>"
            type: "<type>"
            evidence_refs:
              - "<evidence-ref>"
        evidence_refs:
          - "<evidence-ref>"
    edges:
      - id: "<edge-id>"
        type: "<consumes-or-produces-or-writes>"
        from:
          owner_ref: "<operation-or-resource-ref>"
          field_ref: null
        to:
          owner_ref: "<operation-or-resource-ref>"
          field_ref: null
        purpose: "<resolver-or-default-or-readback-or-dedupe-or-side-effect>"
        epistemic_status: "<documented-or-inferred-or-validated>"
        evidence_ref: "<evidence-ref>"
        confidence: "<high-or-medium-or-low>"
        validated: false
        gap_ref: null
    examples:
      - id: "<example-id>"
        operation_ref: "<operation-ref>"
        kind: "<request-or-response>"
        structured_value: null
        serialized_wire: null
        content_type: "<content-type>"
        transformation: "<literal-or-normalized-or-translated-or-composed>"
        epistemic_status: "<documented-or-inferred-or-validated>"
        evidence_ref: "<evidence-ref>"
        gap_ref: null
    gaps:
      - id: "<gap-id>"
        subject_ref: "<ref>"
        question: "<unknown>"
        impact: "<impact>"
        blocking_for: []
        safe_behavior: "<behavior>"
        assurance_ref: "<gap-evidence-ref>"
    handoff_claim:
      result: "<READY-or-BLOCKED>"
      blocking_gap_refs: []
      external_audit: "pending"
  assurance:
    scope:
      seed_refs:
        - "<source-ref>"
      allowed_sources: []
      access_date: "<date>"
      restrictions: "<text>"
    sources:
      - id: "<source-id>"
        kind: "<url-or-corpus>"
        authority: "<authority>"
        ref: "<url-or-corpus-ref>"
        version: "<version-or-unknown>"
        accessed_at: "<date>"
        state: "<visited-or-excluded-or-access_gap>"
        reason: "<reason>"
    operation_candidates:
      - id: "<candidate-id>"
        operation_ref: null
        discovered_from: "<source-ref>"
        state: "<modeled_deep-or-stub_external-or-excluded-or-access_gap>"
        reason: "<reason>"
        evidence_refs: []
    search_ledger:
      - id: "<search-id>"
        question: "<question>"
        source_refs: []
        result: "<result>"
        generated_candidate_refs: []
        material_changes: []
    saturation:
      rule: "two-complete-expansions-without-material-change"
      final_passes:
        - sequence: 1
          source_frontier_refs: []
          candidate_frontier_refs: []
          gap_refs: []
          search_refs: []
          discovered_source_refs: []
          generated_candidate_refs: []
          material_changes: []
        - sequence: 2
          source_frontier_refs: []
          candidate_frontier_refs: []
          gap_refs: []
          search_refs: []
          discovered_source_refs: []
          generated_candidate_refs: []
          material_changes: []
      result: "<saturated-or-saturated_with_access_gaps>"
    evidence:
      - id: "<evidence-id>"
        source_ref: "<source-ref>"
        locator: "<locator>"
        excerpt: "<short-literal-excerpt>"
        epistemic_status: "<documented-or-inferred-or-validated>"
        transformation: "<literal-or-normalized-or-translated-or-composed>"
        support_refs: []
    divergences:
      - id: "<divergence-id>"
        subject_ref: "<ref>"
        variants: []
        impact: "<impact>"
        evidence_refs: []
    gap_evidence:
      - id: "<gap-evidence-id>"
        gap_ref: "<gap-ref>"
        searched_source_refs: []
        queries: []
        negative_result: "<result>"
        saturation_basis: "<basis>"
        missing_authority: null
        unlock_experiment: "<experiment>"
        pass_evidence: "<criterion>"
    coverage:
      operation_candidates_discovered: 0
      classified: 0
      pending: 0
      modeled_deep: 0
      stub_external: 0
      excluded: 0
      access_gap: 0
    validation:
      yaml_parser: "<parser-and-version>"
      syntax_ok: true
      structure_ok: true
      string_round_trip_ok: true
      error_coverage_ok: true
      unknown_keys: []
      duplicate_ids: []
      unresolved_refs: []
      forbidden_placeholders: []
```

Uma evidência contém `id`, `source_ref`, `locator`, `excerpt`, `epistemic_status` e `transformation`; `support_refs` aponta somente para IDs de outras evidências que sustentam uma inferência. Um binding contém origem, destino, transformação, condição e `evidence_ref`. Um gap contém pergunta, impacto, `blocking_for`, comportamento seguro e ref da sua prova.

Em outcomes `success|empty`, `error_refs` fica vazio. Em outcome `error`, `error_refs` contém todos e somente os contratos aplicáveis; cada contrato aparece em exatamente um outcome da operação.

Refs de default apontam para IDs de `produced_bindings`. A cobertura deve satisfazer `classified = modeled_deep + stub_external + excluded + access_gap`, `pending = 0` e `operation_candidates_discovered = classified`.

Em constraint `requires`, o primeiro `field_ref` exige os demais. `only_one`, `all_or_none`, `zero_or_one` e `at_least_one` operam sobre todo o conjunto e usam `predicate: null`. Somente `relational` usa o segundo shape e exatamente um entre `right_field_ref` e `literal` deve ser preenchido.

## Gate de entrega

Antes de entregar, confirme:

- carregue o arquivo final com um parser YAML disponível; não basta inspecionar o texto;
- percorra a árvore carregada e rejeite qualquer chave ausente ou desconhecida em relação ao contrato embutido;
- confirme zero ID duplicado, ref sem alvo e marcador `<...>` residual; registre parser e resultados em `assurance.validation`;
- confirme que todo string permaneceu idêntico depois do parse; truncamento ou chave nula inesperada reprova;
- confirme que todo sinal documentado de erro possui contrato em `errors[]` e registre `error_coverage_ok`;
- não há candidato pendente e a saturação está provada;
- cada uma das duas passadas finais cobre a fronteira completa de fontes, candidatos e gaps; uma lista vazia só é válida quando a fronteira correspondente realmente era vazia;
- toda necessidade da tarefa está fechada ou classificada como gap;
- todo input tem consumidor e proveniência de requiredness; nenhum payload opaco ou ID presumido substitui o fecho;
- toda operação do fecho é invocável e todo resolver possui bindings, ambiguidade e três outcomes;
- todas as refs de campo, constraint, binding, default, edge, evidence e gap resolvem;
- nenhum claim inferido ou composto está marcado como documentado;
- quando houver escrita, ela tem exemplo fiel, side effects, duplicata, unknown commit e read-back, ou gaps explícitos;
- o core continua suficiente quando assurance, raw, renders e relatórios são ocultados;
- nenhum requisito material foi satisfeito apenas por valor vazio ou `unknown` sem `gap_ref` e impacto.

Use `READY` somente se todos os gates passarem e não houver gap bloqueante. Caso falte fato, acesso ou autoridade essencial, use `BLOCKED` e indique o experimento que pode desbloquear.

Nunca emita `CONFORMIDADE_N1=PASS` ou `PRONTIDAO_N2=PASS`; esses vereditos pertencem à bancada independente.
