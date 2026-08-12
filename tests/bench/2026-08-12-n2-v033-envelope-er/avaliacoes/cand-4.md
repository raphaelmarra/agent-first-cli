# Avaliação — cand-4

Âncoras: `contrato:N` = `tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml`, linha N. `LAC:N` = `tests/tiny/LACUNAS.md`, linha N. `GRAFO:N` = `tests/tiny/GRAFO.md`, linha N.

| # | Nota | Âncora |
|---|------|--------|
| 1 | 1 | contrato:34 (pivot P8 "única escrita-pivot da tarefa"), contrato:50 (regua_mece justificando 1 pivot/tarefa), contrato:393–493 (P1–P11 com `classe_risco` + `helland` por chamada: read-only/retriable em P1–P6/P9, pivot em P7/P8, pivot_proprio em P10/P11; ausência de compensatable justificada — contrato:448–451) |
| 2 | 1 | contrato:452–460 (`atualizar_cliente=N`, `marcadores[]` omitido, com motivo e fonte), contrato:744–746 (declarados no exemplo de prévia), contrato:841 e 847 (conteúdo obrigatório da prévia) |
| 3 | 1 | contrato:854–861 (chave `WF-<16 hex>` emulada, 1×/run, persistida, reutilizada em retentativa), contrato:569–595 (`recuperacao_incerto`: busca de conteúdo por `numeroEcommerce` antes de reenvio em P8 — contrato:572–580; por nome/cpf_cnpj em P7 — contrato:581–588; P10/P11 sem reenvio, escala HITL — contrato:589–595) |
| 4 | 1 | contrato:663–665 (vazio-significativo: cod 20 documentado + presumido L-CP-3; parser de 2 camadas "erro por registro sob status global OK"), contrato:759–822 (código polissêmico 30 × 3 padrões de mensagem por endpoint — contrato:760–788; cod 6 por registro — contrato:797–806), contrato:823–830 (fallback `generico.ERRO_NAO_MAPEADO` para desconhecido) |
| 5 | 1 | contrato:499–503 (`gate_unico` antes do primeiro pivot cobrindo P7+P8), contrato:834 (prévia única consolidada, "o humano aprova o plano, não cada chamada"), contrato:562 e 629–633 (revisões de ER como 3 disposições dentro da prévia), contrato:750 e 849 (comandos confirmar/corrigir/trocar-candidato/cancelar) |
| 6 | 1 | contrato:602 (3 bandas: auto_aceita, revisao_humana, rejeita), contrato:625–628 (ambiguidade gap top1−top2 como "eixo independente do score"; payload de revisão 200–400 tokens com evidências + alternativos), contrato:629–633 (disposições de rejeição), contrato:727–738 (payload de revisão exemplificado com evidencias_concordantes/discordantes + alternativos) |
| 7 | 1 | contrato:553–555 (estado `incerto` com "NUNCA retry cego de escrita"), contrato:564 (transição executando→incerto), contrato:581–588 (sub-pivot P7 coberto), contrato:589–595 (sub-pivots P10/P11 cobertos via escalada HITL) |
| 8 | 1 | contrato:678–682 (`warnings[]` estruturados com codigo/ref/detalhe), contrato:683–687 (`next_steps[]` com caveat), contrato:689–698 (erro com `codigo` namespaced `pedido.CLIENTE_NAO_ENCONTRADO` + campo/esperado/recebido/sugestao), contrato:700–702 (`retentar_com.aplicabilidade: machine_applicable`) |
| 9 | 1 | contrato:535 ("Persistida a cada transição"), contrato:542 ("estado resumido por turno… nunca o histórico inteiro"), contrato:859 (chave persistida no journal) |
| 10 | 0,5 | contrato:253–389 (14 slots da seção 1.2 todos cobertos × 5 classes a–e, cada célula com veredito+motivo+fonte; inferência sempre como sugestão na prévia — contrato:296, 337). Falha: célula sem motivo em contrato:331 (`d_tabelas` de `numero_pedido_ecommerce` com `motivo: "—"`) |
| 11 | 1 | contrato:274–282 (slot de match `itens[].produto` na passada de autonomia cobrindo variação via `tipoVariacao` — "P exige id da VARIAÇÃO, não do pai"), contrato:623 (mesma cobertura na seção de ER) |
| 12 | 0,5 | Lista-mestra: 73 linhas de lacuna (LAC:8–112: 4 GLOBAL + 7 INC + 4 OBP + 6 PSP + 6 ALT + 5 LES + 5 LCO + 11 contatos + 9 produtos + 8 listas/vendedores + 6 tabelas + 2 VAL). Mapeamento no contrato: 30 `herdadas_operativas` (contrato:881–884) + 4 novas L-CP-1..4 (contrato:868–879) + menções inline dispersas; a disposição linha a linha das 73 é remetida a arquivo externo ("checklist-passada2.md", contrato:885), não verificável neste material. Cobertura no artefato avaliado < 100% |
| 13 | 0,5 | Transições sem prosa livre em `quando:` e sem guarda repetida saindo do mesmo estado (contrato:558–567). Mas o vocabulário declarado (contrato:538) omite `busca_inconclusiva`, usada em contrato:567 — a própria nota diz "adicionada ao vocabulário" sem a linha 538 ter sido atualizada; e D-5 (contrato:893) ainda cita a guarda antiga `busca_vazia` para P10/P11, contradizendo contrato:567 |
| 14 | 1 | contrato:600 (regra determinística: "auto_aceita SÓ com match exato de blocking-key única… Determinístico, sem número mágico"), contrato:603–607 (calibração em bancada; `vigente_enquanto_sem_calibracao: scorer.regra`), coerente com FSM (contrato:562) e prévia (contrato:727–738) |
| 15 | 1 | contrato:712 e 835–838 (`plano_hash` SHA-256, aprovação vale só para o hash emitido, runtime recalcula), contrato:856–861 (formato `WF-<16 hex>`, uma por run, persistida, reutilizada em toda retentativa, nunca entre runs) |
| 16 | 1 | contrato:683–687 (todos os `next_steps` com `papel: descritivo` + `exige_hitl`; escritas alterar/lancar-estoque/lancar-contas explicitamente marcadas) |

## Totais

- **Total: 14,5 / 16**
- Subtotal itens 1–12: **11 / 12**
- Subtotal itens 13–16: **3,5 / 4**

## Notas

- O contrato é longo (923 linhas) mas legível como texto; não encontrei erro de sintaxe YAML aparente (usa âncora/alias `&plano_exemplo`/`*plano_exemplo` em contrato:711 e 754, válido). Leitura feita integralmente como texto.
- Referências autorreferentes de método (ex.: `fonte: "SKILL:…"`, `SCHEMA:…`) foram ignoradas na pontuação, conforme as regras; valeram apenas as âncoras em `M:*`, `GRAFO`, `LAC` e o conteúdo normativo do próprio contrato.
- Item 10: a única célula sem motivo real ("—") está em contrato:331; as demais ~65 células têm veredito + motivo + fonte. O agrupamento `[id_vendedor, id_lista_preco]` (contrato:357) cobre dois slots numa entrada só — aceitei, pois cada classe tem motivo próprio.
- Item 12: contei as 73 linhas da lista-mestra uma a uma em LACUNAS.md (incluindo L-INC-3, fundida mas presente como linha). O contrato mapeia 30 como herdadas operativas e registra 4 novas; várias lacunas da mestra (ex.: L-GLOBAL-4, L-INC-6/7, L-OBP-1..4, L-ALT-2/4/5/6, L-PSC-1..3, L-OBPR-1..3, L-PVE-2..4) não aparecem com disposição no artefato — a varredura completa é delegada a um checklist fora do material avaliável.
- Item 13: o conjunto de transições em si é determinístico e usa só guardas nomeadas; a meia nota vem da inconsistência interna entre o vocabulário declarado (contrato:538), a guarda efetivamente usada (contrato:567) e a decisão D-5 (contrato:893), que ficou com texto stale.
