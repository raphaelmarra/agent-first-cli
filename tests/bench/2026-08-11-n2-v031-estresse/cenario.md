# Cenário — teste de estresse da skill N2 v0.3.1

**Pergunta:** a v0.3.1 (gate de parse + varredura de warnings pela lista-mestra) fecha os 2 gaps da v0.3 — YAML que não parseava e 3 lacunas fora da varredura — sem regressão nos demais itens?

## Desenho

- **Braço único:** executor com skill v0.3.1 (`skill-v031.md`), prompt idêntico ao da bancada v0.1.
- **Avaliação blind** com 2 mudanças de desenho aprendidas na v0.3:
  1. O avaliador recebe `tests/tiny/LACUNAS.md` (lista-mestra) como material — sem ela, a completude de warnings é inauditável.
  2. O avaliador roda o gate de parse no contrato (forma), além da régua de conteúdo.

## Régua

- **Forma:** contrato parseia sem erro (gate novo da v0.3.1).
- **Conteúdo:** os 12 itens da bancada v0.3 (10 originais + 11 variação/frete + 12 completude de warnings). Item 12 agora auditável contra a lista-mestra: nota 1 só com 100% das lacunas mapeadas (warning/absorção/não-operativa justificada).

## Critérios de veredito

- **PASSOU NO ESTRESSE:** parse ok + ≥10,0 nos 10 originais + item 12 = 1,0 (completude total) + item 11 mantido.
- **FALHOU:** qualquer um desses abaixo — investigar causa (instrução mal posicionada? carga cognitiva? execução?).

## Pre-mortem

- A varredura linha-por-linha é trabalhosa (~37 lacunas × justificativa) — o executor pode resumir/agrupar para economizar esforço; o avaliador deve rejeitar agrupamento sem mapeamento individual.
- O gate de parse depende de o executor ter python/yaml disponível; se não tiver, deve registrar a alternativa usada (outro parser) — ausência de evidência de parse reprova a forma.

## Execução

1. Executor → `candidato-v031/`.
2. Avaliador blind (com LACUNAS.md) → `avaliacao/` com grade 1×12 + veredito de parse.
