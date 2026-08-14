# Contratos dos artefatos

## Índice

1. Regras comuns
2. Goal Contract
3. ODG factual
4. IR mínima de decisão
5. Source map e RTM
6. Digests e mudança

## Regras comuns

Usar IDs globais, estáveis e qualificados. Resolver toda chave terminada em `_ref` ou
`_refs`. Fechar objetos nos schemas, proibir placeholders e distinguir `documented`,
`inferred`, `validated` e `unknown`. `unknown` material sempre aponta para gap.

Usar os templates em `assets/templates/` como ponto de partida e os schemas em
`assets/schemas/` como contrato mínimo. Copiar ambos para a entrega e versioná-los junto ao
pacote.

## Goal Contract

Preservar o objetivo original em `objective.verbatim`. Derivar `clauses[]` sem alterar o
sentido. Cada cláusula contém:

- `id` e texto atômico;
- `success_evidence[]` observável;
- `prohibited_effects[]` observável;
- `stop_conditions[]`;
- origem/autoridade.

Registrar `intent_authority` como `owner_instruction`, `owner_approval` ou
`canonical_contract`, com referência e digest quando disponível. Mudança sem nova
autoridade mantém `status: draft`.

Quality Attribute Scenario contém fonte, estímulo, ambiente, artefato, resposta e medida.
Priorizar somente qualidades que mudam arquitetura ou teste.

## ODG factual

Manter fatos da API independentes da tarefa. O ODG precisa representar operações,
resources, campos, resolvers factuais, relações `consumes|produces|writes`, sinais, erros,
efeitos, gaps e assurance. Não guardar sequência, guardas, thresholds, aprovação ou
retry da tarefa.

Fechar o modelo a partir das necessidades do Goal Contract e da IR, sem contaminar o N1:
o consumidor pede um fato; o N1 registra o fato evidenciado ou gap. Reabrir a pesquisa
quando o consumidor revelar ausência.

## IR mínima de decisão

Usar `design/decision-ir.yaml` como source semantics de build, não como configuração de
runtime. Limitar seu conteúdo a:

- refs do Goal Contract e do ODG;
- operações com papel `read|resolver|pivot|sub_pivot|readback|reconcile|compensate`;
- bindings, pré/pós-condições, efeitos proibidos e observações;
- resolvers e política de ambiguidade;
- decisões/guardas em tabelas fechadas;
- estados e transições quando o fluxo for stateful;
- authority e transação por escrita;
- outcomes e gaps bloqueantes.

Uma decisão inclui `id`, `kind`, entradas, tabela de casos, outcome e refs. Não usar prosa
como predicado. Quando a regra não puder ser representada sem código arbitrário, registrar
gap de compilação e bloquear; não inserir expressão executável não confiável.

Para cada escrita, exigir:

- chave lógica e escopo de idempotência;
- evento write-ahead anterior ao envio;
- classificação de resposta definitiva versus envio indeterminado;
- read-back e reconciliação por conteúdo;
- compensação ou declaração de irreversibilidade;
- postcondition e prohibited effects.

## Source map e RTM

O source map é uma relação de cobertura, não uma prova isolada. Cada decisão liga:

```text
goal clause -> fact/gap -> decision -> code location
            -> positive test -> adversarial test -> mutation/probe
```

Extrair localizações de código e IDs de testes mecanicamente. Derivar o oracle do Goal
Contract, ODG e IR; nunca calcular o esperado pela mesma função do CLI.

Gerar duas RTMs:

1. **intenção:** cláusula -> cenário -> briefing -> teste;
2. **tradução:** objetivo/fato/decisão -> código -> teste -> evidência.

Bloquear quando houver forward gap, backward orphan ou link suspeito após mudança.

## Digests e mudança

Usar SHA-256 sobre serialização canônica de Goal Contract, ODG, IR, schemas e source map.
Gravar digests no artefato consumidor. Mudança de digest invalida o consumidor e produz
`impact-report.json` com itens afetados, regressão selecionada e revisão necessária.

Não atualizar digest automaticamente para “ficar verde”. Revalidar semântica primeiro.

