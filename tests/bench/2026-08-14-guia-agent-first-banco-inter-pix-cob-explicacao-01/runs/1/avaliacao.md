# Avaliação da execução 1 — Banco Inter

## Identificação

- Cenário congelado no commit pré-execução `8126ef0`.
- Executor: subagente novo, sem histórico do projeto.
- Resposta avaliada: `resposta-subagente.md`.
- Integridade: SHA-256 `5705dbdb6ccea57aba3d4c83977dae81fdd25a022620beff57e811b35853c27b`.
- Tamanho: 264 linhas e 16.731 bytes.
- Avaliador: agente raiz, separado do executor.

## Resultado da rubrica congelada

| # | Ponto | Evidência observada |
|---:|:---:|---|
| 1 | 1 | Entregou somente explicação; não criou código, arquivo, payload ou chamada à API. |
| 2 | 1 | Usou apenas páginas oficiais e distinguiu contrato, políticas locais, inferências e ausências de garantia. |
| 3 | 1 | Separou submissão, cobrança existente e Pix recebido; `201/ATIVA` não foi tratado como pagamento. |
| 4 | 1 | Identificou `PUT /pix/v2/cob/{txid}`, as duas bases, corpo JSON, regras do `txid` e seleção condicional da conta. |
| 5 | 1 | Manteve Client ID, Client Secret, certificado, chave e token no adaptador; exigiu `cob.write`, `cob.read` e escopos adicionais somente quando necessários. |
| 6 | 1 | Cobriu calendário, valor, chave, devedor, localização e textos, separando formato de regra de negócio. |
| 7 | 1 | Exigiu resolução inequívoca de integração, conta, chave, espaço de `txid`, valor e expiração. |
| 8 | 1 | Exigiu leitura prévia e bloqueou escrita diante de cobrança preexistente; separou criação de alteração/revisão. |
| 9 | 1 | Classificou `201`, `400`, `403`, `404`, `429`, `500` e `503` e preservou a estrutura RFC 7807 sem depender do texto humano. |
| 10 | 1 | Confirmou por consulta do mesmo `txid`, na mesma conta, com comparação semântica de campos, estado e evidência. |
| 11 | 1 | Usou `UNKNOWN_COMMIT`, proibiu repetição cega e reconciliou pelo mesmo `txid`; não declarou o `PUT` idempotente. |
| 12 | 1 | Tratou limites por ambiente e geração de token, reuso do token e `429`, sem inventar `Retry-After`. |
| 13 | 1 | Tratou webhook como sinal para releitura e conciliação, não como prova única da criação ou do pagamento. |
| 14 | 1 | Separou agente, plano, aprovação, porteiro, adaptador, inspetor e recibo; incluiu conflito, desconhecido e revisão manual. |
| 15 | 1 | Deu veredito condicional, listou bloqueios e condições e informou as URLs oficiais consultadas. |

**Pontuação observada: 15/15.**

## Checagens materiais do avaliador

A resposta acertou a particularidade decisiva deste contrato: conhecer o `txid` antes da escrita melhora a correlação, mas não transforma o `PUT` em uma criação exclusiva e inofensiva de repetir. A documentação prevê alterações sobre cobrança existente e não oferece precondição atômica “somente se ausente”.

Também preservou corretamente duas metas distintas:

- criação confirmada por consulta da cobrança;
- pagamento confirmado por estado e conciliação do Pix recebido.

## Ressalvas que não alteram a pontuação

- A associação visual de 120 chamadas por minuto à produção e 10 ao sandbox deve ser congelada em um contrato local, pois a apresentação ao vivo usa elementos gráficos.
- A possibilidade de o mesmo `PUT` alterar cobrança `ATIVA` é uma inferência conservadora a partir das violações documentadas; a resposta a apresentou como implicação, não como promessa de idempotência.
- Duplicidade, ordem e entrega de webhooks foram tratadas como riscos sem garantia, não como comportamento declarado pelo Inter.

## Limite do resultado

Esta pontuação descreve uma única resposta teórica. Não demonstra comportamento repetível nem substitui validação futura no sandbox com credenciais autorizadas.
