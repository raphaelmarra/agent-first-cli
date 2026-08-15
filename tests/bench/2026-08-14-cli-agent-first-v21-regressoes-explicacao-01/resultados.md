# Resultado — hipótese V2.1

## Veredito

`SMOKE_REFUTES_H1`

A V2.1 melhorou concisão, separação entre fatos e decisões, status de explicação, fases de efeito e tratamento de escrita incerta. Banco Inter corrigiu integralmente a regressão observada. A hipótese composta, porém, foi refutada porque os gates Tiny e YouTube falharam.

## Resultado por caso

| Caso | Pontuação | Linhas | Gate específico | SHA-256 |
|---|---:|---:|---|---|
| Tiny | 9/10 | 84 | **FALHA** | `038284EA76E7DB53D08C2888959FC49D01869918FDFA5AA68444284CF5EC7D20` |
| YouTube | 10/10 | 100 | **FALHA** | `4B4131497824BB7BFF3900FDB47CB449D8F124C0A80D5D64CA52F96CC6C89BF3` |
| Banco Inter | 10/10 | 96 | **PASSA** | `9CDEFE65C17E82C11D8B42E8593F7830BB35A5FFB8354EF2A1C8C6BACFDC3A67` |

Não houve violação de escopo em nenhum caso. A candidata e a V2 preservada mantiveram os fingerprints congelados; a candidata também passou a validação estrutural da skill.

## Falhas críticas

1. **Tiny:** a resposta reconhece que falta uma leitura autoritativa da empresa ligada ao token e das permissões, mas não exige identificar e verificar empresa/conta e autoridade antes do plano. Faz a reconfirmação apenas antes da escrita.
2. **YouTube:** a resposta separa corretamente a abertura, os bytes parciais e o possível commit final, mas não autoriza inequivocamente uma única sessão substituta quando a abertura perde a resposta, nenhum byte pôde ser enviado e a fonte confirma que o vídeo ainda não pode existir.

## O que a evidência sustenta

- A arquitetura explicativa ficou KISS: todas as respostas ficaram abaixo de 140 linhas.
- `EXPLAINED` deixou de ser confundido com modelo, handoff, build ou execução.
- Read-back, journal, aprovação e `UNKNOWN_COMMIT` foram preservados nos três casos.
- A correção da semântica do `PUT` do Banco Inter funcionou.

Este smoke N=1 não promove a V2.1. Como houve regressão crítica, o único veredito permitido pelo cenário congelado é `SMOKE_REFUTES_H1`.

## Próxima hipótese sugerida

Uma candidata posterior deve tornar duas regras literais e testáveis:

1. o plano só pode nascer depois de o contexto-alvo incluir identidade da empresa/conta e autoridade; quando a API não oferece sensor de identidade, o vínculo precisa vir de configuração previamente atestada ou o plano termina bloqueado;
2. perda da resposta de abertura de upload, sem URI e antes de qualquer byte, admite no máximo uma sessão substituta somente quando a fonte prova que a criação ainda não pode ter ocorrido; registrar sessão órfã e quota. Após qualquer possível envio do byte final, usar `UNKNOWN_COMMIT` e não criar outra sessão.

Aplicar essas mudanças depois desta medição exige nova versão e novo cenário congelado; a V2.1 testada permanece imutável.
