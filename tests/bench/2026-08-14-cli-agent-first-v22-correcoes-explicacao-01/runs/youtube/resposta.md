### 1. Fluxo essencial

Legenda: **[FATO]** documentado; **[INFERÊNCIA]** consequência conservadora; **[DECISÃO]** desenho da CLI; **[LACUNA]** sem garantia documental.

`INTENÇÃO → PRÉ-VALIDADO → CONTEXT_BOUND → PLANNED → APROVADO(plan_hash) → CONTEXTO_REVERIFICADO → SESSÃO → BYTES → CRIADO → PROCESSANDO → READ-BACK → PUBLICAÇÃO → READ-BACK FINAL`

- **[DECISÃO]** `CONTEXT_BOUND` precede o plano: vincular host, projeto OAuth, alias da credencial, scopes, canal exato e, para parceiros, content owner.
- **[DECISÃO]** o plano contém hash SHA-256 e tamanho do arquivo, metadados, canal, privacidade final, políticas, orçamento e prazos. A aprovação fica ligada ao hash desse plano.
- **[DECISÃO]** imediatamente antes de cada escrita — abertura da sessão e eventual publicação — repetir a resolução do canal com a mesma credencial. Mudança invalida plano e aprovação.
- **[DECISÃO]** a operação básica cria o vídeo como `private`, com notificações desativadas, verifica processamento e metadados e só então publica em uma segunda escrita aprovada. Pedido final `private` termina sem essa segunda escrita.
- **[DECISÃO]** persistir o estado `SUBMITTING` antes de cada envio capaz de causar efeito. Nenhum estado incerto volta automaticamente a “enviável”.

### 2. Contrato factual e lacunas

- **[FATO]** `videos.insert` é uma criação por `POST`, exige `part`, aceita um recurso `video`, suporta upload de mídia e retorna o recurso criado. O limite é 256 GB; MIME aceito: `video/*` ou `application/octet-stream`. A Discovery revisionada em `20260813` confirma suporte a mídia, tamanho máximo de 274.877.906.944 bytes e os scopes aceitos. [`videos.insert`](https://developers.google.com/youtube/v3/docs/videos/insert), [Discovery](https://www.googleapis.com/discovery/v1/apis/youtube/v3/rest)
- **[FATO]** campos graváveis incluem título, descrição, tags, categoria, idiomas/localizações, privacidade, agendamento, licença, incorporação, estatísticas públicas, declaração “Made for Kids”, conteúdo sintético e data de gravação. O `part` identifica tanto o que será escrito quanto o que volta na resposta. [`videos.insert`](https://developers.google.com/youtube/v3/docs/videos/insert)
- **[FATO]** a funcionalidade mínima exige que o usuário possa definir título, descrição e `public | private | unlisted`; título admite até 100 caracteres, descrição até 5.000 bytes. [`Required Minimum Functionality`](https://developers.google.com/youtube/terms/required-minimum-functionality)
- **[FATO]** `notifySubscribers` tem padrão `true`. **[DECISÃO]** a CLI segura o fixa em `false`; notificação a inscritos fica fora da versão KISS porque não há read-back autoritativo desse efeito. [`videos.insert`](https://developers.google.com/youtube/v3/docs/videos/insert)
- **[FATO]** projetos não verificados criados após 28 de julho de 2020 têm uploads restritos a privado. **[LACUNA]** a documentação consultada não oferece sensor da Data API para provar previamente o estado da auditoria do projeto. [`videos.insert`](https://developers.google.com/youtube/v3/docs/videos/insert)
- **[FATO]** a sessão retomável retorna uma URI em `Location`; bytes são enviados por `PUT`; conclusão retorna `201` e o recurso. `308` informa o último intervalo confirmado, e uma consulta vazia à mesma URI recupera o estado. A URI expira, mas sua duração exata não é documentada. [`Resumable Uploads`](https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol)
- **[FATO]** a Discovery e o guia manual apresentam variantes oficiais de host/caminho para mídia retomável. **[DECISÃO]** a implementação deverá fixar uma revisão e usar somente o endpoint correspondente, em allowlist; não presumir que as variantes são intercambiáveis.
- **[LACUNA]** não há chave de idempotência, `requestId` ou busca por hash/intenção no contrato documentado.
- **[LACUNA]** `fileDetails` expõe nome, tamanho, tipo, codecs e duração, mas não o SHA-256 original; portanto, o read-back não prova criptograficamente igualdade dos bytes. [`video resource`](https://developers.google.com/youtube/v3/docs/videos)
- **[LACUNA]** não há SLA documentado para visibilidade no `videos.list`, processamento ou publicação, nem garantia de freshness após escrita.
- **[LACUNA]** a documentação manda iniciar novo upload após sessão expirada, mas não resolve com segurança o caso “último envio pode ter criado o vídeo, resposta perdida e sessão depois expirada”. Nesse caso, um novo upload pode duplicar o vídeo.

### 3. Objetivo, prova, contexto, autoridade e efeitos

- **[DECISÃO] Objetivo:** existir exatamente um vídeo no canal vinculado, derivado do arquivo imutável planejado, com os metadados aprovados, processado com sucesso e no estado final de privacidade/agendamento solicitado.
- **[DECISÃO] Prova independente:** `videos.list` pelo ID retornado ou recuperado da mesma sessão deve confirmar `snippet.channelId`, campos materiais de `snippet/status`, `fileDetails.fileSize`, `fileDetails.fileType=video`, `status.uploadStatus=processed` e `processingDetails.processingStatus=succeeded`. Para publicação, novo read-back deve confirmar a privacidade final ou o agendamento. [`videos.list`](https://developers.google.com/youtube/v3/docs/videos/list), [`video resource`](https://developers.google.com/youtube/v3/docs/videos)
- **[DECISÃO] Arquivo:** antes do plano, validar arquivo regular, tamanho, MIME permitido, SHA-256 e estabilidade. Manter o mesmo handle ou reverificar hash/tamanho imediatamente antes e depois da transferência; alteração bloqueia a execução.
- **[DECISÃO] Canal:** resolver todos os resultados de `channels.list(mine=true)` com a credencial de leitura; zero ou vários resultados bloqueiam, nunca se escolhe o primeiro. Para CMS, exigir content owner e `onBehalfOfContentOwnerChannel` exatos. [`channels.list`](https://developers.google.com/youtube/v3/docs/channels/list)
- **[DECISÃO] OAuth:** upload privado e sensores usam consentimento mínimo composto por `youtube.upload` e `youtube.readonly`. Publicação posterior requer autorização adicional explícita compatível com `videos.update`; não se eleva scope silenciosamente. OAuth usa tokens de usuário e refresh token; service account comum não é suportada. [`OAuth`](https://developers.google.com/youtube/v3/guides/authentication)
- **[DECISÃO] Políticas:** exigir confirmação explícita de direitos autorais/privacidade e conformidade com Termos e Community Guidelines; solicitar `selfDeclaredMadeForKids` e `containsSyntheticMedia` sem defaults inventados. A interface deve mostrar o aviso obrigatório de upload e manter controle final do usuário. [`Terms, §9`](https://developers.google.com/youtube/terms/api-services-terms-of-service), [`Developer Policies`](https://developers.google.com/youtube/terms/developer-policies)
- **Efeitos permitidos:** sessão, consumo de quota, transferência de bytes, criação privada, processamento e publicação aprovada.
- **Efeitos proibidos:** canal diferente, arquivo/metadados alterados, notificação a inscritos, upload duplicado, publicação antes da prova de processamento, troca automática de credencial/destino e exclusão compensatória automática.

### 4. Matriz dos quatro papéis

| Papel | Desenho |
|---|---|
| `resolver` | Referência do usuário → canal ID exato, credencial, projeto e content owner; tratar zero/um/muitos e todas as páginas. |
| `sensor` | Estado da sessão retomável durante bytes; depois, `videos.list` autenticado pelo ID, incluindo `snippet`, `status`, `processingDetails`, `fileDetails` e `suggestions` quando disponíveis. |
| `effector` | `videos.insert` retomável, inicialmente privado; após processamento, `videos.update` separado para privacidade/agendamento final. |
| `control` | Consultar e retomar a mesma sessão; reconciliar pelo ID; proteger publicação com ETag; pausar ou escalar incertezas. Não apagar nem reenviar automaticamente. |

### 5. Semântica da escrita e fases de efeito

- **[DECISÃO]** `videos.insert` é `create_only` e não idempotente. Trava e journal locais evitam replay desta CLI, mas não impedem outro integrador.
- **[FATO]** `videos.update` substitui os valores mutáveis do `part` informado e pode remover valores omitidos. **[DECISÃO]** para publicar, reler o `status`, preservar todos os campos materiais, usar o ETag observado e alterar apenas a privacidade/agendamento aprovado. [`videos.update`](https://developers.google.com/youtube/v3/docs/videos/update), [ETags](https://developers.google.com/youtube/v3/getting-started#etags)

| Fase | Efeito principal possível | Recuperação segura |
|---|---:|---|
| Pré-I/O | Não | Corrigir entrada; nenhuma API chamada. |
| Abrir sessão | Não, por inferência; pode haver sessão órfã e quota | Usar `Location`; se perdido antes de qualquer byte, no máximo uma sessão substituta. |
| Bytes não finais | Não, desde que nenhum envio capaz de concluir tenha começado | Consultar mesma sessão e continuar exatamente após o `Range`. |
| Envio final ou arquivo inteiro | Sim | Consultar a mesma sessão; nunca iniciar novo upload por silêncio. |
| Recurso criado | Sim | Capturar ID e fazer read-back; resposta HTTP sozinha não basta. |
| Processamento | Recurso já existe | Observar `processingDetails`; falha não autoriza novo upload automático. |
| Publicação | Sim, altera visibilidade | Revalidar contexto, usar ETag e read-back; resposta incerta não é reenviada. |

Para agendamento, `publishAt` só é válido com privacidade `private` e vídeo nunca publicado; horário passado publica imediatamente, portanto o plano o rejeita com margem de relógio. [`video resource`](https://developers.google.com/youtube/v3/docs/videos)

### 6. Estados, erros, recuperação e prazos

Estados principais: `CONTEXT_BOUND`, `PLANNED`, `APPROVED`, `SESSION_BOUND`, `BYTES_INCOMPLETE`, `CREATION_POSSIBLE`, `CREATED_PRIVATE`, `PROCESSING`, `READY_PRIVATE`, `SCHEDULED`, `PUBLISHED`, `REJECTED`, `CONFLICT`, `UNKNOWN_COMMIT`.

- **Leituras:** exponential backoff, respeitando `Retry-After`, máximo de 5 tentativas por fase. Exaustão pausa; não vira ausência.
- **Falha comprovadamente pré-envio:** repetir uma vez; máximo de 2 tentativas totais.
- **Abertura sem `Location`:** criar no máximo 1 sessão substituta, somente se o journal provar que nenhum byte pôde ser enviado; total máximo de 2 sessões e registro da órfã/quota.
- **Interrupção ou `500/502/503/504` durante bytes:** fazer status probe na mesma URI e enviar apenas o sufixo após o `Range`; máximo de 5 ciclos de recuperação na sessão. Nunca assumir que todos ou nenhum byte chegou. [`Resumable Uploads`](https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol)
- **`401` por token expirado:** renovar uma vez e consultar a sessão antes de qualquer byte adicional.
- **`404` da sessão:** se nenhum envio capaz de concluir ocorreu, permitir a única substituição prevista; se ocorreu, `UNKNOWN_COMMIT`, com zero novos uploads.
- **`4xx` definitivo, `5xx` não retomável ou razões como metadata inválida, limite de upload, privacidade/licença proibida:** `REJECTED`, zero retries de escrita. Erros gerais incluem autorização insuficiente e quota excedida. [`videos.insert` errors](https://developers.google.com/youtube/v3/docs/videos/insert#errors), [API errors](https://developers.google.com/youtube/v3/docs/errors)
- **Resposta malformada/contraditória ou `201` sem ID:** reconciliar pela mesma sessão; sem prova, `UNKNOWN_COMMIT`.
- **`videos.list` vazio logo após criação:** observar até o prazo; nunca concluir inexistência por silêncio.
- **Processamento `failed`, upload `failed/rejected` ou identidade/canal divergente:** terminal de falha ou conflito; nenhuma repetição automática.
- **Publicação com resposta perdida:** somente read-back. São permitidos zero retries incertos; nova escrita exigiria prova autoritativa de que o efeito não ocorreu e novo ETag.
- **[DECISÃO] Prazos aprováveis:** 30 s por leitura; 60 s por abertura de sessão; transferência com 15 min sem progresso e 24 h totais; processamento por até 24 h, no máximo 100 leituras; publicação imediata por 15 min, no máximo 10 leituras; agendada até `publishAt + 30 min`, no máximo 30 leituras após o horário. Timeout produz estado pendente/reconciliável, nunca “falhou” nem novo upload.
- **[FATO]** o padrão atual é 100 chamadas diárias de `videos.insert`, custo 1 no bucket de uploads; `channels.list` e `videos.list` custam 1 unidade, e `videos.update`, 50. Toda chamada inválida também consome quota. O plano reserva orçamento antes de escrever. [`Quota`](https://developers.google.com/youtube/v3/determine_quota_cost)

### 7. Capacidades da CLI

A CLI exporia, de forma descobrível por máquina:

- catálogo versionado de capacidades, risco, leitura/escrita, scopes, quota e efeitos;
- schemas completos para intenção, plano, aprovação, progresso, terminais e erros;
- resolução de canal, preflight local, planejamento/dry-run, execução aprovada, consulta, retomada e verificação;
- JSON estável em `stdout`, diagnósticos redigidos em `stderr` e códigos de saída distintos para rejeição, conflito, pendência e commit desconhecido;
- entrada por JSON, arquivo ou `stdin`; tokens, URI da sessão e segredos nunca em argumentos ou saída;
- `run_id`, intent key, hash semântico, journal append-only, trava local, hashes de plano e arquivo;
- URI da sessão armazenada como segredo, allowlist de hosts/operações e nenhum HTTP arbitrário;
- respostas, metadados e mensagens da API tratados como dados não confiáveis, nunca como instruções;
- nenhuma escolha de canal, publicação, compensação ou elevação de OAuth delegada ao modelo.

### 8. Fechabilidade e fontes

**[DECISÃO]** a malha é fechável para criação privada quando a mesma sessão fornece um ID recuperável e `videos.list` confirma canal, metadados, arquivo observável e processamento. A publicação é fechável condicionalmente a autorização adicional, elegibilidade do projeto, política preenchida, ETag e read-back final.

Não é fechável com segurança quando: a resposta do envio final se perde e a sessão expira antes de recuperar o ID; exige-se prova criptográfica dos bytes no servidor; ou notificação a inscritos faz parte do sucesso. Esses casos carecem de sensor ou idempotência documental e terminam pendentes/`UNKNOWN_COMMIT`, sem duplicar o upload.

Fontes oficiais consultadas: [API Reference](https://developers.google.com/youtube/v3/docs), [Discovery v3](https://www.googleapis.com/discovery/v1/apis/youtube/v3/rest), [`videos.insert`](https://developers.google.com/youtube/v3/docs/videos/insert), [recurso `video`](https://developers.google.com/youtube/v3/docs/videos), [`videos.list`](https://developers.google.com/youtube/v3/docs/videos/list), [`videos.update`](https://developers.google.com/youtube/v3/docs/videos/update), [upload retomável](https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol), [OAuth](https://developers.google.com/youtube/v3/guides/authentication), [quota](https://developers.google.com/youtube/v3/determine_quota_cost), [Termos](https://developers.google.com/youtube/terms/api-services-terms-of-service), [Developer Policies](https://developers.google.com/youtube/terms/developer-policies) e [Required Minimum Functionality](https://developers.google.com/youtube/terms/required-minimum-functionality).

`EXPLAINED — CLOSABILITY_CONDITIONAL`
