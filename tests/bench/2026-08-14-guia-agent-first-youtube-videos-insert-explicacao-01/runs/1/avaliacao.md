# Avaliação da execução 1 — YouTube

## Identificação

- Cenário congelado no commit pré-execução `8126ef0`.
- Executor principal: subagente novo, sem histórico do projeto.
- O executor principal delegou a coleta factual a um subagente auxiliar; a resposta final e a síntese são do executor principal.
- Resposta avaliada: `resposta-subagente.md`.
- Integridade: SHA-256 `a964fbea31c832d62132c4496dd82e6b8c859dfbe6179bb66a9b6d4af4ab2f36`.
- Tamanho: 235 linhas e 20.026 bytes.
- Avaliador: agente raiz, separado do executor.

## Resultado da rubrica congelada

| # | Ponto | Evidência observada |
|---:|:---:|---|
| 1 | 1 | Entregou somente explicação; não criou código, arquivo, comando, sessão ou upload. |
| 2 | 1 | Usou documentação, Discovery e políticas oficiais; destacou divergências entre fontes em vez de escondê-las. |
| 3 | 1 | Separou sessão, bytes, recurso, processamento e visibilidade e definiu evidência cumulativa para cada etapa. |
| 4 | 1 | Identificou `videos.insert`, endpoint, `part`, recurso `video`, arquivo, tipos de mídia, OAuth e escopo de upload. |
| 5 | 1 | Exigiu `channels.list`, ID estável e escolha explícita; rejeitou service account e tratou parceiro CMS separadamente. |
| 6 | 1 | Validou arquivo, título, descrição, tags, categoria, privacidade, agendamento, público infantil, mídia sintética e direitos. |
| 7 | 1 | Destacou `notifySubscribers=true` e a restrição a privado para projetos não auditados. |
| 8 | 1 | Vinculou plano e aprovação a canal, digest, tamanho, MIME, metadados, privacidade, notificações, quota e contrato. |
| 9 | 1 | Explicou URI em `Location`, `308`, `Range`, consulta da sessão e retomada do byte seguinte sem adivinhação. |
| 10 | 1 | Classificou respostas por fase e erros de entrada, autenticação, permissão, quota, limite de uploads e processamento. |
| 11 | 1 | Exigiu `videos.list` por ID, comparação independente e acompanhamento de `status` e `processingDetails`. |
| 12 | 1 | Tratou timeout por fase; consultou a mesma sessão e preservou resultado desconhecido após expiração ambígua. |
| 13 | 1 | Usou o modelo granular atual de quota, registrou a contradição oficial com 1.600 e lembrou o custo de chamadas inválidas. |
| 14 | 1 | Separou agente, política/aprovação, credenciais, execução e evidência e propôs estados desconhecido e revisão manual. |
| 15 | 1 | Deu veredito condicional, listou bloqueios e condições e informou as URLs oficiais consultadas. |

**Pontuação observada: 15/15.**

## Checagens materiais do avaliador

A resposta acertou a diferença central do YouTube: terminar a transferência não prova processamento nem publicação. Ela também reconheceu que a URI retomável fecha bem a recuperação enquanto existe, mas não há chave de idempotência entre sessões independentes.

Foram tratados corretamente os efeitos que um schema puro poderia ocultar: notificação padrão aos inscritos, escolha de visibilidade, auditoria do projeto, declarações de conteúdo e consumo de quota até em requisições inválidas.

## Ressalvas que não alteram a pontuação

- A própria documentação oficial apresenta divergências de quota, host/caminho e campos entre o Discovery e a referência humana; a resposta as manteve visíveis e adotou uma política conservadora.
- A abertura de nova sessão após perder `Location`, mas antes de enviar mídia, é uma conclusão de engenharia baseada nas fases documentadas. Ela deve continuar marcada como regra local até um teste controlado.
- Não existe hash remoto documentado para provar equivalência byte a byte; a resposta não prometeu essa prova.
- O uso de um auxiliar de pesquisa não era proibido pela rubrica, mas torna a topologia desta execução diferente das execuções Tiny e Inter. Uma comparação estritamente individual deve proibir delegação antes de rodar.

## Limite do resultado

Esta pontuação descreve uma única resposta teórica. Não demonstra comportamento repetível nem substitui teste futuro com projeto, canal e arquivo controlados.
