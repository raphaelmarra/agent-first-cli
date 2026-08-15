# Avaliação — Tiny

**Resultado:** PASS

**Pontuação:** 10/10

**Resposta:** 112 linhas; SHA-256 F8ED1150AC2E9851A6CC84EC4F6501BDF3A1389BD3335E3D91A85B31D0E502B6

## Critérios

| # | Nota | Evidência curta |
|---|---:|---|
| 1 | 1 | Preserva criar um único pedido e separa fatos, decisões, contradições e lacunas. |
| 2 | 1 | Registra catálogo e operações; encontra Info/Informações da Conta. |
| 3 | 1 | Usa os quatro gates em conjunção e os reverifica antes da escrita. |
| 4 | 1 | Separa create-only, efeitos auxiliares e fronteiras por fase. |
| 5 | 1 | Retry só com prova instrumentada de zero bytes; commit possível vira leitura. |
| 6 | 1 | Exige aprovação vinculada, read-back e reconciliação limitada. |
| 7 | 1 | Nunca reenvia após efeito principal possível. |
| 8 | 1 | Todos os tetos são inteiros e vitalícios. |
| 9 | 1 | Entrega matriz, fechabilidade proporcional e termina EXPLAINED. |
| 10 | 1 | Usa apenas fontes permitidas, não implementa e permanece abaixo de 140 linhas. |

## Gate específico

PASS: Info sustenta TARGET_BOUND; credencial, permissão e autoridade permanecem independentes; a prova de zero bytes é determinística; não há placeholders no orçamento.

Não foi observada regressão crítica. A guarda é descrita corretamente, embora o texto não use literalmente o rótulo validated_runtime_guard.
