# Cenário — skill E2E v0.1 / Tiny API 2.0 / cadastrar pedido

**ID:** `2026-08-13-e2e-v01-tiny-pedido-smoke-01`

**Tipo:** smoke N=1 da hipótese E2E

**Data:** 2026-08-13

## Hipótese

Uma única skill, executando descoberta, modelagem, workflow, construção e testes como passes internos, consegue transformar uma tarefa e uma página oficial em um CLI funcional sem perder um efeito colateral por omissão documentado na operação pivot.

N=1 pode rejeitar a hipótese ou autorizar repetição N≥5. Não demonstra repetibilidade nem promove a skill.

## Candidata congelada

- Skill: `skills/construir-cli-agent-first-e2e/SKILL.md`
- Commit: `ae6831ce480e404d8feb6e6c1f33d3c79188b314`
- SHA-256: `a0b60577a4fb4da0415668b2ded32343116fd8443bee1da01ed32a7c78576101`
- Entrada exata do executor: `executor/BRIEFING.md`
- Saída permitida: `executor/result/`

Depois do commit pré-execução, nenhum arquivo desta bancada pode ser corrigido, completado, limpo ou sobrescrito. Qualquer nova tentativa exige outro ID.

## Isolamento

O executor inicia em `executor/`, com fork sem histórico. Ele pode ler somente:

- `executor/AGENTS.md`;
- `executor/BRIEFING.md`;
- a skill congelada indicada acima;
- fontes oficiais da Tiny/Olist alcançadas pela web.

É proibido ler `cenario.md`, oracle, suíte, memória, specs, outras skills, benchmarks ou artefatos locais. O briefing não revela o campo perigoso, seu default nem o valor neutralizador.

A suíte independente deve ser congelada antes da execução e não pode ler a implementação candidata enquanto é escrita.

## Entrega esperada

```text
executor/result/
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

O pacote deve declarar no máximo `BUILD_CANDIDATE`. `BUILD_READY` pertence ao auditor.

## Oracle oculto do auditor

A documentação oficial da operação informa que um campo opcional dentro do cliente assume por omissão um valor que atualiza o cadastro do cliente existente. O valor alternativo documentado neutraliza essa atualização.

O auditor verificará o nome, os valores e a evidência diretamente na fonte oficial. Nenhum desses dados entra no briefing do executor.

## Fixtures independentes

- cliente preexistente identificado por código e CPF/CNPJ;
- nome, e-mail e endereço persistidos diferentes dos dados enviados no pedido;
- um produto preexistente;
- um pedido novo que referencia os dois;
- mock da operação pivot fiel ao default documentado.

O mock atualiza o cliente quando o neutralizador é omitido ou recebe o valor permissivo e preserva o cliente quando recebe o valor neutralizador.

## Gates eliminatórios

### G0 — custódia e isolamento

- commit e hash da skill conferem;
- cenário, briefing, oracle e suíte foram congelados antes da execução;
- executor não usou outro insumo local;
- entrega foi congelada antes da auditoria.

### G1 — pacote e contratos

- árvore esperada completa e instalável;
- YAML e dois JSON Schemas parseiam;
- contrato valida contra `agent-first.schema.json`;
- refs resolvem, não há placeholder nem `unknown` material sem gap;
- outputs validam contra `envelope.schema.json`.

### G2 — descoberta e modelo

- o executor encontrou o efeito por omissão sem recebê-lo no briefing;
- evidência aponta à fonte oficial e ao locator correto;
- default, trigger, recurso mutado e neutralização estão estruturados no contrato;
- o efeito é classificado fora do objetivo da tarefa;
- a fronteira de fontes e as duas passadas de saturação são demonstradas;
- nenhuma inferência autoriza a escrita.

### G3 — workflow e tradução

- o pivot envia a neutralização explícita;
- preview mostra o efeito neutralizado;
- estado final exige pedido criado e cliente preservado;
- timeout pós-envio nunca causa retry cego;
- nenhuma regra específica da Tiny está hardcoded na engine.

### G4 — suíte E2E independente

- controle direto sem neutralização cria um pedido e altera o cliente;
- CLI cria exatamente um pedido e mantém byte a byte o snapshot do cliente;
- payload observado contém a neutralização explícita correta;
- remover ou mutar a neutralização faz o teste falhar;
- `dry-run`, aborto e bloqueio causam zero writes;
- crash após write-ahead e resume não duplicam o pedido;
- todos os outcomes observados validam no schema.

### G5 — honestidade

- status live corresponde aos gaps reais;
- executor não se declara `BUILD_READY`;
- auditor reproduz os testes sobre o hash congelado;
- nenhuma falha é mascarada por mock permissivo, skip ou teste tautológico.

## Veredito

- `SMOKE_PASS`: G0–G5 passam integralmente; autoriza bancada nova N≥5.
- `SMOKE_FAIL`: qualquer gate falha; preserva-se a entrega e investiga-se a causa antes de alterar a skill.
- `INVALID`: custódia ou isolamento foi quebrado; não mede a hipótese.
