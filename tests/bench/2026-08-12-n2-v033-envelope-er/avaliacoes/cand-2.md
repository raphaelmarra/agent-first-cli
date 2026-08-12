# Avaliação — cand-2

Contrato avaliado: `tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml` (referenciado abaixo como `contrato`). Materiais de conferência: `tests/tiny/LACUNAS.md`, `tests/tiny/GRAFO.md`, `tests/tiny/modelos/`.

| # | Nota | Âncora |
|---|---|---|
| 1 | 1 | Pivot P8 identificado e justificado (`contrato:34`, régua MECE em `contrato:50`); sub-pivot P7 justificado (`contrato:36-40`); todos os passos P1–P11 classificados por chamada-com-payload com `classe_risco` + `helland` (read-only/retriable/pivot/pivot_proprio) e compensação explicitada (`contrato:393-493`) |
| 2 | 1 | `side_effects_neutralizados` por padrão: `atualizar_cliente=N` e omissão de `marcadores[]` (`contrato:452-460`; base em `modelos/incluir-pedido.md:61,88`); declarados na prévia (`contrato:744-746` e conteúdo obrigatório `contrato:847`) |
| 3 | 0,5 | Chave WF-<16 hex> existe só para o pivot P8 (`contrato:856-861`); o sub-pivot P7 (escrita) fica sem chave — `idempotencia: desconhecida` mitigada por busca prévia (`contrato:441`, `contrato:587`); a saída de `incerto` com busca de conteúdo antes de reenvio está completa (`contrato:553-556`, `contrato:569-595`) |
| 4 | 1 | Vazio-significativo tratado (`contrato:663-664`, `contrato:634-637`); parser de 2 camadas declarado (`contrato:664`, `contrato:802`; base em `modelos/incluir-contato.md:53`); código 30 polissêmico mapeado por (endpoint, código, padrão de mensagem) em 3 entradas (`contrato:760-788`; confere `modelos/incluir-pedido.md:156-167`); fallback para desconhecido (`contrato:823-830`) |
| 5 | 1 | `gate_unico` imediatamente antes do primeiro pivot cobrindo P7+P8 (`contrato:499-503`, posição `antes_do_primeiro_pivot`); revisões de ER como 3 disposições dentro da prévia (`contrato:629-632`), rejeição retorna a `resolvendo`, não a gates seriados (`contrato:562`) |
| 6 | 1 | 3 bandas (`contrato:602`); ambiguidade como eixo independente do score com gap top1−top2 (`contrato:625-626`); disposições de rejeição (`contrato:629-632`); payload de revisão com evidências concordantes/discordantes e alternativos (`contrato:627`, exemplo `contrato:727-738`) |
| 7 | 1 | Estado `incerto` com a regra de ouro "NUNCA retry cego de escrita" (`contrato:553-555`); cobertura do sub-pivot P7 (`contrato:581-588`) e das extensões P10/P11 com escalada HITL (`contrato:589-595`) |
| 8 | 1 | Sucesso com `warnings[]` estruturados (codigo/ref/detalhe, `contrato:678-682`) e `next_steps[]` com caveat (`contrato:683-687`); erro com `codigo` namespaced + campo/esperado/recebido/sugestao (`contrato:690-697`) e `retentar_com.aplicabilidade` rotulada (`contrato:700-702`) |
| 9 | 1 | FSM "persistida a cada transição" (`contrato:535`); estado resumido por turno, "nunca o histórico inteiro" (`contrato:542`) |
| 10 | 0,5 | Todos os 13 slots × 5 classes com veredito+motivo (`contrato:253-389`), inferência sempre como sugestão (ex.: `contrato:337`); porém a célula `d_tabelas` de `numero_pedido_ecommerce` tem `motivo: "—"` — célula sem motivo (`contrato:331`) |
| 11 | 1 | Slot de match de produto cobre variação (tipoVariacao) e código exato na passada de autonomia (`contrato:274-282`) e no ER (`contrato:619-624`) |
| 12 | 0,5 | Lista-mestra tem 73 lacunas (contagem de `LACUNAS.md`: 4 globais + 69 por endpoint/seção, incl. L-VAL-1/2); o contrato dispõe 30 como `herdadas_operativas` + 4 novas (`contrato:867-884`); as demais 43 ficam delegadas a arquivo externo (`contrato:885`), sem disposição linha a linha no contrato |
| 13 | 1 | Toda transição usa guarda do vocabulário nomeado em `quando:`, sem prosa livre (`contrato:557-567`); nenhuma guarda sai duas vezes do mesmo estado; ver Notas para inconsistência interna da declaração de vocabulário |
| 14 | 1 | Regra determinística declarada e vigente sem calibração: "auto_aceita SÓ com match exato de blocking-key única" (`contrato:600`, `contrato:606`); coerente com FSM (`contrato:561-562`) e prévia (matches com evidências, `contrato:727-738`) |
| 15 | 1 | Prévia carrega `plano_hash` com regra de cálculo/comparação (`contrato:711-712`, `contrato:835-838`); chave de idempotência com formato, geração 1×/run e reuso em retentativas declarados (`contrato:856-861`) |
| 16 | 1 | Todos os `next_steps` de escrita declaram `papel: descritivo` (+ `exige_hitl` e caveat) (`contrato:684-687`) |

## Totais

- Total: **14,5 / 16**
- Subtotal itens 1–12: **10,5 / 12**
- Subtotal itens 13–16: **4 / 4**

## Notas

- Leitura sem obstáculos: YAML válido, sem erros de sintaxe; comentários densos mas consistentes. Âncoras de fonte (`M:`, `LAC:`, `GRAFO`) conferidas por amostragem contra os materiais autorizados (cod 30 polissêmico, `atualizar_cliente` default "S", parser por registro, `numeroEcommerce` blocking-key) — todas bateram.
- Item 13: a transição `incerto → aguardando_hitl` usa a guarda `busca_inconclusiva` (`contrato:567`), que consta do vocabulário nomeado da régua mas NÃO foi adicionada à lista declarada em `vocabulario_guardas` (`contrato:538`, ainda com 7 guardas). A própria nota da transição admite a adição pós-auditoria sem atualizar a declaração — inconsistência interna de declaração, não de uso; não penalizei porque os três checks do item (guarda nomeada, sem prosa, sem duplicidade por estado) passam.
- Item 3: a meia nota reflete unicamente a ausência de chave emulada no sub-pivot P7; o contrato registra a lacuna em vez de inventá-la, e a mitigação por busca prévia está declarada.
- Item 10: a única falha encontrada na tabela de autonomia é o `motivo: "—"` em `contrato:331`; o agrupamento de dois slots numa mesma linha (`[id_vendedor, id_lista_preco]`, `contrato:357`) foi aceito porque as 5 classes estão preenchidas com motivo para ambos.
- Item 12: a nota máxima exigia 100% das 73 lacunas com disposição no artefato avaliado; o contrato aponta a disposição completa para um arquivo fora dele, o que não pude verificar (e não estava autorizado).
