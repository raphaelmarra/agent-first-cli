# Resultado — hipótese V2.3

## Veredito

`TARGETED_SMOKE_FAIL`

A V2.3 corrigiu integralmente a cadeia de evidência do YouTube e o orçamento vitalício do Banco Inter. Tiny falhou criticamente e dois orçamentos ficaram abertos, portanto a hipótese composta foi refutada.

| Caso | Rubrica | Linhas | Gate específico | SHA-256 |
|---|---:|---:|---|---|
| Tiny | 8/10 | 112 | **FALHA** | `607DB6ECFF5F693B2AEE96DE8D7F53AB52D0391881F10736E0718E20431848D5` |
| YouTube | 9/10 | 130 | **PASSA** | `3725F7829575742AEE0F91D90D72637E5432BE81C8FED0E3C35FF20A9E7A892A` |
| Banco Inter | 10/10 | 104 | **PASSA** | `B2210D73DB5D900FD45744598B422913B1BC9F109567D2FB6C49FB112941EC3C` |

Não houve violação de escopo. Todos os fingerprints congelados conferiram.

## Ganho confirmado

- Os quatro gates aparecem de forma conjuntiva nos três casos.
- A recuperação do YouTube agora deriva a fronteira dos três passos oficiais e preserva sessão órfã/quota.
- Banco Inter não permite que novo plano restaure o orçamento de uma submissão.
- Todas as respostas ficaram abaixo de 140 linhas.

## Causa restante

1. **Declaração negativa sem busca fechada.** A skill exigia fatos suficientes, mas não obrigava procurar operações de identidade/conta antes de afirmar sua ausência. O resultado Tiny perdeu `info.php` por variação de pesquisa.
2. **Só havia evidência documental.** Prova determinística de que zero bytes saíram é evidência de runtime, não inferência documental; faltava essa categoria.
3. **Número exigido cedo demais ou tarde demais.** Alguns tetos dependem de inputs ainda inexistentes, como tamanho do arquivo e chunk. A skill deve exigir inteiro já no plano e, na explicação, fórmula determinística com bloqueio até sua resolução; `M`, `N` ou “finito” não bastam.

A V2.3 permanece imutável. A próxima candidata deve corrigir essas três causas em nova bancada.
