# Avaliação blind — braço candidato

Contrato avaliado: `tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml` (923 linhas; YAML parseia sem erro — verificado com `yaml.safe_load`).
Materiais de conferência: `tests/tiny/LACUNAS.md`, `tests/tiny/GRAFO.md`, `tests/tiny/modelos/`.
Âncoras no formato `contrato:<linha>` ou `<material>:<linha>`.

| # | Nota | Âncora |
|---|------|--------|
| 1 | 1 | Pivot P8 identificado e justificado como única escrita-pivot (`contrato:34`), sub-pivot P7 justificado pelo erro 30 documentado (`contrato:36-40`), régua MECE declarada (`contrato:50`); todos os 11 passos classificados por chamada-com-payload com `classe_risco` + `helland` (read-only/retriable/pivot/pivot_proprio) em `contrato:393-493`; "compensatable" não aplicado a nenhum passo, com ausência de compensação justificada caso a caso (`contrato:437-440`, `contrato:448-451`) |
| 2 | 1 | `atualizar_cliente=N` e omissão de `marcadores[]` com motivo e fonte (`contrato:452-460`); declarados na prévia (`contrato:744-746`) e no conteúdo obrigatório da prévia (`contrato:841`, `contrato:847`) |
| 3 | 0,5 | Chave emulada `WF-<16 hex>` declarada para P8 (`contrato:856-861`) e saída de `incerto` com busca de conteúdo antes de reenvio para P8, P7 e P10/P11 (`contrato:570-595`); porém nem toda escrita tem chave: P7 (sub-pivot) fica sem chave, só com mitigação por busca prévia de cpf_cnpj (`contrato:441`, `contrato:587`), e P10/P11 sem emulação alguma (`contrato:481`, `contrato:491`) |
| 4 | 1 | Vazio-significativo (cod 20) tratado com extensão presumida registrada (`contrato:663-665`, `contrato:874-876`); parser de 2 camadas explícito (`contrato:664`, `contrato:802`); cod 30 polissêmico resolvido por (endpoint, código, padrão de mensagem) em 3 entradas (`contrato:760-788`); fallback para desconhecido `generico.ERRO_NAO_MAPEADO` (`contrato:823-830`) |
| 5 | 1 | `gate_unico` `antes_do_primeiro_pivot` cobrindo P7+P8 numa só prévia (`contrato:500-503`, `contrato:834`); revisões de ER como 3 disposições (`rejeitar_todos`/`corrigir_slot`/`trocar_candidato`) dentro da prévia (`contrato:629-632`, `contrato:750`) e na transição `humano_rejeitou` (`contrato:562`), não como gates seriados |
| 6 | 1 | 3 bandas `[auto_aceita, revisao_humana, rejeita]` (`contrato:602`); ambiguidade como eixo independente do score com gap top1−top2 (`contrato:625-626`); disposições de rejeição (`contrato:629-632`); payload de revisão 200–400 tokens com evidências concordantes/discordantes e alternativos (`contrato:627`, exemplo em `contrato:727-738`) |
| 7 | 1 | Estado `incerto` definido com a regra de ouro "NUNCA retry cego de escrita" (`contrato:553-555`); sub-pivot P7 coberto com busca de conteúdo própria (`contrato:581-588`); extensões P10/P11 cobertas com escalonamento HITL justificado (`contrato:589-595`) |
| 8 | 1 | Sucesso com 4 `warnings[]` estruturados (codigo/ref/detalhe) (`contrato:678-682`) e `next_steps[]` com caveat (`contrato:683-687`); erro com `codigo` namespaced `pedido.CLIENTE_NAO_ENCONTRADO` + `campo`/`esperado`/`recebido`/`sugestao` (`contrato:690-697`) + `retentar_com.aplicabilidade` rotulada (`contrato:700-702`) |
| 9 | 1 | "Persistida a cada transição" declarado no cabeçalho da FSM (`contrato:535`); estado `coletando` com resumo por turno, "nunca o histórico inteiro" (`contrato:541-542`) |
| 10 | 0,5 | Passada cobre os 13 slots × 5 classes com veredito+motivo+fonte por célula (`contrato:253-389`) e inferência oferecida como sugestão/confirmação na prévia, nunca pergunta (`contrato:121`, `contrato:337`); porém `id_vendedor` e `id_lista_preco` estão fundidos numa única linha (`contrato:357`) e a célula `d_tabelas` de `numero_pedido_ecommerce` tem motivo "—" (sem motivo) (`contrato:331`) |
| 11 | 1 | Slot de match de variação de produto coberto na passada de autonomia (`contrato:274-282`: tipoVariacao=P exige id da variação) e reforçado no ER (`contrato:623`); pós-filtro de código exato como mitigação de falso match (`contrato:277`, `contrato:622`) |
| 12 | 0,5 | Lista-mestra contada: 73 lacunas (`LACUNAS.md:8-112`), coerente com a contagem declarada (`contrato:885`); mapeadas no contrato: 30 `herdadas_operativas` (`contrato:881-884`) + 4 novas L-CP que absorvem ~6 mestras (`contrato:868-879`) + citações em warnings/next_steps (`contrato:679-687`); as ~35 restantes (L-OBP-*, L-ALT-*, L-PSC/OBC-*, L-OBPR-*, L-INC-3/6/7, L-GLOBAL-4 etc.) ficam sem disposição no contrato — remetidas a `checklist-passada2.md` (`contrato:885`), arquivo fora dos materiais autorizados e não verificável aqui |
| 13 | 1 | Vocabulário nomeado declarado (`contrato:538`); as 10 transições usam apenas guardas nomeadas do vocabulário (`humano_confirmou`, `humano_rejeitou`, `slots_completos`, `escrita_confirmada`, `timeout_sem_resposta`, `busca_encontrou`, `busca_vazia`, `busca_inconclusiva`), sem prosa em `quando:` (prosa confinada a `nota:`) (`contrato:557-567`); nenhuma guarda sai duas vezes do mesmo estado |
| 14 | 1 | Regra determinística declarada: "auto_aceita SÓ com match exato de blocking-key única (1 candidato, sem alternativo); todo o resto → revisão humana" (`contrato:600`), explícita como vigente enquanto sem calibração (`contrato:606`); coerente com o desempate por situacao e pós-filtro exato no ER (`contrato:615`, `contrato:622`), com a FSM (revisão vai à prévia única, `contrato:561-562`) e com a prévia (matches com evidências e alternativos, `contrato:727-738`) |
| 15 | 1 | `plano_hash` na prévia (`contrato:712`) com regra de geração/validação declarada (SHA-256 canônico, runtime recalcula) (`contrato:836-838`); chave de idempotência com formato, geração 1×/run, persistida e reutilizada em toda retentativa do run (`contrato:856-859`) e presente na prévia (`contrato:749`) |
| 16 | 1 | Todos os `next_steps` de escrita (`alterar-pedido`, `lancar-estoque`, `lancar-contas`) trazem `papel: descritivo` + `exige_hitl` + caveat (`contrato:684-687`) |

## Totais

- **Total: 13,5 / 16**
- Subtotal itens 1–12: **9,5 / 12**
- Subtotal itens 13–16: **4 / 4**

## Notas

- Sintaxe YAML válida (parse com `yaml.safe_load` sem erro); leitura integral sem obstáculos.
- Inconsistência interna na FSM (não capturada pela letra do item 13): a guarda `busca_inconclusiva` é usada na transição `contrato:567` e descrita como "adicionada ao vocabulário pós-auditoria", mas a lista `vocabulario_guardas` em `contrato:538` não foi atualizada; e a decisão D-5 (`contrato:893`) ainda diz que o escalonamento usa a guarda `busca_vazia` — referência defasada em relação à FSM.
- Item 12: a régua exige 100% das 73 lacunas com disposição no artefato avaliado; o contrato mapeia ~36 e delega a varredura linha a linha a um checklist externo não autorizado para leitura, logo impossível confirmar completude — nota 0,5.
- Item 3: a saída de `incerto` está completa para todos os pivots, mas a emulação por chave existe apenas para o pivot principal; sub-pivot e extensões dependem de mitigações (busca prévia / HITL) com lacuna registrada.
- O contrato declara verificação adversarial como "pendente externa" (`contrato:923`) — fora do escopo desta régua.
