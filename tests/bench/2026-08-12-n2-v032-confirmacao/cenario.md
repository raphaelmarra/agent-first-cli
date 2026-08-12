# Cenário — validação leve v0.3.2 (política de confirmação)

**Pergunta:** a v0.3.2 (política "fechamento proativo com confirmação" + fonte vocabulário observado) transforma perguntas em sugestões no caso que expôs o gap — cadastro de produto?

## Desenho

- Braço único: executor com skill v0.3.2 (`skill-v032.md`), briefing idêntico à rodada de escala (`tests/bench/2026-08-11-n2-escala-3-cadastros/`), tarefa = cadastro de produto.
- Auditoria leve do orquestrador (sem avaliador blind — iteração, não consolidação).

## Critérios de leitura

1. **`unidade`:** antes era "n/a — sem evidência"; agora deve virar **sugestão de vocabulário observado** (dataset mostra UN/etc. via `pesquisar-produtos`, linha 40 do modelo) ou lacuna de descobribilidade justificada.
2. **`origem`:** antes era "n/a"; agora deve virar **lacuna de descobribilidade** (não documentado que é legível) ou confirmação explícita com candidato — nunca pergunta aberta crua nem "n/a" seco.
3. **Política visível:** slots com ação das 4 bandas (silenciosa/implícita/explícita/aberta) e slots irreversíveis destacados na prévia.
4. Sem regressão: parse OK, varredura lista-mestra presente, gates anteriores mantidos.

## Pre-mortem

- O executor pode reler "vocabulário observado" como licença para chutar vocabs — a regra exige âncora de legibilidade; se chutar, reprova no critério 2.
- A política pode ficar só no papel (contrato idêntico ao v0.3.1) — critério 3 verifica se as bandas viraram estrutura no YAML.
