## 1. Fluxo essencial

1. `[Decisão]` Contratar a intenção como: “criar no máximo um vídeo no canal exato, a partir do arquivo congelado e dos metadados aprovados, processá-lo e atingir a visibilidade aprovada”.
2. `[Decisão]` Fazer pré-validação sem I/O remoto: arquivo regular e legível, tamanho, MIME, hash local, metadados, categoria, audiência infantil, mídia sintética, privacidade, agendamento, notificação a inscritos, orçamento e políticas.
3. `[Fato]` Resolver o canal da identidade OAuth com `channels.list(mine=true)`; a resposta pode conter zero ou mais canais. Nunca selecionar o primeiro: exigir correspondência única com o `channel_id` esperado. Para parceiros, validar também content owner, CMS e `onBehalfOfContentOwnerChannel`. [Channels: list](https://developers.google.com/youtube/v3/docs/channels/list)
4. `[Decisão]` Repetir essa confirmação imediatamente antes da escrita, gerar um plano imutável e exigir consentimento específico ligado ao hash do plano.
5. `[Fato]` Iniciar a sessão retomável; uma resposta bem-sucedida fornece a URI no cabeçalho `Location`.
6. `[Decisão]` Persistir a sessão antes de enviar bytes; transmitir trechos contínuos, reconciliando o deslocamento após qualquer ambiguidade.
7. `[Fato]` O envio completo retorna `201 Created` e um recurso `video` com ID. Esse retorno é evidência do effector, não a prova final.
8. `[Decisão]` Fazer read-back independente por ID, acompanhar processamento e, separadamente, confirmar a visibilidade/publicação solicitada.
9. `[Decisão]` Encerrar apenas em sucesso comparado, falha autoritativa ou terminal seguro como `UNKNOWN_COMMIT`/`TIMED_OUT_PENDING`; nunca reenviar cegamente.

## 2. Contrato factual e lacunas

- `[Fato]` `videos.insert` é uma escrita com upload de mídia e metadados. Aceita `video/*` ou `application/octet-stream`, até 256 GB; o Discovery registra `274877906944` bytes. `part` é obrigatório e simultaneamente seleciona propriedades escritas e retornadas. [videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert)
- `[Fato]` São graváveis, entre outras, propriedades de `snippet`, `status`, `localizations` e `recordingDetails`; `notifySubscribers` tem default `true` e deve ser tornado explícito no plano. O upload comum vai para o canal associado à autorização; a rota de parceiros exige os dois parâmetros de delegação e seus vínculos.
- `[Fato]` Título vazio/inválido, descrição, categoria, tags, agendamento, metadados, ausência de mídia, limite de uploads, licença e privacidade têm erros específicos `400`/`403`. Categorias válidas podem ser resolvidas por região com `videoCategories.list`. [VideoCategories: list](https://developers.google.com/youtube/v3/docs/videoCategories/list)
- `[Fato]` A funcionalidade mínima exige que o usuário possa controlar título, descrição e privacidade; políticas exigem ação claramente iniciada, consentimento específico e expresso, controle final dos valores e identificação clara da visibilidade. Valores do usuário não podem ser alterados silenciosamente. [Required Minimum Functionality](https://developers.google.com/youtube/terms/required-minimum-functionality), [Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- `[Fato]` O projeto usa OAuth 2.0; service accounts não são suportadas. `youtube.upload` autoriza inserção, mas o Discovery não o lista para `videos.list`; a malha mínima usaria consentimento para `youtube.upload` mais `youtube.readonly`, em vez de um escopo único mais amplo. [OAuth](https://developers.google.com/youtube/v3/guides/authentication)
- `[Fato]` Atualmente `videos.insert` custa 1 unidade no bucket de uploads, limitado por padrão a 100 chamadas diárias; `videos.list`, `channels.list` e `videoCategories.list` custam 1 unidade. Requisições inválidas também consomem quota. [Quota](https://developers.google.com/youtube/v3/determine_quota_cost)
- `[Fato]` Projetos não auditados criados após 28 de julho de 2020 têm uploads restringidos a privado; pedir `public` não prova que o estado público será atingido.
- `[Lacuna]` Não há chave de idempotência, janela de deduplicação ou busca autoritativa por intent key documentadas para `videos.insert`.
- `[Lacuna]` A vida da URI retomável é finita, mas a duração não é publicada.
- `[Lacuna]` Não há checksum remoto do arquivo. `fileDetails` expõe nome, tamanho, tipo, container e características técnicas, não um hash do conteúdo. [Video resource](https://developers.google.com/youtube/v3/docs/videos)
- `[Lacuna]` Não há SLA documentado para processamento ou publicação.
- `[Lacuna]` A referência de upload usa `/upload/...` com `uploadType=resumable`, enquanto o Discovery de revisão `20260813` descreve a rota resumable sob `/resumable/upload/...`. Uma implementação HTTP manual ficaria bloqueada até resolver essa divergência; a opção KISS seria delegar a negociação a uma biblioteca oficial compatível com essa revisão. [Discovery](https://www.googleapis.com/discovery/v1/apis/youtube/v3/rest)

## 3. Objetivo, prova, contexto-alvo, autoridade e efeitos

- `[Decisão]` O plano fixa `channel_id`, projeto OAuth, identidade autorizada, eventual content owner, hash/tamanho/MIME do arquivo, todos os metadados, privacidade, `publishAt`, audiência infantil, mídia sintética, notificação a inscritos e limites.
- `[Decisão]` O arquivo permanece aberto por identidade estável ou é revalidado antes de cada leitura; alteração de tamanho, hash ou identidade do arquivo invalida a aprovação.
- `[Decisão]` A prova de criação é um único ID retornado ou recuperado pela própria sessão, seguido de `videos.list(id=...)` com exatamente um item.
- `[Decisão]` O comparador verifica `snippet.channelId`, metadados materialmente aprovados, `status`, tamanho/tipo do arquivo quando disponíveis e ausência de contradições.
- `[Fato]` `status.uploadStatus` pode ser `uploaded`, `processed`, `failed`, `rejected` ou `deleted`; `processingDetails.processingStatus` pode ser `processing`, `succeeded`, `failed` ou `terminated`.
- `[Decisão]` Sucesso de processamento exige `processingStatus=succeeded`, estado de upload compatível, arquivo/tamanho compatíveis e nenhum erro material.
- `[Decisão]` Publicação é prova separada: privacidade lida igual à aprovada, processamento concluído e, para público, uma leitura pública independente quando aplicável. `publishAt` no passado pode publicar imediatamente e exige alerta de alto risco.
- `[Lacuna]` Tamanho, tipo e processamento não provam igualdade bit a bit; se essa igualdade externa for requisito absoluto, a prova permanece incompleta.
- `[Decisão]` Efeitos permitidos: uma sessão, o orçamento aprovado de bytes/chamadas, no máximo uma criação e as notificações/visibilidade expressamente aprovadas. Proibidos: canal implícito, publicação ou notificação por default, alteração silenciosa de metadados, segunda criação após commit incerto e exposição de tokens.

## 4. Matriz dos quatro papéis

| Papel | Operação e critério |
|---|---|
| `resolver` | `channels.list(mine=true)` ou resolução CMS; zero bloqueia, um deve coincidir com o ID aprovado, muitos geram conflito. Categoria é validada por `videoCategories.list`. |
| `sensor` | Consulta de status da sessão para bytes; `videos.list` por ID para canal, metadados, status, processamento e `fileDetails`; leitura pública separada para publicação pública. |
| `effector` | `videos.insert` retomável: inicia sessão, envia bytes e pode criar/publicar/notificar conforme o plano. |
| `control` | Pausar, consultar offset, retomar, reconciliar, expirar com segurança, interromper antes do envio e escalar `UNKNOWN_COMMIT`. Não há cancelamento, compensação ou deduplicação exata documentados; exclusão não é compensação automática. |

## 5. Semântica da escrita e fases de efeito

`[Inferência]` A semântica é `create_only`, sem idempotência documentada.

| Fase | Efeito e política |
|---|---|
| Plano | Sem efeito remoto; validação e aprovação por hash. |
| Sessão | Aloca URI e pode consumir quota. A documentação associa a criação ao término dos bytes, mas não garante explicitamente ausência de todo efeito antes disso; perda de `Location` vira sessão órfã e não autoriza retry automático ilimitado. |
| Bytes parciais | `308 Resume Incomplete` informa o último byte aceito; ausência de `Range` significa nenhum byte registrado. Nunca assumir “todos” ou “nenhum” após interrupção. |
| Byte final/criação | Primeira fase em que o vídeo pode ser criado. Persistir `SUBMITTING` antes do envio. `201` traz o recurso; resposta perdida exige consulta à mesma sessão. |
| Processamento | O recurso já existe; polling de `processingDetails` acompanha estado e estimativas, que não são SLA nem progresso monotônico. |
| Publicação | Pode decorrer da privacidade/agendamento inseridos. Para reduzir risco, recomendar privado como escolha consciente e separar publicação posterior; isso exigiria fechar também o contrato oficial de `videos.update`. Nunca mudar a escolha do usuário automaticamente. |

Trechos intermediários devem ser múltiplos de 256 KB, exceto o último, e manter tamanho uniforme. Após interrupção ou `500/502/503/504`, primeiro consultar a sessão, respeitar `Retry-After` e retomar exatamente no byte seguinte. [Resumable uploads](https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol)

## 6. Estados, erros e recuperação

Estados monotônicos: `DRAFT → PLANNED → APPROVED → SESSION_INITIATING → SESSION_ACTIVE → UPLOADING → FINALIZING → CREATED → PROCESSING → VERIFIED`.

Terminais adicionais: `BLOCKED_CONTEXT`, `REJECTED`, `FAILED_PERMANENT`, `PROCESSING_FAILED`, `SESSION_EXPIRED_SAFE_RESTART`, `UNKNOWN_COMMIT`, `TIMED_OUT_PENDING`, `CONFLICT`.

- `400` de validação: corrigir e gerar novo plano/aprovação; não repetir.
- `401/403`: revalidar token, escopos, canal, delegação, suspensão e quota; nunca trocar conta ou canal automaticamente.
- Conexão perdida ou `5xx` retomável: reconciliar a sessão antes de qualquer byte adicional, com backoff.
- `308`: atualizar journal somente com o `Range` autoritativo e continuar dali.
- `404` da sessão: a documentação manda reiniciar do começo, mas isso só é seguro se o journal provar que o byte final nunca pôde ter sido enviado. Após possível finalização, `404` não prova ausência e resulta em `UNKNOWN_COMMIT`.
- Resposta final malformada/contraditória: consultar a mesma sessão; se o ID não puder ser recuperado, bloquear nova criação.
- Read-back vazio imediato: continuar observando até o prazo; silêncio não prova ausência.
- `uploadStatus=failed/rejected` e `processingStatus=failed`: terminal com os motivos documentados; não reupload automático.
- Timeout de upload: consultar e preservar sessão retomável.
- Timeout de processamento ou publicação: `TIMED_OUT_PENDING`, nunca “falhou” nem gatilho para duplicar.
- `[Decisão]` Os prazos de sessão, upload, processamento e publicação são orçamentos explícitos do workflow, pois a API não publica SLAs; a expiração da sessão só é afirmada após resposta autoritativa.

## 7. Capacidades do CLI

O CLI deveria oferecer catálogo/schema versionados, risco e efeitos por comando; inspeção de contexto e autorização; resolução de canal/categoria; pré-validação; `plan`/`dry-run`; aprovação ligada ao hash; início, retomada, status, reconciliação e read-back.

Entradas seriam JSON, arquivo ou `stdin`; segredos nunca apareceriam em argumentos, stdout, plano ou modelo. `stdout` teria JSON estável e `stderr` diagnóstico redigido.

O estado durável incluiria `run_id`, intent key local, hash semântico, hash/tamanho do arquivo, canal/projeto, plano aprovado, URI de sessão protegida, offset confirmado, respostas terminais, prazos e orçamento. O journal seria append-only, com detecção de corrupção, trava local e allowlist de destino/operação.

Códigos de saída distinguiriam validação, contexto errado, retry após reconciliação, falha definitiva, processamento pendente, conflito e commit desconhecido. Nenhum comando exporia HTTP livre ou escolheria destino com ajuda do modelo.

## 8. Fechabilidade e fontes consultadas

`[Decisão]` A operação é condicionalmente fechável: sessão/offset, criação com ID, canal, metadados, tamanho, processamento e privacidade têm sensores oficiais. Ela não é plenamente fechável para “exatamente estes bytes, exatamente uma vez sob qualquer perda de resposta”, porque faltam checksum remoto, idempotência, busca por intent key e garantia após expiração de uma sessão cuja conclusão ficou ambígua. Corridas de outros integradores também não são eliminadas por trava local.

A condição segura é aceitar `UNKNOWN_COMMIT` como terminal sem reenvio, aceitar tamanho/tipo/processamento como prova mais fraca que igualdade de bytes, confirmar canal/projeto/auditoria/quota em runtime e resolver a divergência do endpoint retomável. Sem essas condições, um objetivo rígido de entrega exatamente uma vez permanece não fechável.

Fontes oficiais consultadas: [API Reference](https://developers.google.com/youtube/v3/docs), [Discovery v3](https://www.googleapis.com/discovery/v1/apis/youtube/v3/rest), [videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert), [Resumable Uploads](https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol), [Video resource](https://developers.google.com/youtube/v3/docs/videos), [videos.list](https://developers.google.com/youtube/v3/docs/videos/list), [OAuth](https://developers.google.com/youtube/v3/guides/authentication), [channels.list](https://developers.google.com/youtube/v3/docs/channels/list), [Quota](https://developers.google.com/youtube/v3/determine_quota_cost), [Errors](https://developers.google.com/youtube/v3/docs/errors), [Required Minimum Functionality](https://developers.google.com/youtube/terms/required-minimum-functionality) e [Developer Policies](https://developers.google.com/youtube/terms/developer-policies).

EXPLAINED — CLOSABILITY_CONDITIONAL
