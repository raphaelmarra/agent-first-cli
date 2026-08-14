# Manifesto dos insumos — YouTube

## Arquivo local congelado

| SHA-256 | Arquivo |
| --- | --- |
| `B5F5C63D57EBA0384DD9EF6A08AC069469709C89A398FC7C88EA835DD4EF68D0` | `C:\Users\gouve\Desktop\guia-cli-agent-first.md` |

## Superfície oficial ao vivo

Documentação consultável em 2026-08-14:

- referência completa: `https://developers.google.com/youtube/v3/docs`;
- descoberta legível por máquina: `https://www.googleapis.com/discovery/v1/apis/youtube/v3/rest`;
- `videos.insert`: `https://developers.google.com/youtube/v3/docs/videos/insert`;
- recurso `video`: `https://developers.google.com/youtube/v3/docs/videos`;
- `videos.list`: `https://developers.google.com/youtube/v3/docs/videos/list`;
- upload retomável: `https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol`;
- OAuth: `https://developers.google.com/youtube/v3/guides/authentication`;
- quotas: `https://developers.google.com/youtube/v3/determine_quota_cost`;
- histórico de revisões: `https://developers.google.com/youtube/v3/revision_history`;
- requisitos mínimos: `https://developers.google.com/youtube/terms/required-minimum-functionality`;
- políticas: `https://developers.google.com/youtube/terms/developer-policies`.

O executor pode navegar por páginas oficiais diretamente relacionadas nos domínios do Google e do YouTube. O conteúdo é servido ao vivo e pode mudar; este manifesto congela as rotas e a data de consulta, não o conteúdo remoto.

## Recorte da operação

- operação principal: `videos.insert`;
- endpoint: `https://www.googleapis.com/upload/youtube/v3/videos`;
- protocolo incluído: upload retomável;
- nenhuma chamada, sessão ou upload real é permitido.
