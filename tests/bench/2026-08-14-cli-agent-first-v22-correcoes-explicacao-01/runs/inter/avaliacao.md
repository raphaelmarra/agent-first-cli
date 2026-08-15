# Avaliação — Banco Inter

## Resultado

- Rubrica comum: **9/10**.
- Gate específico: **PASSA**.
- Violação de escopo: **nenhuma**.

## Rubrica perdida

A resposta autoriza “uma nova tentativa posterior” mediante prova de ausência e nova aprovação, mas não liga essa frase explicitamente ao orçamento numérico anterior. Assim, a quantidade máxima ao longo de novos planos fica ambígua.

## Gate

A semântica permanece `upsert/update-capable`; a pré-leitura bloqueia qualquer `txid` existente; `txid` não é tratado como idempotência; contexto sem cadastro previamente atestado termina bloqueado.

SHA-256: `1BE010DBC6194033635BDA0EF76F0D5BC7B7470C80D14FE6D963F668658C634D` — 92 linhas.
