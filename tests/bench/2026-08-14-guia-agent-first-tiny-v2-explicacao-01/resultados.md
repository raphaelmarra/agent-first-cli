# Resultado do piloto — Tiny API v2 / Incluir Pedido

## Resultado principal

O piloto funcionou no objetivo técnico. Ao receber o guia agent-first, o catálogo completo navegável da API v2 e o corpus oficial pertinente, um subagente novo produziu uma explicação de malha fechada para **Incluir Pedido** sem implementar, criar código ou executar a API.

A execução satisfez os 15 critérios congelados. O achado central do subagente foi proporcional à documentação: o endpoint pode ser tratado de forma agent-first apenas em um subconjunto controlado, com planejamento, aprovação, releitura por ID e reconciliação; a documentação pública não basta para autonomia total.

## O que deu certo

- O subagente não confundiu schema válido com pedido cadastrado corretamente.
- Identificou o contrato mínimo real da inclusão.
- Resolveu cliente, produto e vocabulários auxiliares antes da escrita.
- Destacou defaults e efeitos laterais perigosos.
- Interpretou o retorno em nível global e por registro.
- Exigiu confirmação independente com `Obter Pedido`.
- Preservou `UNKNOWN_COMMIT` após timeout e rejeitou reenvio cego.
- Tratou ausência de idempotência, unicidade, consistência e permissões como lacunas, não como garantias.

## O que não ficou KISS

A resposta original tem 284 linhas. Ela é útil como análise técnica completa, mas não como explicação curta para consumo rápido. A próxima variante do teste deve congelar também um orçamento de extensão. Essa observação não altera a rubrica desta execução porque o limite não havia sido definido antes.

## Interpretação correta

**Observação desta execução:** 15/15, sem violação de escopo.

**Não demonstrado:** repetibilidade, confiabilidade geral, comportamento diante de documentação incompleta ou resistência a instruções adversariais.

## Evidências

- Cenário e rubrica: `cenario.md`.
- Briefing entregue ao subagente: `BRIEFING.md`.
- Corpus congelado: `corpus-manifest.md`.
- Resposta original: `runs/1/resposta-subagente.md`.
- Avaliação item a item: `runs/1/avaliacao.md`.
