## 1. Fluxo essencial e gates conjuntivos

Eu trataria o upload como uma intenção durável, não como uma chamada HTTP isolada:

`DRAFT → fatos fechados → quatro gates bound → PLANNED → aprovação do hash → reverificação → sessão → bytes → recurso criado → processamento → publicação/read-back`

Só existiria `PLANNED` quando:

`CONTEXT_BOUND = TARGET_BOUND AND CREDENTIAL_BOUND AND PERMISSION_BOUND AND APPROVER_AUTHORITY_BOUND`

| Gate | Evidência exigida |
|---|---|
| `TARGET_BOUND` | Ambiente, projeto Google, endpoint permitido e channel ID exato. Para canal comum, resolver com `channels.list(mine=true)` e aceitar exatamente um resultado correspondente; para parceiro, vincular também content owner e `onBehalfOfContentOwnerChannel`. Nunca escolher por nome ou “primeiro resultado”. [`channels.list`](https://developers.google.com/youtube/v3/docs/channels/list) |
| `CREDENTIAL_BOUND` | Alias da credencial OAuth, client/project atestado e identidade técnica ligados ao channel ID observado. O segredo não entra no plano. |
| `PERMISSION_BOUND` | Scopes efetivamente concedidos suficientes tanto para `videos.insert` quanto para o read-back. Como o Discovery não inclui `youtube.upload` entre os scopes de `videos.list`/`channels.list`, a opção de menor privilégio é a união documentada de `youtube.upload` e `youtube.readonly`, não presumir que o primeiro cobre leitura. Para vídeo com mais de 15 minutos, exigir também `channel.status.longUploadsStatus=allowed`. [Discovery v3](https://www.googleapis.com/discovery/v1/apis/youtube/v3/rest), [recurso channel](https://developers.google.com/youtube/v3/docs/channels) |
| `APPROVER_AUTHORITY_BOUND` | Pessoa ou política versionada, distinta do agente planejador/executor, autorizada a publicar aquele arquivo naquele canal, com aquela visibilidade e efeitos. As políticas exigem consentimento expresso, identificação do canal e da visibilidade. [Developer Policies](https://developers.google.com/youtube/terms/developer-policies) |

Cada evidência teria fonte, instante, validade e estado `bound | unknown | contradicted | stale`. Qualquer gate diferente de `bound` bloquearia contexto ou autoridade.

O plano conteria channel ID, projeto, alias da credencial, digest e tamanho do arquivo, metadados normalizados, visibilidade, notificações, políticas, limites e hash semântico. A aprovação se ligaria a esse hash. Imediatamente antes da primeira escrita, os quatro gates seriam relidos com os mesmos identificadores; qualquer mudança invalidaria plano e aprovação, sem troca automática de canal ou credencial.

## 2. Contrato factual e lacunas

**Fatos documentados:**

- `videos.insert` faz upload e pode definir metadados; `part` determina simultaneamente quais partes são gravadas e retornadas. Aceita até 256 GB e MIME `video/*` ou `application/octet-stream`; em sucesso retorna um recurso `video`. [`videos.insert`](https://developers.google.com/youtube/v3/docs/videos/insert)
- Ao escrever `snippet`, título e categoria precisam estar presentes; a operação permite título, descrição, tags, categoria, idioma/localizações e campos selecionados de status. O título vazio e metadados inválidos são rejeitados. [`videos.insert` e erros](https://developers.google.com/youtube/v3/docs/errors)
- `notifySubscribers` é `true` por padrão. **Decisão:** o CLI sempre o fixa explicitamente e usa `false` como padrão conservador visível no plano.
- O upload retomável começa com uma abertura que devolve `200` e `Location`; os bytes são enviados depois ao URI da sessão. A conclusão bem-sucedida devolve `201` e o recurso criado. Uma consulta à mesma sessão devolve a resposta final anterior ou `308` com o último intervalo confirmado. Sessões têm vida finita, mas a duração exata não é documentada. [Protocolo retomável](https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol)
- Não se deve presumir quantos bytes chegaram: após interrupção, o `Range` do `308` decide o próximo byte. Chunks, quando necessários, têm tamanho uniforme múltiplo de 256 KB, exceto o último; a própria documentação desaconselha fragmentar sem necessidade.
- `201` prova criação, não processamento nem publicação. O recurso expõe `status.uploadStatus` e `processingDetails.processingStatus`; detalhes de arquivo e processamento só podem ser lidos pelo proprietário. [`video`](https://developers.google.com/youtube/v3/docs/videos), [`videos.list`](https://developers.google.com/youtube/v3/docs/videos/list)
- Atualmente, `videos.insert` possui bucket granular próprio: custo de uma unidade e limite padrão de 100 chamadas diárias. Leituras normalmente custam uma unidade em outro bucket; até requisições inválidas consomem quota. [Visão geral de quotas](https://developers.google.com/youtube/v3/getting-started)
- Projetos de API não verificados criados após 28 de julho de 2020 têm uploads restringidos a privado. Um objetivo público não pode ser silenciosamente convertido em privado: exige evidência de auditoria ou fica bloqueado. [`videos.insert`](https://developers.google.com/youtube/v3/docs/videos/insert)
- OAuth de usuário é obrigatório; service accounts comuns não são suportadas. [OAuth do YouTube](https://developers.google.com/youtube/v3/guides/authentication)

**Lacunas materiais:**

- Nenhuma idempotency key ou equivalência exata está documentada para `videos.insert`.
- Não há operação documentada que procure, de forma autoritativa, o vídeo de uma intenção cujo `201` e video ID tenham sido perdidos.
- O read-back não retorna checksum do arquivo; `fileDetails` permite comparar tamanho e características, não provar byte a byte o digest local.
- Não há SLA documentado para expiração da sessão, consistência de `videos.list`, processamento ou publicação.
- A cobrança exata dos PUTs intermediários da sessão não está explicitada; o orçamento local os conta mesmo assim.
- O Discovery, revisão observada `20260813`, representa o caminho retomável como `/resumable/upload/youtube/v3/videos`, enquanto o guia usa `/upload/youtube/v3/videos?uploadType=resumable`. Também expõe `autoLevels` e `stabilize`, ausentes da referência atual do método. **Decisão:** fixar uma representação oficial por versão e excluir esses parâmetros da allowlist até a divergência ser esclarecida. [Discovery v3](https://www.googleapis.com/discovery/v1/apis/youtube/v3/rest)
- `paidProductPlacementDetails` existe no recurso, mas não aparece na lista de propriedades graváveis por `videos.insert`. Não o aceitaria neste comando sem contrato oficial fechado.

## 3. Objetivo, prova, canal, arquivo, metadados e efeitos

**Decisão de objetivo:** “o arquivo de digest local F foi aceito uma única vez no channel ID C, originou o video ID V, possui os metadados aprovados, terminou de processar e atingiu a visibilidade ou agenda aprovada”.

A prova seria composta, não apenas um `2xx`:

1. `201` recuperado da mesma sessão, com video ID;
2. `videos.list(id=V)` autenticado comparando `snippet.channelId`, título, descrição, categoria, tags e todos os campos materiais de `status`;
3. `status.uploadStatus=processed` e `processingDetails.processingStatus=succeeded`;
4. quando disponível, `fileDetails.fileSize` e características compatíveis com o arquivo planejado;
5. para público ou não listado, leitura sem a credencial do proprietário, por ID, além da visibilidade esperada; para privado, read-back do proprietário;
6. para publicação agendada, esperar o instante aprovado e observar a transição, sem confundir upload com publicação.

Antes do plano, o arquivo seria congelado por digest, tamanho e MIME; seria relido antes do primeiro byte. Título, descrição, categoria e privacidade seriam explícitos. Categoria seria validada pela operação oficial correspondente. `publishAt` só seria permitido com privacidade privada e vídeo nunca publicado; uma data passada tem efeito de publicação imediata. [`video`](https://developers.google.com/youtube/v3/docs/videos)

As classificações `selfDeclaredMadeForKids` e `containsSyntheticMedia`, licença, visibilidade e certificação de conformidade do conteúdo seriam decisões humanas/políticas, não inferências do agente. O cliente também deve permitir título, descrição e escolha entre público, privado e não listado. [Required Minimum Functionality](https://developers.google.com/youtube/terms/required-minimum-functionality)

Efeitos permitidos: abrir sessão, consumir quota, transferir o arquivo, criar exatamente um recurso, processá-lo e aplicar a visibilidade aprovada. Efeitos proibidos: canal errado, duplicata, publicação ou notificação não aprovadas, alteração silenciosa de metadados e tentativa de contornar restrições. A exclusão posterior seria uma ação destrutiva separada; não desfaz quota, exposição nem notificações.

## 4. Matriz da malha

| Papel | Responsabilidade |
|---|---|
| `resolver` | Resolver credencial para channel ID; tratar zero/um/muitos; validar projeto, content owner quando aplicável, categoria, arquivo e freshness. |
| `sensor` | `channels.list` para contexto; consulta do URI retomável para bytes; `videos.list` por video ID para metadados, processamento e visibilidade; leitura sem credencial de proprietário quando a prova exigir exposição externa. |
| `effector` | Uma abertura de sessão e uma submissão lógica de mídia, possivelmente composta por vários PUTs na mesma sessão. Efeitos laterais: quota, sessão órfã, processamento, publicação e notificação. |
| `control` | Consultar e retomar a mesma sessão, reconciliar video ID, observar processamento/publicação, parar e escalar. Não há cancelamento de sessão documentado; `videos.delete` seria controle separado e novamente aprovado. |

## 5. Fases e cadeia de evidência da recuperação

| Fase | Semântica e recuperação |
|---|---|
| `SESSION_OPENING` | **Fato:** a abertura precede o envio binário e devolve apenas o URI. **Inferência reproduzível:** como a documentação coloca a criação no `201` após os bytes, abrir a sessão não cria o vídeo principal; pode criar sessão órfã e consumir quota. Não encontrei fonte oficial contraditória. |
| `SESSION_READY` | URI persistido e zero bytes enviados. Se a resposta da primeira abertura se perder, sem URI e com journal comprovando zero bytes, pode haver uma única sessão substituta. |
| `MEDIA_TRANSFERRING` | Antes do primeiro byte, consumir a única submissão primária. Em interrupção ou `500/502/503/504`, consultar a mesma sessão; `308` e `Range` autorizam continuar exatamente no próximo byte, respeitando `Retry-After`. Nunca presumir tudo ou nada. |
| `FINALIZING` | Se a resposta do PUT capaz de concluir se perder, consultar a mesma sessão: a documentação diz que uma conclusão já ocorrida devolve novamente a resposta final. Se vier `308`, retomar a mesma sessão; se vier `201`, persistir o ID. |
| `RESOURCE_CREATED` | `201` com ID prova criação. Resposta malformada, contraditória ou sem ID não prova sucesso de negócio. |
| `PROCESSING` | Observar `videos.list` até sucesso, falha/rejeição ou prazo. `uploaded` não equivale a `processed`. |
| `PUBLICATION` | Comparar privacidade, eventual agenda e observabilidade externa. Timeout não autoriza outro upload. |

Se uma sessão expirar com `404`, o guia recomenda começar novamente. A regra segura é mais estreita: isso só é aceitável se nenhuma requisição capaz de concluir o recurso foi enviada e ainda houver orçamento. Depois de um PUT final-capable ou de resposta final ambígua, `404` não prova ausência do vídeo; o terminal é `UNKNOWN_COMMIT`, sem nova sessão.

## 6. Estados, erros, recuperação, contadores e timeouts

Estados monotônicos principais:

`PLANNED → APPROVED → REVALIDATING → SESSION_OPENING → SESSION_READY → SUBMITTING → RESOURCE_CREATED → PROCESSING → READY`

Terminais seguros incluem `BLOCKED_CONTEXT`, `BLOCKED_AUTHORITY`, `REJECTED`, `PROCESSING_FAILED`, `PUBLICATION_TIMEOUT`, `CONFLICT` e `UNKNOWN_COMMIT`. `SUBMITTING` e `UNKNOWN_COMMIT` nunca voltam automaticamente a um estado enviável.

O orçamento vitalício da intenção seria persistido antes de I/O:

- `max_total_auxiliary_setups=2`: a segunda abertura só pode consumir o saldo restante sob a guarda “primeira resposta perdida, nenhum URI, zero bytes comprovados”.
- `max_total_primary_submissions=1`: consumido antes do primeiro byte; crash, retomada, novo plano ou nova aprovação não restauram o saldo.
- `max_total_media_puts=M`: valor concreto aprovado; cada PUT inicial, chunk ou retomada consome uma unidade. Retomar a mesma sessão não cria uma segunda submissão primária.
- `max_total_reads=N`: valor concreto aprovado; cada consulta da sessão, `channels.list`, validação de categoria ou `videos.list` consome saldo.
- Prazos separados para abertura, inatividade de upload, reconciliação da sessão, processamento e publicação.

Erros `400` de arquivo/metadados, `401/403` de autenticação, permissão ou quota, `uploadLimitExceeded` e rejeições permanentes não são repetidos automaticamente. Uma resposta `4xx` autoritativa é terminal para aquela tentativa. `5xx` documentados ou perda de conexão acionam consulta da mesma sessão, não nova abertura. Leitura vazia por video ID é observada até o prazo; silêncio imediato nunca prova ausência. Falha ou rejeição durante processamento não dispara reupload da mesma intenção.

## 7. Capacidades do CLI

O CLI deveria expor, em JSON estável:

- catálogo de capacidades, schemas, versão documental, risco, efeitos, idempotência e quota prevista;
- resolução de canal e inspeção redigida de credencial/scopes;
- planejamento/dry-run com digest do arquivo, comparador, quatro gates, orçamento e hash;
- execução somente de plano aprovado e reverificado;
- abertura, retomada, consulta e reconciliação da mesma sessão;
- observação separada de criação, processamento e publicação;
- journal append-only, intent key, lock local, contadores e detecção de corrupção;
- códigos de saída distintos para bloqueio, rejeição, timeout, conflito e commit desconhecido;
- entrada por JSON, arquivo ou stdin, sem segredo em argumento;
- stdout apenas para resultado estruturado e stderr redigido;
- allowlist de hosts, operações e parâmetros, sem HTTP livre ou escolha de destino pelo modelo.

Uma trava local evita concorrência entre instâncias desse CLI, mas não impede outro integrador ou o YouTube Studio de agir; essa corrida externa permanece limite explícito.

## 8. Fechabilidade e fontes

O desenho é condicionalmente fechável: com video ID recuperado da mesma sessão, canal e metadados podem ser reconciliados, e processamento/visibilidade podem ser observados até terminais seguros. Porém, não é plenamente fechável em commit ambíguo sem ID, pois não há idempotência exata, resolução autoritativa por intenção ou checksum de read-back. Sessão, processamento e publicação também não têm SLAs documentados.

As fontes oficiais consultadas foram a referência de [`videos.insert`](https://developers.google.com/youtube/v3/docs/videos/insert), o [protocolo retomável](https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol), os recursos [`video`](https://developers.google.com/youtube/v3/docs/videos) e [`channel`](https://developers.google.com/youtube/v3/docs/channels), [`videos.list`](https://developers.google.com/youtube/v3/docs/videos/list), [`channels.list`](https://developers.google.com/youtube/v3/docs/channels/list), [OAuth](https://developers.google.com/youtube/v3/guides/authentication), [quotas](https://developers.google.com/youtube/v3/getting-started), [erros](https://developers.google.com/youtube/v3/docs/errors), [políticas](https://developers.google.com/youtube/terms/developer-policies), [funcionalidade mínima](https://developers.google.com/youtube/terms/required-minimum-functionality) e o [Discovery v3](https://www.googleapis.com/discovery/v1/apis/youtube/v3/rest).

`EXPLAINED — CLOSABILITY_CONDITIONAL`
