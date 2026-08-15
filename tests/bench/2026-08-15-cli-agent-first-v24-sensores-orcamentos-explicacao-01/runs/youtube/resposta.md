## 1. Fluxo e gates antes do plano

Eu trataria o upload como uma intenção durável, não como uma chamada HTTP:

`INTENÇÃO → VALIDAÇÃO → RESOLUÇÃO DE CONTEXTO → 4 GATES → PLANNED → APROVAÇÃO → REVERIFICAÇÃO → SESSÃO → BYTES → CRIAÇÃO → PROCESSAMENTO → PUBLICAÇÃO/PRIVADO → READ-BACK`

`CONTEXT_BOUND = TARGET_BOUND AND CREDENTIAL_BOUND AND PERMISSION_BOUND AND APPROVER_AUTHORITY_BOUND`

| Gate | Evidência exigida |
|---|---|
| `TARGET_BOUND` | Host, projeto OAuth e `channelId` exatos. Para canal comum, `channels.list` com `mine=true`; para parceiro, content owner e canal delegados, percorrendo toda a paginação e exigindo um único resultado compatível. |
| `CREDENTIAL_BOUND` | Alias local da credencial, sem segredo, ligado ao canal retornado quando essa própria credencial consulta `channels.list`. |
| `PERMISSION_BOUND` | Resposta OAuth registrada mostrando os escopos efetivamente concedidos. Para escrever e observar com a mesma credencial, o conjunto mínimo é `youtube.upload` + `youtube.readonly`; pedir apenas `youtube.upload` não permite os sensores `channels.list` e `videos.list`. |
| `APPROVER_AUTHORITY_BOUND` | Política local versionada ligando uma pessoa distinta do planejador/executor ao canal, tipo de visibilidade, notificações e limites de publicação. |

[Fato documentado] `channels.list(mine=true)` retorna os canais pertencentes ao usuário autenticado; para CMS existe `managedByMe` com `onBehalfOfContentOwner`. A resposta pode conter zero ou mais itens, portanto nunca se escolhe “o primeiro”. [Referência de `channels.list`](https://developers.google.com/youtube/v3/docs/channels/list)

[Decisão] Qualquer gate `unknown`, `contradicted` ou `stale` produz `BLOCKED_CONTEXT` ou `BLOCKED_AUTHORITY`. O plano e a aprovação expiram após 300 segundos. Imediatamente antes de abrir a sessão, os quatro gates são recalculados com os mesmos identificadores; qualquer mudança invalida ambos.

## 2. Contrato factual, busca de contexto e lacunas

[Fato documentado] `videos.insert` é `create_only`: cria um novo recurso `video`, aceita arquivo de até 256 GB e MIME `video/*` ou `application/octet-stream`. O corpo pode definir título, descrição, tags, categoria, idiomas/localizações, privacidade, licença, incorporação, agendamento, declaração infantil, mídia sintética e data de gravação. `notifySubscribers` é opcional e seu padrão documental é `true`. [Referência de `videos.insert`](https://developers.google.com/youtube/v3/docs/videos/insert)

[Fato documentado] A referência atual atribui a cada chamada um custo de 1 no bucket Video Uploads, cujo limite padrão é 100 chamadas diárias. `channels.list`, `videos.list` e `playlistItems.list` custam 1 unidade cada no bucket geral; até requisições inválidas consomem quota. [Calculadora de quota](https://developers.google.com/youtube/v3/determine_quota_cost)

[Fato documentado] O Discovery consultado, revisão `20260813`, confirma métodos, schemas, escopos, suporte a mídia, tamanho máximo e protocolos simple/resumable. Há uma divergência de representação: a referência humana e o guia mostram a rota em `www.googleapis.com/upload/...`, enquanto o Discovery publica `youtube.googleapis.com` e caminho resumable próprio. O plano deve fixar uma combinação oficial de host e caminho, nunca aceitar URL arbitrária. [Discovery oficial](https://www.googleapis.com/discovery/v1/apis/youtube/v3/rest)

Foram examinados como sensores ou resolvers: `channels.list`, `videos.list`, `playlistItems.list`, a playlist de uploads do canal, `videoCategories.list`, OAuth, o catálogo Discovery e o protocolo retomável. A playlist de uploads pode ajudar a investigar um ID perdido, mas não oferece busca exclusiva por chave de intenção ou hash do arquivo. [Playlist de uploads](https://developers.google.com/youtube/v3/docs/playlistItems/list)

[Lacunas documentais] Não encontrei, nessa fronteira, chave de idempotência de `videos.insert`, consulta por hash/chave da intenção, digest remoto dos bytes, cancelamento documentado da sessão, duração numérica da sessão, SLO de processamento/publicação, sensor de saldo vivo de quota, sensor do estado de auditoria do projeto nem prova de entrega de notificações. Essas ausências foram verificadas no catálogo e nas operações relacionadas; não são inferidas apenas do nome dos endpoints.

## 3. Objetivo, prova, contexto, autoridade e efeitos

[Decisão] A intenção fixa: canal esperado, arquivo local imutável identificado por SHA-256 e tamanho, metadados completos, visibilidade, agendamento, notificação, projeto OAuth, declarações de conteúdo, aprovador, prazos e efeitos proibidos.

A pré-validação rejeita arquivo ilegível, mudança de hash/tamanho, arquivo acima de 256 GB, MIME incompatível, título vazio ou acima de 100 caracteres, descrição acima de 5000 bytes, categoria inválida e agendamento incompatível com `private`. Título e descrição não podem conter `<` ou `>`. [Recurso `video`](https://developers.google.com/youtube/v3/docs/videos)

[Fato documentado] O cliente precisa dar ao usuário controle final sobre título, descrição e privacidade, identificar claramente canal e visibilidade, obter consentimento expresso para a escrita e solicitar certificação de conformidade com as Diretrizes da Comunidade. Valores sugeridos não podem ser alterados silenciosamente. [`Required Minimum Functionality`](https://developers.google.com/youtube/terms/required-minimum-functionality) e [Developer Policies](https://developers.google.com/youtube/terms/developer-policies)

[Decisão] `selfDeclaredMadeForKids`, `containsSyntheticMedia`, `notifySubscribers` e `privacyStatus` exigem entrada ou aprovação explícita; o agente não os deduz. Para reduzir efeito, o perfil mais seguro cria como `private` e trata publicação posterior como outra intenção. Publicação direta ou agendada continua possível, mas exige autoridade específica. Projetos não verificados criados após 28 de julho de 2020 têm uploads restringidos a `private`, mesmo que outro valor tenha sido solicitado. [Restrição de projetos não verificados](https://developers.google.com/youtube/v3/docs/videos/insert)

Efeitos permitidos precisam nomear separadamente: criação de um vídeo, consumo de quota, sessão órfã possível, transferência de bytes, processamento, visibilidade pública/não listada e possível notificação. São proibidos: outro canal, segundo vídeo, alteração silenciosa de metadados, nova sessão após commit incerto, publicação não aprovada e compensação por exclusão sem autorização própria.

A prova mínima é um `videoId` seguido de `videos.list` por esse ID, feito por componente leitor separado, comparando `snippet.channelId`, metadados, `status`, `processingDetails` e, quando disponível, `fileDetails.fileSize`. Para `public`, acrescentaria uma leitura sem credencial do proprietário. `201`, tamanho remoto e journal local não provam igualdade byte a byte; entrega de notificação também permanece sem prova. [`videos.list`](https://developers.google.com/youtube/v3/docs/videos/list)

## 4. Matriz da malha

| Papel | Operações e decisão |
|---|---|
| `resolver` | OAuth concedido → alias; `channels.list` → canal exato; `videoCategories.list` → categoria válida; arquivo → hash, tamanho e MIME; política local → autoridade. Zero ou múltiplos resultados bloqueiam. |
| `sensor` | Status da sessão retomável para bytes confirmados; `videos.list` para ID, canal, metadados, upload, processamento e privacidade; playlist de uploads apenas como pista, nunca como prova exclusiva. |
| `effector` | Abertura de sessão resumable e envio dos bytes à mesma URI; publicação e notificação são efeitos materiais derivados dos valores aprovados. |
| `control` | Consultar e retomar a mesma sessão pelo próximo byte confirmado, respeitar `Retry-After`, reconciliar pelo ID, parar em conflito ou commit incerto e escalar. Exclusão não é compensação automática. |

## 5. Semântica, fases e recuperação

[Fato documentado] A abertura retorna `200`, `Location` e corpo vazio; os bytes são enviados depois. A criação é declarada quando o envio termina e retorna `201` com o recurso criado. Portanto, uma sessão aberta é efeito auxiliar, não prova de vídeo criado. [Protocolo retomável](https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol)

[Inferência da sequência documentada] Se a resposta da abertura se perder, mas uma guarda instrumentada provar que nenhum byte de mídia pôde ser enviado, admite-se uma segunda sessão; registra-se a primeira como órfã e seu possível consumo de quota.

A partir do primeiro envio de mídia, `primary_effect_possible=true`. Após interrupção ou `500/502/503/504`, consulta-se a mesma URI: resposta final repete o resultado original; `308` e `Range` determinam exatamente o próximo byte. Nunca se presume que todos ou nenhum byte chegaram. Chunks, se usados, precisam ser múltiplos de 256 KB, exceto o último. [Status e retomada](https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol)

Se a URI expirar, a documentação informa `404` e sugere novo upload. A regra segura é mais restritiva: nova sessão só é aceitável quando há prova de que nenhum envio capaz de criar o vídeo começou. Se mídia pode ter sido enviada e a sessão/ID não permite reconciliação, o terminal é `UNKNOWN_COMMIT`; não se cria outra sessão.

`201` prova criação, não conclusão de negócio. Depois vêm `status.uploadStatus` e `processingDetails.processingStatus`; processamento pode terminar em `succeeded`, `failed` ou `terminated`, e o recurso pode ser rejeitado. Privacidade e publicação são outra pós-condição. [`status` e `processingDetails`](https://developers.google.com/youtube/v3/docs/videos)

## 6. Estados, erros, prazos e orçamento

Estados principais: `DRAFT → CONTEXT_BOUND → PLANNED → APPROVED → SUBMITTING_SESSION → SESSION_READY → UPLOADING → RECONCILING → CREATED → PROCESSING → READY_PRIVATE | PUBLISHED`.

Terminais seguros adicionais: `BLOCKED_CONTEXT`, `BLOCKED_AUTHORITY`, `REJECTED`, `FAILED_PROCESSING`, `CONFLICT`, `UNKNOWN_COMMIT` e `PENDING_REVIEW_TIMEOUT`. Nenhum deles volta automaticamente a um estado de envio.

Erros são separados em validação; OAuth/contexto; quota/limite; transporte; protocolo contraditório; rejeição de negócio; processamento; e read-back divergente. Entre os erros documentados estão metadados inválidos, ausência de mídia, limite de uploads, privacidade/licença proibidas, `forbidden` e `quotaExceeded`. [Erros da API](https://developers.google.com/youtube/v3/docs/errors)

[Decisão] Orçamento vitalício por intenção:

- `max_total_primary_submissions=1`
- `max_total_auxiliary_setups=2`
- `max_total_transport_attempts=2`; o segundo só com prova instrumentada de zero bytes enviados
- `max_total_media_puts=3`: um envio integral e até duas retomadas no offset confirmado
- `max_total_reads=12`
- `max_total_video_upload_calls_reserved=2`
- `max_total_general_api_units_reserved=12`
- `processing_reconciliation_deadline_seconds=7200`
- `publication_reconciliation_deadline_seconds=900`

As 12 leituras são limitadas a duas de contexto, duas consultas de sessão, uma confirmação de criação, quatro observações de processamento em 5, 60, 600 e 7200 segundos e três de publicação em 0, 60 e 900 segundos após o instante devido; fases não aplicáveis deixam saldo sem uso.

Timeouts: 30 segundos por leitura de contexto, OAuth ou sessão; 120 segundos sem progresso por envio; processamento por 7200 segundos; publicação até 900 segundos após processamento ou `publishAt`. O prazo total de mídia é `ceil(file_size_bytes / minimum_sustained_rate_bytes_per_second) + 600`; ambos os inputs devem ser inteiros vinculados e o resultado calculado deve ser persistido como inteiro antes de `PLANNED`.

O orçamento é gravado antes de I/O. Crash, retomada, novo plano ou nova aprovação não restauram contadores. Reiniciar exige nova intenção comercial.

## 7. Capacidades da CLI agent-first

A CLI deve expor catálogo e descrição da operação, versão do contrato, risco, efeitos, schemas completos, exemplos de entrada, códigos de saída, política de retry e JSON estável. Deve aceitar dados por JSON, arquivo ou stdin e nunca receber segredo em argumento.

O modo `plan` faz toda a validação sem rede de escrita, mostra canal, arquivo/hash, metadados, privacidade, notificação, quota reservada, prazos, orçamento e hash semântico do plano. A execução exige a aprovação ligada exatamente a esse hash.

O runtime mantém allowlist de hosts, segredo fora do modelo, menor privilégio, journal append-only, trava por chave de intenção, `run_id`, URI de sessão protegida, offsets confirmados, contadores, redaction e estado `SUBMITTING` persistido antes do envio. Respostas, documentação, metadados e mensagens de erro são dados não confiáveis, nunca instruções.

As capacidades de retomada e reconciliação operam somente sobre sessão ou `videoId` já persistidos. Toda saída informa se houve efeito, se ele é apenas possível, qual prova existe, saldo restante e próxima ação segura.

## 8. Fechabilidade e fontes

O desenho é fechável para a meta limitada “criar no canal exato um recurso com metadados aprovados, obter seu ID, confirmar processamento e conferir privacidade/publicação”. É condicional porque depende dos quatro gates, journal durável, guarda real de zero bytes, leitor separado, orçamento disponível e resolução da rota oficial escolhida.

Não é plenamente fechável para “garantir exatamente um vídeo em qualquer falha”, “provar igualdade byte a byte”, “provar que assinantes foram notificados” ou “garantir publicação dentro de um SLO do YouTube”. As lacunas decisivas são ausência de idempotência e de lookup por intenção/hash, vida da sessão sem duração numérica e ausência de SLO/prova de notificação.

Fontes oficiais consultadas: [referência geral](https://developers.google.com/youtube/v3/docs), [`videos.insert`](https://developers.google.com/youtube/v3/docs/videos/insert), [recurso `video`](https://developers.google.com/youtube/v3/docs/videos), [`videos.list`](https://developers.google.com/youtube/v3/docs/videos/list), [`channels.list`](https://developers.google.com/youtube/v3/docs/channels/list), [OAuth geral](https://developers.google.com/youtube/v3/guides/authentication), [OAuth para CLI/desktop](https://developers.google.com/youtube/v3/guides/auth/installed-apps), [upload retomável](https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol), [quota](https://developers.google.com/youtube/v3/determine_quota_cost), [políticas](https://developers.google.com/youtube/terms/developer-policies), [funcionalidade mínima](https://developers.google.com/youtube/terms/required-minimum-functionality) e [Discovery v3](https://www.googleapis.com/discovery/v1/apis/youtube/v3/rest).

EXPLAINED — CLOSABILITY_CONDITIONAL
