---
name: construir-cli-agent-first
description: Use quando o ODG do Núcleo 1, o contrato de tarefa do Núcleo 2 e o schema de envelope estiverem prontos e for preciso executar o Núcleo 3 para construir um CLI agent-first e entregá-lo à validação independente.
---

# Construir CLI agent-first — candidata v0.2

## Papel

Transformar o ODG e o contrato da tarefa em um CLI funcional. A spec do N3 é a referência normativa; esta skill apenas conduz a execução.

Construir e testar o candidato. Não certificar a própria entrega: o veredito final pertence a um verificador independente.

## Entradas

Receber como entradas canônicas de runtime:

1. `odg.yaml` do N1;
2. contrato da tarefa do N2;
3. `envelope.schema.json` normativo;
4. comando de negócio e slice em escopo;
5. versão aplicável da spec N3.

Antes de construir, inventariar os outputs disponíveis dos runs de N1 e N2. Além das entradas canônicas, consultar quando necessário:

- N1: documentação renderizada, catálogo de lacunas, proveniência, métricas e exemplos serializados;
- N2: checklist, achados, decisões, renders, introspecção e demais evidências da geração do contrato.

Registrar no relatório o que foi consumido e o que foi descartado com motivo. Artefato auxiliar não substitui a fonte canônica: conflito com `odg.yaml`, contrato ou schema bloqueia a etapa e vira lacuna.

## Métodos essenciais

| Método | Etapa | Aplicação | Validação |
|---|---|---|---|
| Interpretação de contratos como dados | Construção | Derivar o comportamento do ODG e do contrato | Nenhuma regra do caso fica hardcoded na engine |
| Vertical slice | Construção | Implementar um comando de negócio ponta a ponta | O fluxo alcança o estado final esperado |
| Write-ahead + ledger de idempotência | Segurança | Persistir intenção e identidade antes da escrita | Crash + resume não duplica efeitos |
| Validação de contrato em runtime | Interface | Validar o envelope antes de emitir | 100% das saídas estruturadas passam no schema |
| Avaliação por estado final | Bancada | Comparar o estado completo do mock com o objetivo | Estado correto e nenhum efeito colateral |
| Suíte de conformidade independente | Handoff | Verificar o candidato a partir da spec | Requisitos aplicáveis cobertos sem autoteste como oráculo |

Método adicional deve declarar etapa, entrada, resultado e validação. Não reensinar o método dentro desta skill. Se uma entrada estiver ausente ou contraditória, registrar a lacuna e bloquear apenas o que ela impede.

## Entregável

Entregar um CLI que:

- interprete ODG e contrato em runtime, sem regra de negócio hardcoded;
- execute o slice de negócio ponta a ponta;
- ofereça interface não interativa e saída estruturada para agentes;
- preserve a sessão e retome após crash sem repetir escrita confirmada;
- respeite validação, risco, HITL, idempotência e tratamento do estado incerto;
- emita envelopes válidos e erros acionáveis;
- inclua testes próprios e instruções reproduzíveis de execução.

Ao final, entregar um pacote executável — não apenas arquivos de código — com implementação, testes, fixtures, comando de invocação e relatório de handoff.

## Etapas

### 1. Confirmar prontidão

Ler a spec N3 aplicável e validar a compatibilidade entre ODG, contrato e schema. Cruzar os elementos usados pelo slice. Registrar lacunas sem inventar bindings, defaults ou comportamento da API.

**Validação:** os três artefatos parseiam, as referências do slice resolvem e não existe divergência crítica aberta.

### 2. Construir o slice funcional

Implementar o menor caminho completo do comando de negócio. Derivar superfície, FSM, payloads, guardas, erros e efeitos dos artefatos recebidos. Manter a engine genérica e as decisões de negócio nos dados.

**Validação:** o comando percorre o fluxo completo contra um mock dirigido pelo ODG e chega ao estado esperado.

### 3. Tornar a execução segura e retomável

Adicionar validação antes do transporte, sessão, HITL não bloqueante, journal, write-ahead, ledger de idempotência, política de retry e recuperação do estado incerto. Persistir antes de produzir efeitos e reconciliar escrita sem resposta antes de reenviar.

**Validação:** crash seguido de resume alcança o mesmo estado final, sem duplicar escrita; abortar ou executar dry-run produz zero writes.

### 4. Fechar a interface agent-first

Expor o comando de negócio em modo não interativo, com help, JSON, exit codes e separação de stdout/stderr. Validar todo envelope antes de emiti-lo e impedir vazamento de credenciais.

**Validação:** 100% das saídas estruturadas validam contra o schema; erros indicam código e próxima ação; logs e artefatos não contêm segredos.

### 5. Testar e entregar

Executar os autotestes do candidato em ambiente limpo. Registrar comandos, escopo, inputs consumidos, decisões, lacunas e limitações. Congelar a entrega e encaminhá-la ao verificador independente.

**Validação:** os comandos registrados reproduzem os testes; a entrega declara `verificação independente: pendente`.

## Rotina de testes

1. Criar `cenario.md`, com critérios e inputs, e commitá-lo antes da execução.
2. Rodar os autotestes do executor e guardar o resultado bruto.
3. Congelar o candidato.
4. Rodar a suíte independente, derivada da spec e sem usar os autotestes como oráculo.
5. Executar os cenários de estado final, crash/resume, zero-write, HITL e envelopes.
6. Registrar o veredito e suas evidências. Correção exige novo candidato e nova bancada; evidência congelada nunca é reescrita.

## Formato e armazenamento

Se o cenário não definir outro destino, usar:

```text
<destino-do-candidato>/
  <pacote-cli>/             implementação
  tests/                    autotestes e fixtures do executor
  RELATORIO-EXECUTOR.md     escopo, inputs, comandos, resultados, decisões e lacunas

tests/bench/<id>/
  cenario.md                critério congelado antes da execução
  inputs/                   inputs ou referências pinadas usados pela bancada
  entrega-executor.yaml     caminhos, versão, comandos e status do candidato
  suite/                    testes do verificador independente
  runs/                     stdout, stderr, exit codes, logs e estado observado
  resultados.md             veredito final e limitações
```

Guardar estado operacional fora do pacote, em `<state_dir>/runs/<run-id>.jsonl`, conforme a spec. Não versionar credenciais. Se o repositório já possuir convenção mais específica no `cenario.md`, ela prevalece.

## Gate independente

O candidato só pode ser consolidado quando uma bancada externa confirmar:

1. estado final completo igual ao objetivo;
2. nenhum efeito colateral fora do objetivo;
3. nenhuma escrita duplicada sob crash e resume;
4. envelope válido em todas as saídas;
5. comportamento compatível com os requisitos aplicáveis da spec.

O executor não altera cenário, suíte, goldens, rubrica ou resultado da bancada.

## Regras invioláveis

- Lacuna se registra, não se inventa.
- O agente é cliente do CLI, nunca componente decisor do runtime.
- Timeout após escrita não autoriza reenvio cego.
- Autoteste não equivale a certificação.
- Resultado contra mock não prova integração com API real.

## Saída

Produzir o candidato executável, seus testes e o relatório de handoff. Se um gate próprio falhar, entregar a evidência do bloqueio em vez de declarar o CLI funcional.
