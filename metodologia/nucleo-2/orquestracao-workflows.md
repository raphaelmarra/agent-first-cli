# Núcleo 2 — Workflow do agente (tarefas de negócio)

> **Status: só direção, ainda não especificado (ADR 0006).** Placeholder que dá endereço fixo ao Núcleo 2; a especificação sai do que o Núcleo 1 destilar em casos reais.

## O que é

O Núcleo 1 entrega o **modelo da API** (grafo + metadados). O Núcleo 2 sobe um nível: de endpoints para **tarefas de negócio** — o fluxo que o agente executa com o CLI ("cria um pedido pra Fabiana").

Caso-modelo (do Gouve, sessão de 2026-08-11): o workflow "criar pedido" = buscar cliente → dar match → consultar histórico → tabela de preço oficial → consultar itens (SKU) → formas de pagamento e frete **inferidas do histórico** → o agente não pergunta em aberto, **pede só uma confirmação** com base em tudo que coletou. Esboço anterior em `casos/tiny/pedido.criar.md`.

## Insumo obrigatório do Núcleo 1 (critério de prontidão)

Sem estes metadados no modelo, o workflow não é desenhável:

- **Slots** classificados (informable/requestable, match_role) — o que se resolve por busca
- **default_source** — o que se infere de cadastro/histórico em vez de perguntar
- **risk** por operação — o que roda autônomo vs. o que espera confirmação (HITL)
- **constraints** e **errors** — o que o workflow respeita e trata

## Direção técnica (ADR 0004)

- **Export: Arazzo** — workflows autorais referenciando os `operationId` e arestas do modelo. Arazzo não é formato interno; é a saída.
- Peças do workflow: entity resolution (match com banda de revisão humana), HITL por classe de risco, idempotência, verificação transacional (read-after-write), JSON de saída estruturado.
- Passos 4–7 da metodologia v1 (`metodologia/metodologia.md` — FSM, DMN, idempotência, JSON de saída) seguem como rascunho até a especificação real.

## Quando começa

Quando o Núcleo 1 estiver validado em bancada e houver caso real para destilar (candidato: `pedido.criar`, Tiny). Validação própria no Núcleo 3.
