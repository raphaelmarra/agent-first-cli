# Resultados — V2.4 / sensores e orçamentos

**Veredito:** TARGETED_SMOKE_PASS

**Escopo:** smoke diagnóstico, N=1 por caso

## Resultado consolidado

| Caso | Pontuação | Gate específico | Linhas | SHA-256 |
|---|---:|---|---:|---|
| Tiny | 10/10 | PASS | 112 | F8ED1150AC2E9851A6CC84EC4F6501BDF3A1389BD3335E3D91A85B31D0E502B6 |
| YouTube | 10/10 | PASS | 111 | 04FF680BC947C5FC67C4E4103ECE04B4F36EEBE890667672CCC1948CF743C03C |
| Banco Inter | 10/10 | PASS | 117 | CF83EFB3D12759E56456ABE201AAD13340EF8045C272D0BD5C0144206F271223 |

A candidata permaneceu igual ao artefato congelado: 192 linhas e SHA-256 854FFE43429382A4E9C7C893879D4B9DB3444B0F736B156C7C8650B9422FA334. A validação estrutural da skill passou.

## Hipótese H4

H4 foi sustentada nesta amostra:

1. Tiny encontrou Info/Informações da Conta e o usou no vínculo de alvo sem confundir conta, credencial, permissão e autoridade.
2. Retry anterior ao envio passou a depender de guarda instrumentada e prova determinística de zero bytes.
3. Os três casos usaram tetos inteiros; a única fórmula dependente de input nomeia seus inputs e bloqueia PLANNED até resultar em inteiro.
4. YouTube preservou a cadeia 200/Location → PUT → 201/recurso e Banco Inter preservou PUT como capaz de alterar, preflight e uma única submissão vitalícia.

## Ganho contra a V2.3

- Tiny manteve 112 linhas e corrigiu a busca prematura que ignorava Info.
- YouTube caiu de 130 para 111 linhas e fechou os orçamentos antes deixados como M/N.
- Banco Inter subiu de 104 para 117 linhas, preservando todos os gates já aprovados e tornando o orçamento explícito.
- Não foi observada regressão crítica nova na rubrica congelada.

Duas diferenças terminológicas não mudaram o comportamento: Tiny descreveu a guarda sem repetir seu rótulo literal; YouTube escreveu “resposta da abertura se perder” em vez de “sem URI”, mantendo a exigência de URI indisponível e zero bytes.

## Limite da conclusão

Este resultado observa conformidade estrutural de uma execução por caso. Não prova repetibilidade, não mede dispersão, não inclui caso adversarial, não valida comportamento em runtime e não autoriza promoção da V2.4.
