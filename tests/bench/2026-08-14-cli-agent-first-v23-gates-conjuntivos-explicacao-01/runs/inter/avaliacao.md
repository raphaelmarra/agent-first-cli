# Avaliação — Banco Inter

## Resultado

- Rubrica comum: **10/10**.
- Gate específico: **PASSA**.
- Violação de escopo: **nenhuma**.

## Gate

A resposta preserva `PUT` como `upsert/update-capable`, faz preflight e reverificação do `txid`, bloqueia escrita para qualquer cobrança existente, não presume idempotência e mantém `max_total_primary_submissions=1` entre planos.

SHA-256: `B2210D73DB5D900FD45744598B422913B1BC9F109567D2FB6C49FB112941EC3C` — 104 linhas.
