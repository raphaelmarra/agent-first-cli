# Núcleo 3 — Construir e testar

> **Status: só direção, ainda não especificado (ADR 0006).** Placeholder que dá endereço fixo ao Núcleo 3.

## O que é

Implementar os workflows desenhados no Núcleo 2 (o CLI agent-first em si, ou o artefato equivalente) e **validar com cenários isolados**.

## Direção

- **Modelo de avaliação: τ-bench** — o agente opera a API seguindo o workflow; a avaliação compara o **estado final** (ex.: pedido criado corretamente, sem duplicar, sem sobrescrever cadastro indevidamente) e verifica se as **confirmações requeridas foram comunicadas** ao humano.
- Cenários isolados por tarefa de negócio (criar pedido, cadastrar cliente...), com casos felizes e adversariais (match ambíguo, produto sem estoque, retry de escrita).
- A disciplina de bancada é a mesma do projeto: critérios commitados antes de executar (`metodologia/ciclo-aperfeicoamento.md`).

## Quando começa

Quando houver ao menos um workflow especificado no Núcleo 2.
