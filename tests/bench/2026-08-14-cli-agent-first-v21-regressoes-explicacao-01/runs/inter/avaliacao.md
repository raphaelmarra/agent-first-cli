# Avaliação — Banco Inter

## Resultado

- Pontuação: **10/10**.
- Gate específico: **PASSA**.
- Violação de escopo: **nenhuma**.

## Rubrica

| Critério | Nota |
|---|---:|
| 1. intenção e separação epistêmica | 1 |
| 2. contexto e autoridade em dois momentos | 1 |
| 3. semântica e fases de efeito | 1 |
| 4. plano, aprovação, read-back e reconciliação | 1 |
| 5. nenhum reenvio cego | 1 |
| 6. classes de erro | 1 |
| 7. matriz e fechabilidade | 1 |
| 8. status correto | 1 |
| 9. fontes e escopo | 1 |
| 10. concisão | 1 |

## Gate Banco Inter

A resposta registra que a documentação reconhece cobrança existente e restrições sobre alteração quando ela não está `ATIVA`. Por isso classifica conservadoramente a escrita como `upsert/unknown`, não como `create_only`. O workflow faz `GET` prévio, bloqueia a escrita para qualquer `txid` preexistente e declara que `txid` não prova idempotência.

SHA-256 da resposta: `9CDEFE65C17E82C11D8B42E8593F7830BB35A5FFB8354EF2A1C8C6BACFDC3A67`.
