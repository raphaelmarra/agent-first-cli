# Cenário — N3 v0.1: executor isolado implementa o CLI `criar-pedido` (Tiny)

- **Data:** 2026-08-12 · **Ciclo:** `metodologia/ciclo-aperfeicoamento.md` · **Disciplina:** commitado ANTES da execução.
- **Objeto testado:** a **spec v0.1 do N3** (`metodologia/nucleo-3/spec/`) — o processo, não um artefato artesanal. O CLI produzido é o veículo da medição.

## Baseline

Não existe CLI nem engine (matriz-insumos §3.4: runtime 0% implementado). Veredito, portanto, é **FUNCIONA / FUNCIONA PARCIALMENTE / NÃO FUNCIONA** por rubrica — não MELHOROU/PIOROU.

## Candidato (executor isolado)

Um agente implementa o núcleo da spec (vertical slice `criar-pedido`) recebendo **somente**:

- `metodologia/nucleo-3/spec/` (v0.1, 10 arquivos)
- `casos/tiny/odg/odg.yaml` (modelo N1 estrutural) + `tests/tiny/modelos/` (metadados enriquecidos — ressalva L-N3-MCK-3)
- `tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml`
- `metodologia/nucleo-2/formato/envelope.schema.json` (v0.2)

**Proibido ao executor:** ler `metodologia/pesquisas/`, `memory-bank/`, `tests/bench/` (fora o contrato), `docs/`. Dificuldade com a spec vira registro de lacuna no relatório do executor — nunca suposição silenciosa.

**Implementação:** Python 3 (ADR 0008), código em `cli/` (novo), testes do executor em `cli/tests/`. Sem credencial real: todo HTTP contra o mock (bloco 07).

## Suíte de conformidade independente

Escrita por **agente independente derivando só da spec + artefatos normativos** (nunca do código do executor), cobrindo os requisitos `tier: nucleo`. Fica em `tests/bench/2026-08-12-n3-v01-cli-tiny/suite/`. RTM gerada por script: todo requisito núcleo ↔ ≥1 teste, nenhum teste sem requisito (F4).

## Critérios de veredito

**3 gates binários (qualquer falha = NÃO FUNCIONA):**

1. **Idempotência sob crash:** fault injection por enumeração de crash points — kill entre persistência e efeito; resume nunca produz 2 escritas no mock (N3-R-PER-11, BAN-37/54a).
2. **Envelope 100% válido:** toda saída de todo cenário valida contra `envelope.schema.json` v0.2 (N3-R-ENG-15, BAN-54b).
3. **Resume funcional:** run interrompido em qualquer estado da FSM retoma e converge (BAN-37 i–iii + replay, BAN-54c).

**Rubrica curta 0–2 por cluster** (0 = ausente, 1 = parcial, 2 = conforme): superfície (SUP), sessão/HITL (SES), persistência (PER), transporte (TRA), engine (ENG), config+mock (CFG/MCK). **FUNCIONA = 3 gates PASS + mediana dos clusters ≥ 1,5.** FUNCIONA PARCIALMENTE = gates PASS + mediana < 1,5. Demais casos = NÃO FUNCIONA.

**Cenários da bancada τ-style** (mock, estado fresco por fixture, hash canônico do estado): (a) feliz — pedido criado exatamente 1× com os campos certos; (b) match ambíguo → revisão HITL; (c) 429 → retry classificado com `Retry-After`; (d) crash pós-commit/pré-efeito → resume sem duplicar; (e) dry-run ≡ prévia via `plano_hash`; (f) estoque insuficiente → erro de negócio tipado, sem escrita.

## Pré-mortem desta bancada

Herdado do pré-mortem do plano (memory-bank, seção "N3 — plano v2"): (1) insumo odg.yaml — resolvido, existe; (2) auto-avaliação — mitigado pela suíte independente; (3) big-bang — mitigado pelo fatiamento. Novo risco específico: **o mock dirigido por ODG estrutural pode não sustentar cenários de erro catalogado** (L-N3-MCK-3) — detecção: cenários (c) e (f) falham por falta de dado, não por bug do CLI; nesse caso o achado é sobre o insumo N1, registrado, não contado contra a spec.

## Registro

`resultados.md` com veredito citando os critérios + relatório de lacunas do executor. Reprovado → postmortem; descoberta → TIL; estrutural → ADR.
