# Post-mortem 0009 — autotestes não provaram prontidão E2E

**Data:** 2026-08-13
**Impacto:** candidata declarou `BUILD_CANDIDATE`, mas falhou 5 de 34 testes independentes.

## Esperado

Os 33 testes próprios, 9 mutantes mortos e o smoke de instalação deveriam indicar um
pacote pronto para avaliação independente e, se aprovado, para piloto live.

## Ocorrido

A suíte externa encontrou quatro gaps de produto: taxonomia do aborto, erro por registro
classificado como incerto, `status_processamento` incoerente aceito até o read-back e
desconexão pós-commit sem reconciliação válida. O último pode deixar um pedido gravado e
informar ao agente `INVALID_INPUT`, `run_id=unstarted` e zero writes.

## Causa

O mesmo executor escreveu implementação, oráculos e declaração de prontidão. O mock
próprio não variou suficientemente as formas de retorno/falha de transporte. A skill
tinha regras fortes, mas não IDs nem um gate externo que impedisse autoaprovação.

## O que funcionou

- o red-team corrigiu a bancada antes do freeze;
- nenhuma chamada live ocorreu;
- a candidata removeu o N2 em runtime, reduziu linhas e melhorou sobre a baseline;
- a bancada preservada tornou as falhas reproduzíveis.

## Ações

1. tornar o status de build uma conjunção calculada externamente;
2. ligar cada requisito crítico a teste/checkpoint antes da execução;
3. ampliar fault injection para exceções reais de desconexão e retornos contraditórios;
4. exigir rastreabilidade semântica, não apenas bijeção de marcadores declarados;
5. impedir acesso a credencial live antes de 100% dos gates locais;
6. corrigir a skill em nova versão e testar em nova bancada, sem editar a evidência atual.
