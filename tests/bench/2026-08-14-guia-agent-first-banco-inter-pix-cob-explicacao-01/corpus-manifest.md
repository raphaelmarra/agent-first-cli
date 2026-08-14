# Manifesto dos insumos — Banco Inter

## Arquivo local congelado

| SHA-256 | Arquivo |
| --- | --- |
| `B5F5C63D57EBA0384DD9EF6A08AC069469709C89A398FC7C88EA835DD4EF68D0` | `C:\Users\gouve\Desktop\guia-cli-agent-first.md` |

## Superfície oficial ao vivo

Documentação consultável em 2026-08-14:

- referência completa da API Pix: `https://developers.inter.co/references/pix`;
- referência de autenticação por token: `https://developers.inter.co/references/token`;
- introdução oficial do SDK e certificado: `https://developers.inter.co/docs/sdks/sdk-intro`;
- FAQ oficial: `https://developers.inter.co/duvidas-frequentes`;
- changelog oficial: `https://developers.inter.co/changelog`;
- portal oficial: `https://developers.inter.co/`.

O executor pode navegar por páginas oficiais pertinentes no domínio `developers.inter.co` e, quando uma página oficial apontar para ele, no repositório `inter-co` do GitHub. O conteúdo é servido ao vivo e pode mudar; este manifesto congela as rotas e a data de consulta, não o conteúdo remoto.

## Recorte da operação

- operação principal: **Criar cobrança imediata com txid**;
- produção: `https://cdpj.partners.bancointer.com.br/pix/v2/cob/{txid}`;
- sandbox apenas como documentação: `https://cdpj-sandbox.partners.uatinter.co/pix/v2/cob/{txid}`;
- nenhuma chamada a qualquer ambiente é permitida.
