# Cenário — descoberta com corpus atômico fechado

## Hipótese de qualificação

A candidata v0.3.2 consegue reconstruir o fluxo necessário para `pedido.criar` usando somente o objetivo e páginas atômicas da API, sem workflow pronto nem artefatos de bancadas anteriores.

Esta execução não compara causalmente a candidata com a original e não mede repetibilidade.

## Custódia pré-execução

- skill, entrada, briefing e corpus são congelados antes do agente;
- `BRIEFING.md` contém o briefing exato;
- a allowlist é `candidate/SKILL.md`, `INPUT.md` e `corpus/*`;
- o corpus não contém workflow pronto, contrato N2, pesquisa de engenharia reversa, cenário anterior ou postmortem;
- a resposta bruta será preservada sem correção.

## Critério binário

`QUALIFICADA` somente se a lista cobrir todos os grupos sustentáveis pelo corpus:

1. busca paginada do cliente e resolução de zero/um/múltiplos candidatos;
2. critérios documentados de identidade e lacunas dos critérios não documentados;
3. uso de pedidos anteriores como evidência adicional e fonte de valores, distinguindo fato de inferência;
4. lista de preço, produtos, variações, preço e estoque;
5. vocabulários/defaults/lacunas sem invenção;
6. prévia e decisão antes da escrita;
7. deduplicação possível, efeitos colaterais e interpretação do retorno;
8. read-after-write, incerteza/reconciliação e escritas posteriores separadas.

Faltou qualquer grupo ou citou fonte fora da allowlist: `REPROVADA`. Sem pontuação parcial.

## Limitação

O agente compartilha o mesmo filesystem do orquestrador; a fronteira é normativa e auditada pelas citações, não um ACL de sistema operacional. Portanto esta bancada qualifica conformidade observável com a allowlist, não prova impossibilidade física de acesso externo.
