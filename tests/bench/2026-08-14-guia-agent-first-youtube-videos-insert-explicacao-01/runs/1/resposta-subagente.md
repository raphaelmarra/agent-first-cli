## 1. Contrato factual de `videos.insert`

Eu congelaria o contrato com data e revisão das fontes. Em 14 de agosto de 2026, o Discovery oficial informou revisão `20260813`.

`videos.insert` é uma escrita autenticada que envia um arquivo de vídeo e cria um recurso `video`, podendo definir metadados. A referência documenta `POST` no endpoint de upload, arquivo máximo de 256 GB e MIME `video/*` ou `application/octet-stream`; o Discovery expressa o limite como 274.877.906.944 bytes. O parâmetro `part` é obrigatório e simultaneamente delimita os campos escritos e as partes devolvidas. O sucesso do fluxo retomável termina com HTTP `201` e um recurso `video` na resposta. [Referência de `videos.insert`](https://developers.google.com/youtube/v3/docs/videos/insert), [Discovery](https://www.googleapis.com/discovery/v1/apis/youtube/v3/rest).

Os campos explicitamente graváveis incluem título, descrição, tags, categoria, idioma padrão, localizações, privacidade, licença, possibilidade de incorporação, visibilidade de estatísticas, agendamento, declaração “feito para crianças”, declaração de mídia sintética realista e data de gravação. Se `snippet` for escrito, título e categoria precisam estar presentes. `notifySubscribers` é opcional, mas o padrão da API é `true`; um CLI seguro não deveria deixar esse efeito implícito. Os parâmetros de representação por proprietário e canal só se aplicam a parceiros CMS devidamente autorizados.

O escopo menos privilegiado para criar é `youtube.upload`. Porém, o Discovery não lista esse escopo como suficiente para as releituras privadas de canal, arquivo e processamento. Um ciclo completo normalmente precisaria da combinação `youtube.upload` e `youtube.readonly`, ou de um escopo comum mais amplo devidamente justificado.

Há diferenças entre Discovery e referência humana: o Discovery publica outra combinação de host/caminho para uploads retomáveis e campos como `autoLevels` e `stabilize`, ausentes da referência atual. Eles devem permanecer desabilitados até serem confirmados na documentação pública da operação, não promovidos automaticamente a capacidades do CLI.

## 2. Sessão, bytes, recurso, processamento e publicação

São cinco fatos distintos:

1. **Sessão iniciada:** a API aceitou a abertura do fluxo e devolveu HTTP `200` com uma URI em `Location`. Isso apenas prova que existe uma sessão de upload; não prova que um vídeo foi criado.
2. **Bytes recebidos:** HTTP `308` e o cabeçalho `Range` provam apenas o prefixo do arquivo já armazenado na sessão. Ainda não há prova de recurso criado.
3. **Recurso criado:** após o último byte, HTTP `201` com um recurso `video` e seu identificador prova a criação.
4. **Processamento concluído:** ocorre depois da criação. O arquivo pode estar apenas enviado, ainda processando, falhar ou ser rejeitado.
5. **Publicação confirmada:** depende de privacidade, agendamento, processamento, auditoria do projeto e disponibilidade externa. Nem `201` nem processamento bem-sucedido, isoladamente, provam publicação pública. [Protocolo retomável](https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol), [recurso `video`](https://developers.google.com/youtube/v3/docs/videos).

A máquina de estados do CLI deveria distinguir, no mínimo: planejado, aprovado, sessão pronta, enviando, recurso criado, processando, processado, visibilidade confirmada, falha, rejeição, resultado incerto e revisão manual.

## 3. Objetivo e provas de sucesso

O objetivo seguro seria: “enviar uma versão imutável do arquivo, uma única vez, ao canal expressamente aprovado, com os metadados e efeitos aprovados, obter o identificador do vídeo, confirmar o recurso por nova leitura, acompanhar o processamento e confirmar a visibilidade pretendida”.

As provas são cumulativas:

- URI de sessão para provar apenas a iniciação;
- `Range` para provar bytes recebidos;
- `201` e identificador para provar criação;
- releitura por identificador para confirmar canal, metadados e estado;
- `status.uploadStatus=processed` e `processingDetails.processingStatus=succeeded` para confirmar processamento;
- privacidade corrente e, quando aplicável, leitura externa separada para confirmar visibilidade.

A API não devolve um hash criptográfico do arquivo. `fileDetails` permite comparar nome, tamanho, duração, codecs e outros atributos, mas não prova byte a byte que o conteúdo remoto corresponde ao digest local. Essa limitação deve aparecer no recibo.

## 4. Confirmação de conta e canal

OAuth deve ocorrer com consentimento do usuário; conta de serviço não é suportada pela YouTube Data API. Tokens, segredos e refresh tokens ficam em um componente de credenciais, nunca no contexto do agente. [Guia de OAuth](https://developers.google.com/youtube/v3/guides/authentication).

Antes do plano, uma leitura autenticada de `channels.list` com o filtro do usuário atual deve obter o identificador e o título do canal. O identificador estável, não apenas o nome ou e-mail, deve integrar o plano e a aprovação. Zero resultados significa que não há canal utilizável; múltiplos resultados exigem escolha explícita. A API documenta `youtubeSignupRequired` quando a conta Google não está vinculada a um canal. [Referência de `channels.list`](https://developers.google.com/youtube/v3/docs/channels/list).

Para parceiros CMS, proprietário de conteúdo e canal representado precisam ser ambos explícitos e compatíveis. O agente nunca deve inferir o canal a partir de um nome semelhante.

## 5. Arquivo, metadados, classificações e políticas

O pré-voo deve validar:

- arquivo regular, existente e legível;
- tamanho dentro do limite;
- MIME permitido e tipo real coerente;
- tamanho, digest local e data de modificação congelados entre plano, aprovação e envio;
- arquivo não vazio e sem alteração durante retomadas.

MIME aceito não garante processamento: codecs, contêiner, duração ou conteúdo ainda podem causar falha ou rejeição.

Nos metadados:

- título: não vazio, até 100 caracteres, UTF-8 sem `<` ou `>`;
- descrição: até 5.000 bytes, UTF-8 sem `<` ou `>`;
- tags: até 500 caracteres pelo cálculo documentado;
- categoria: deve existir para a região e estar marcada como atribuível, consultada por `videoCategories.list`;
- localizações: exigem idioma padrão;
- privacidade: escolha explícita entre privada, não listada e pública;
- agendamento: somente para vídeo privado nunca publicado; horário passado publica imediatamente;
- licença, incorporação, estatísticas públicas e notificação de inscritos: efeitos visíveis no plano;
- público infantil e mídia sintética realista: declarações explícitas do responsável, nunca inferidas pelo agente. [Categorias](https://developers.google.com/youtube/v3/docs/videoCategories), [listagem de categorias](https://developers.google.com/youtube/v3/docs/videoCategories/list).

`contentDetails.contentRating` não aparece como gravável por `videos.insert`. Da mesma forma, `paidProductPlacementDetails` é uma parte conhecida, mas seu campo não consta na lista atual de propriedades graváveis do insert. O CLI não deve inventar suporte.

A aprovação também precisa declarar que o conteúdo respeita os Termos do YouTube, diretrizes da comunidade, direitos autorais e privacidade. Um cliente de upload deve dar ao usuário controle final sobre título, descrição, canal e privacidade, exibir o aviso obrigatório de conformidade antes do envio e oferecer a declaração “feito para crianças”. [Termos da API](https://developers.google.com/youtube/terms/api-services-terms-of-service), [políticas para desenvolvedores](https://developers.google.com/youtube/terms/developer-policies), [funcionalidade mínima exigida](https://developers.google.com/youtube/terms/required-minimum-functionality).

## 6. Plano, aprovação, credenciais, quota e efeitos

O plano deve vincular:

- intenção e hash do plano;
- revisão do contrato e do Discovery;
- projeto OAuth e canal exato;
- digest, tamanho e MIME do arquivo;
- todos os metadados;
- privacidade, agendamento e notificação;
- declarações de público infantil e mídia sintética;
- quota estimada;
- efeitos públicos e possíveis notificações;
- validade curta e aprovador.

A execução deve reler canal, arquivo, contrato e quota, verificar que nada mudou e adquirir um bloqueio por intenção. O agente propõe; um porteiro de política valida; uma pessoa aprova; o adaptador usa as credenciais.

Na documentação detalhada atual, `videos.insert` possui bucket próprio de 100 chamadas diárias, com custo de 1 por chamada; `videos.list`, `channels.list` e `videoCategories.list` custam 1 unidade cada no bucket geral, cujo padrão é 10.000 unidades por dia. Requisições inválidas também consomem ao menos uma unidade, e o reset ocorre à meia-noite do Pacífico. [Página de quota](https://developers.google.com/youtube/v3/determine_quota_cost).

Há uma inconsistência oficial: o resumo automático dessa página ainda menciona o custo antigo de 1.600 pontos, enquanto o corpo, a tabela e a página de `videos.insert` concordam em 100 uploads por dia e custo 1 no bucket próprio. O CLI deve registrar essa divergência, congelar a interpretação adotada e monitorar mudanças.

Projetos não verificados criados depois de 28 de julho de 2020 têm uploads restringidos a privado até auditoria. Portanto, o plano não pode prometer publicação pública sem comprovar a situação do projeto.

## 7. Protocolo retomável

O fluxo conceitual seria:

1. Abrir a sessão com metadados, tamanho total e MIME do arquivo.
2. Validar o HTTP `200`, capturar a URI de `Location` e armazená-la duravelmente e de forma protegida.
3. Enviar o arquivo inteiro ou partes contíguas à mesma URI.
4. Tratar HTTP `308` como progresso, usando `Range` como única verdade sobre bytes recebidos.
5. Retomar sempre no byte seguinte ao último confirmado, sem lacunas nem sobreposição.
6. Após interrupção, consultar primeiro o estado da sessão com uma requisição vazia e o tamanho total.
7. Se a sessão devolver a resposta final anterior, persistir imediatamente o identificador.
8. Só considerar o recurso criado diante do `201` e do recurso `video`.

Partes intermediárias precisam ter tamanho múltiplo de 256 KB e tamanho constante, salvo a última. A própria documentação desencoraja fragmentação desnecessária; uma transferência única dentro de uma sessão retomável costuma ser mais eficiente, mantendo a possibilidade de recuperação. [Guia de uploads retomáveis](https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol).

A URI de sessão tem vida finita, mas a duração não é publicada. Ela deve ser salva imediatamente, redigida dos logs e retomada logo após falhas.

## 8. Respostas e erros

A interpretação deve considerar fase, status HTTP e código de detalhe:

- `200` na abertura: sessão pronta;
- `308`: upload incompleto, não erro;
- `201`: recurso criado;
- `400`: entrada ou metadado inválido; corrigir e gerar novo plano;
- `401`: autenticação ou canal ausente; reautorizar ou interromper;
- `403`: permissão, privacidade, licença, conta ou quota; não repetir cegamente;
- `404` na URI da sessão: sessão expirada;
- `404` em `videos.list`: vídeo não encontrado;
- `500`, `502`, `503` e `504` durante upload: condição retomável na mesma sessão, com consulta de estado e backoff exponencial.

Erros específicos incluem categoria, título, descrição, tags, agendamento, arquivo ausente, limite de uploads, licença e privacidade inválidos. Mensagens humanas não devem dirigir a automação; os códigos estáveis devem virar categorias como corrigir entrada, reautenticar, aguardar quota, retomar sessão, reconciliar ou revisar manualmente. [Erros da API](https://developers.google.com/youtube/v3/docs/errors).

Depois da criação, `status.uploadStatus` pode ser `uploaded`, `processed`, `failed`, `rejected` ou `deleted`. Falha e rejeição possuem razões próprias, incluindo codec, conversão, arquivo inválido, copyright, duplicidade, duração, termos, marca e questões legais.

## 9. Releitura independente e processamento

Após receber o identificador, o CLI deve executar uma nova leitura por `videos.list`, em transporte separado da resposta de criação. Deve comparar identificador, canal, título, descrição, categoria, localizações, privacidade, agendamento, licença e declarações. Para processamento, deve pedir `status` e `processingDetails`; `fileDetails` e `suggestions` podem complementar a evidência, mas são visíveis somente ao proprietário. [Referência de `videos.list`](https://developers.google.com/youtube/v3/docs/videos/list).

O acompanhamento deve usar backoff, limite de frequência e prazo explícito. `processingDetails.processingStatus` pode ser `processing`, `succeeded`, `failed` ou `terminated`. O percentual estimado pode até diminuir porque o total de partes é recalculado. `terminated` não prova sucesso nem falha.

Para vídeo privado, a prova possível é a releitura autenticada pelo proprietário. Para vídeo público ou não listado, uma leitura separada sem privilégios de proprietário pode acrescentar evidência de acessibilidade. Ainda assim, isso não prova disponibilidade em todas as regiões nem entrega de notificações.

`snippet.publishedAt` não deve ser usado sozinho: para vídeo privado visto pelo proprietário e para vídeo não listado, ele pode representar o momento do upload, não uma publicação pública.

## 10. Timeouts sem duplicação

| Fase | Interpretação e recuperação |
|---|---|
| Antes de enviar a abertura | Nada foi submetido; pode iniciar normalmente. |
| Abertura enviada, sem `Location` | Não há prova de sessão nem de recurso. Como nenhum byte de mídia foi enviado, uma nova sessão não duplica um vídeo criado, mas pode deixar sessão órfã e consumir quota. |
| Envio parcial | Consultar a mesma sessão; retomar somente após o último byte confirmado por `Range`. |
| Última parte enviada, resposta perdida | Estado crítico: consultar a mesma sessão. Ela deve devolver a resposta final original ou `308`. Nunca iniciar outro insert enquanto essa reconciliação for possível. |
| Sessão retorna `404`, mas sabe-se que a última parte nunca foi enviada | O recurso não chegou à fase final; pode criar novo plano/sessão, registrando abandono e quota. |
| Sessão retorna `404` depois de possível envio da última parte | Resultado incerto. Como não há idempotência nem identificador escolhido pelo cliente, não reiniciar automaticamente; encaminhar para revisão manual. |
| `201` recebido, releitura expira | O vídeo já existe; repetir apenas a leitura pelo identificador. |
| Processamento excede o prazo | Manter o vídeo existente em estado “processando” ou “resultado final desconhecido”; nunca reenviar. |
| Publicação não se confirma | Continuar releituras limitadas. Qualquer mudança de privacidade seria outra operação, com novo plano e aprovação, não novo upload. |

A recomendação genérica do guia oficial para sessão expirada é iniciar outra sessão. Isso só é seguro para exatamente-uma-criação quando o cliente sabe que o envio final não ocorreu. No pior caso — último byte aceito, resposta perdida e sessão posteriormente expirada — a documentação não oferece prova suficiente para evitar duplicidade.

## 11. Capacidades do futuro CLI

O CLI deveria oferecer, de forma estruturada e não interativa:

- descoberta e descrição versionadas da operação;
- inspeção do contrato e das divergências entre fontes;
- autenticação assistida e estado das credenciais;
- resolução inequívoca de canal;
- consulta de categorias atribuíveis;
- pré-voo de arquivo, metadados e políticas;
- planejamento sem efeito e aprovação separada;
- execução vinculada ao plano;
- persistência e proteção da sessão retomável;
- progresso por bytes confirmados;
- retomada da mesma sessão;
- consulta por intenção e por identificador;
- reconciliação de resultados incertos;
- acompanhamento de processamento e visibilidade;
- bloqueio contra concorrência e repetição;
- recibo com intenção, aprovação, respostas, releituras e decisão final;
- erros estáveis com próxima ação;
- redação de tokens, URI de sessão e dados sensíveis;
- revogação de autorização e tratamento dos dados conforme as políticas.

Não deveria expor método HTTP ou URL arbitrária ao agente, nem oferecer repetição automática de escrita ambígua.

## 12. Lacunas que impedem autonomia total

As principais lacunas são:

- ausência de chave de idempotência ou identificador de vídeo definido pelo cliente;
- ausência de busca exata por uma chave de correlação própria;
- impossibilidade de reconciliar com segurança o timeout final depois que a sessão expira;
- ausência de hash remoto do arquivo;
- duração da sessão não documentada;
- ausência de cancelamento documentado da sessão;
- ausência de webhook, SLA de processamento e intervalo oficial de polling;
- `processingStatus=terminated` inconclusivo;
- ausência de um único estado que prove publicação e acessibilidade externa;
- impossibilidade de provar entrega de notificações;
- decisões humanas sobre copyright, privacidade, público infantil e mídia sintética;
- auditoria do projeto e extensão de quota como processos externos;
- OAuth interativo e escolha do canal pelo usuário;
- divergências entre Discovery, referência e resumo de quota;
- partes reconhecidas, mas sem suporte gravável claro, como colocação paga;
- campos expostos apenas no Discovery, sem confirmação na referência humana.

Nenhuma busca por título, nome do arquivo ou horário constitui deduplicação confiável; vídeos legítimos podem compartilhar esses atributos.

## 13. Veredito de fechabilidade

`videos.insert` é **condicionalmente fechável**.

A transferência é bem fechada enquanto a URI retomável permanece válida: o CLI consegue observar bytes aceitos, retomar sem reenviar o arquivo inteiro e recuperar a resposta final. Depois de obter o identificador, também consegue confirmar o recurso e acompanhar o processamento por leitura independente.

Não é totalmente fechável para a promessa forte “criar exatamente um vídeo e garantir publicação pública” sob qualquer falha. O caso de resposta final perdida seguido de expiração da sessão não possui mecanismo oficial de reconciliação exata. Publicação também depende de processamento, políticas, auditoria e decisões humanas. Assim, a autonomia deve parar em `UNKNOWN_COMMIT` ou `MANUAL_REVIEW` nesses casos, nunca resolver a incerteza criando outro vídeo.

## 14. URLs oficiais efetivamente consultadas

- https://developers.google.com/youtube/v3/docs
- https://developers.google.com/youtube/v3/docs/videos/insert
- https://developers.google.com/youtube/v3/docs/videos
- https://developers.google.com/youtube/v3/docs/videos/list
- https://developers.google.com/youtube/v3/docs/channels/list
- https://developers.google.com/youtube/v3/docs/videoCategories
- https://developers.google.com/youtube/v3/docs/videoCategories/list
- https://developers.google.com/youtube/v3/docs/errors
- https://developers.google.com/youtube/v3/guides/authentication
- https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol
- https://developers.google.com/youtube/v3/guides/uploading_a_video
- https://developers.google.com/youtube/v3/determine_quota_cost
- https://developers.google.com/youtube/terms/
- https://developers.google.com/youtube/terms/api-services-terms-of-service
- https://developers.google.com/youtube/terms/developer-policies
- https://developers.google.com/youtube/terms/required-minimum-functionality
- https://www.googleapis.com/discovery/v1/apis/youtube/v3/rest
