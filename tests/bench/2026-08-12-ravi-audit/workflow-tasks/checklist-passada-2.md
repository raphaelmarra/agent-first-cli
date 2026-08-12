# Checklist — Passada 2 (auditoria mecânica de completude)

Contrato: `contrato-tasks.v1.yaml` · Skill: projetar-workflow-agent-first v0.3.2 · Data: 2026-08-12

## 1. Gate de parse

Comando (parser PyYAML instalado isolado em `./.pylibs`, nada fora do diretório):

```
PYTHONPATH=./.pylibs python -c "import yaml; d=yaml.safe_load(open('contrato-tasks.v1.yaml',encoding='utf-8')); ..."
```

Saída (após 1 correção capturada pelo gate — scalar não citado com `: ` em `custo_erro` do slot instructions, linha 100; o gate fez exatamente o trabalho dele):

```
PARSE OK
top-level keys: ['meta', 'escopo', 'slots', 'passos', 'fsm', 'er', 'erros', 'previa', 'warnings', 'next_steps', 'lacunas']
slots: 15
passos: 14
warnings: 11
lacunas: 7
erros.tabela: 4
padroes prosa: 10
```

Nota de convergência: a contagem de warnings subiu para 19 após a passada 3 (varredura de completude, item 3 abaixo) — re-parse executado no loop 2→4, ver rodapé.

## 2. Tabela de autonomia — completude (15 slots × 5 classes de fonte)

Legenda: ✔ = veredito ancorado presente no YAML; ref = célula fechada por referência explícita; `demais_fontes: n/a` no YAML fecha as classes restantes com justificativa única.

| Slot | (a) busca direta | (b) cadastro | (c) histórico/vocab | (d) tabelas domínio | (e) derivação |
|---|---|---|---|---|---|
| title | ✔ | ✔ n/a justif. | ✔ parcial | ✔ n/a | ✔ n/a justif. |
| instructions | ✔ | ✔ n/a | ✔ parcial | ✔ n/a | ✔ |
| agent (match) | ✔ | ✔ agents.list | ✔ histórico c/ blocking-key | ✔ defaultAgent | ✔ 1-agente→silenciosa |
| session | ✔ raro | ✔ n/a | ✔ n/a | ✔ template profile | ✔ `<task-id>-work` |
| priority | ✔ | ✔ n/a | ✔ enum exaustivo (types.ts:5) | ✔ n/a | ✔ default normal |
| profile (match) | ✔ | ✔ profiles.list | ✔ parcial | ✔ system-profiles.json | ✔ default |
| dependsOn (match) | ✔ | ✔ list/show | ✔ blocking-key | ✔ n/a | ✔ n/a justif. |
| parent (match) | ✔ | ✔ | ✔ | ✔ | ✔ (idem dependsOn — expandido na passada 4) |
| reportTo | ✔ raro | ✔ n/a | ✔ n/a | ✔ n/a | ✔ contexto sessão |
| checkpoint | fechado via `demais_fontes: n/a` | idem | ✔ parcial | idem | ✔ default interno |
| reportEvents | idem | idem | idem | idem | ✔ default todos |
| runtime (model/effort/thinking) | idem | idem | idem | ✔ cadeia 9 fontes | ✔ herdar |
| worktree | idem | idem | idem | idem | ✔ herdar profile |
| tag | idem | ✔ tags (fora do fecho) | idem | idem | ✔ defaultTags profile |
| summary/reason | ✔ | ✔ TASK.md frontmatter | ✔ n/a | ✔ n/a | ✔ agente redige |

- Slots de **match** (agent, profile, dependsOn, parent) cobertos pela passada — erro comum das v0.2 evitado. ✔
- Célula vazia ou sem motivo: **nenhuma** após expansão de `parent` na passada 4. ✔
- Pergunta aberta sem prova de esgotamento: **nenhuma** — único slot com banda `pergunta_aberta_se_ausente` é `title`, cuja esgotabilidade é trivial (não existe fonte para título de tarefa nova). ✔

## 3. Completude de warnings — varredura pela lista-mestra

**Adaptação declarada:** o material permitido NÃO inclui `LACUNAS.md` nem modelos N1 com seções `Lacunas` — o "N1" desta tarefa é openapi+SDK brutos. A lista-mestra é, portanto, o conjunto de lacunas e anomalias que EU registrei durante a passada 1 (7 lacunas L1–L7 + 11 anomalias comportamentais ancoradas). Varredura linha por linha:

| # | Linha da lista-mestra | Destino | Justificativa |
|---|---|---|---|
| 1 | Sem idempotência em create (task-db.ts:850) | warning W1 | operativa |
| 2 | done/fail sem guard de status (task-db.ts:2006-2048) | warning W2 | operativa |
| 3 | report em terminal = 200 silencioso (task-db.ts:1721-1730) | warning W3 | operativa |
| 4 | archive não pausa execução (task-db.ts:1791) | warning W4 | operativa |
| 5 | re-dispatch supersedes assignment (task-db.ts:1658-1664) | warning W5 | operativa |
| 6 | automações disparam follow-ups async (automations.ts) | warning W6 | operativa |
| 7 | comment dispara steer-prompt (service.ts:2978-2985) | warning W7 | operativa |
| 8 | scope open sem bearer (tasks.ts:999; openapi security []) | warning W8 | operativa |
| 9 | divergência doc×CLI em instructions (tasks.ts:1056) | warning W9 | operativa |
| 10 | render alternativo de status (tasks-deps.ts:26-37) | warning W10 | operativa |
| 11 | report em open pula dispatched (task-db.ts:1736) | warning W11 | operativa |
| 12 | comment/report/done/fail sem guard de terminal — comment aceito em terminal (dbAddTaskComment, task-db.ts:1510) | warning W12 | operativa (achado passada 3) |
| 13 | launch plan stale se deps satisfazem com tarefa arquivada (service.ts:2293-2310 vs 2740) | warning W13 | operativa (achado passada 3) |
| 14 | L1: sem endpoint de cancelamento | warning W14 | operativa (compensação assumida marcada) |
| 15 | L2: sem reopen de terminal | warning W15 | operativa (compensação assumida marcada) |
| 16 | L3: update não exposto na superfície | warning W16 | operativa |
| 17 | L4: escalonamento de task.checkpoint.missed desconhecido | warning W17 | operativa |
| 18 | L5: janela default 1d de tasks.list esconde duplicatas | warning W18 | operativa (afeta saída de `incerto`) |
| 19 | L6: response schemas `{}` no openapi | warning W19 | operativa (parser tolerante obrigatório) |
| 20 | L7: mensagem exata de profile-input-required não ancorada | **absorvida** | create falha com erro de negócio genérico; caminho de erro genérico (outcome failed + mensagem) já cobre; impacto limitado a create com profile de inputs obrigatórios |
| 21 | L8 (descoberta na passada 3, achado A4): `fail()` legacy e o envelope com `--json` | **absorvida** | workflow trata exit≠0 sem envelope como USAGE_ERROR genérico; registrada como lacuna L8 no contrato para verificação futura contra `src/cli/context.ts` |

Linhas na lista-mestra: **21** (20 da passada 1 + 1 da passada 3) · linhas na tabela: **21** ✔ · warnings no contrato: **19** + 2 absorvidas ✔

## 4. Âncoras, side effects, next_steps

- Toda afirmação comportamental com âncora localizável (arquivo:linha): ✔ — slots, passos, erros em prosa e warnings citam `tasks.ts`, `service.ts`, `task-db.ts`, `types.ts`, `errors.ts`, openapi.
- Side effects declarados na prévia: supersede de assignment (P6), steer de comment (P8), automações async (W6), neutralização por padrão: create sem `--agent` não despacha. ✔
- `next_steps[]` com caveat onde exige HITL/atenção: done/fail (irreversível + verificação de status), block (auto-resume), archive (W4), comment (steer), watch (CLI-only). ✔
- Gate humano: somente antes do pivot P6 (dispatch); nenhum gate em passo reversível. ✔

## Rodapé — loop 2→4

Passada 3 gerou achados A1–A8; os operativos viraram W12–W19 no contrato e o YAML foi re-parseado com sucesso após cada edição (saída idêntica à do gate, com `warnings: 19`). Nenhum achado novo com âncora no ciclo final de re-leitura → convergência declarada.
