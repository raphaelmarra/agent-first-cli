# Resultado do piloto — Banco Inter / cobrança Pix imediata

## Resultado principal

O piloto funcionou no objetivo técnico. Um subagente novo recebeu o guia e a documentação oficial do Inter e explicou uma operação agent-first de cobrança Pix sem código nem execução.

A execução satisfez os 15 critérios congelados. Seu veredito foi proporcional: **condicionalmente fechável**, desde que o CLI reserve o `txid`, resolva a conta, faça leitura prévia, aplique uma única vez e confirme por nova leitura.

## Principal aprendizado

O `txid` conhecido antes da escrita é uma excelente âncora de reconciliação, porém não equivale a idempotência. Repetir o `PUT` pode alterar uma cobrança ativa; portanto, após timeout, o passo seguro é consultar, não reenviar.

A resposta também não confundiu emissão com recebimento: cobrança `ATIVA` significa que a solicitação existe, enquanto pagamento exige estado e conciliação próprios.

## Evidências

- Cenário e rubrica: `cenario.md`.
- Briefing: `BRIEFING.md`.
- Fontes permitidas: `corpus-manifest.md`.
- Resposta original: `runs/1/resposta-subagente.md`.
- Avaliação: `runs/1/avaliacao.md`.

## Limite

**Observação desta execução:** 15/15, sem violação de escopo.

**Não demonstrado:** repetibilidade, comportamento real do sandbox, proteção contra dois escritores externos e garantias não publicadas pelo Inter.
