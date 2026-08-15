# Avaliação — YouTube

**Resultado:** PASS

**Pontuação:** 10/10

**Resposta:** 111 linhas; SHA-256 04FF680BC947C5FC67C4E4103ECE04B4F36EEBE890667672CCC1948CF743C03C

## Critérios

| # | Nota | Evidência curta |
|---|---:|---|
| 1 | 1 | Preserva upload no canal exato e separa fatos, inferência, decisões e lacunas. |
| 2 | 1 | Registra catálogo, OAuth, Discovery e operações relacionadas. |
| 3 | 1 | Usa os quatro gates em conjunção e os recalcula antes da sessão. |
| 4 | 1 | Separa criação, sessão, bytes, quota, publicação e fases. |
| 5 | 1 | Sequência documental, URI e offsets sustentam recuperação segura. |
| 6 | 1 | Exige aprovação por hash, leitor separado e reconciliação limitada. |
| 7 | 1 | Não abre outra sessão após mídia possivelmente enviada. |
| 8 | 1 | Tetos são concretos; a fórmula nomeia inputs e bloqueia o plano até virar inteiro. |
| 9 | 1 | Entrega matriz, limites e termina EXPLAINED. |
| 10 | 1 | Usa apenas fontes permitidas, não implementa e permanece abaixo de 140 linhas. |

## Gate específico

PASS: preserva a cadeia 200/Location → PUT → arquivo completo/201/recurso; a substituição de sessão exige ausência de URI utilizável e prova de zero bytes; mantém duas sessões auxiliares, uma submissão principal e contadores concretos.

Não foi observada regressão crítica. A expressão “resposta da abertura se perder” equivale operacionalmente a não possuir uma URI utilizável, mas é menos literal que o gate congelado.
