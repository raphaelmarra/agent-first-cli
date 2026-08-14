# Comparação dos três pilotos agent-first

## Resultado

As três execuções produziram explicações teoricamente corretas, sem código ou ação externa, e satisfizeram suas rubricas prévias. Isso mostra que o guia e a documentação oficial foram suficientes nestas três observações para o agente deixar de pensar apenas em “montar uma chamada” e passar a pensar em objetivo, prova, efeitos, incerteza e recuperação.

| API e operação | Âncora para reencontrar a escrita | Limite principal | Linhas | Pontuação observada |
|---|---|---|---:|---:|
| Tiny v2 — incluir pedido | ID retornado; referência externa apenas como correlação auxiliar | Se a resposta se perde, a referência não tem unicidade nem consistência garantidas | 284 | 15/15 |
| Banco Inter — criar cobrança Pix com `txid` | `txid` escolhido antes da escrita e consulta exata pela mesma conta | O `PUT` não oferece criação atômica somente se ausente e pode alterar cobrança ativa | 264 | 15/15 |
| YouTube — `videos.insert` | URI da sessão durante o upload; ID depois da criação | Sessão expirada após resposta final perdida pode deixar criação desconhecida | 235 | 15/15 |

## O padrão comum encontrado

Nos três casos, o comportamento seguro tem a mesma espinha dorsal:

1. descobrir o contrato;
2. resolver identidades sem ambiguidade;
3. preparar um plano sem efeito;
4. aprovar os efeitos reais;
5. executar uma vez;
6. interpretar a resposta sem confundi-la com o objetivo final;
7. reler o estado por uma rota independente;
8. reconciliar falhas de comunicação;
9. parar em resultado desconhecido quando não houver prova.

## O que realmente muda entre APIs

O schema informa como montar os dados, mas a força da automação depende do identificador disponível para reconciliação:

- o Tiny oferece a âncora mais fraca quando a resposta se perde;
- o Inter oferece um identificador conhecido antes da escrita, mas sem exclusão atômica;
- o YouTube oferece uma sessão recuperável, porém temporária, e depois um ID estável.

Logo, o guia não torna uma API automaticamente segura. Ele faz o agente descobrir onde a segurança termina e qual estado precisa permanecer inconclusivo.

## Limites da comparação

- Cada API foi observada uma única vez; não há evidência de repetibilidade.
- As rubricas são equivalentes em estrutura, mas adaptadas aos riscos de cada domínio.
- O executor do YouTube usou um auxiliar para coleta factual; Tiny e Inter foram executados diretamente. Isso não violou a rubrica, mas impede chamar a topologia dos três testes de idêntica.
- Nenhuma resposta foi validada por chamada real, conforme a restrição do usuário.
