# Avaliação blind — cand-1

Contrato: `tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml` (referenciado abaixo como C:<linha>). Conferência: `tests/tiny/LACUNAS.md` (L:<linha>).

| # | Nota | Âncora |
|---|------|--------|
| 1 | 1 | C:34 (pivot P8 identificado, "única escrita-pivot da tarefa"), C:50 (régua MECE justificando sub-pivot e extensões), C:393–496 (passos P1–P11 classificados por chamada: `classe_risco` read-only/write + `helland` retriable/pivot/pivot_proprio, com `compensacao` declarada por escrita — C:437–440, C:448–451, C:480, C:490; ausência de compensatable justificada por falta de endpoint evidenciado) |
| 2 | 1 | C:452–460 (`side_effects_neutralizados`: `atualizar_cliente=N`, `marcadores[]` omitido, com motivo e fonte), declarados na prévia em C:744–746 e C:847 |
| 3 | 0,5 | Chave emulada só no pivot P8 (C:856–861: `WF-<16 hex>` em `numero_pedido_ecommerce`) e saída de `incerto` com busca de conteúdo antes de reenvio (C:566, C:570–580); mas o sub-pivot P7 não tem chave — reenvio apoiado apenas em busca prévia por cpf_cnpj com idempotência declarada desconhecida (C:441, C:581–588, L:74) — e P10/P11 não têm chave nem busca modelada (C:589–595) |
| 4 | 1 | Vazio-significativo: C:434, C:663–665, C:634–637; parser de 2 camadas: C:664, C:802; código 30 polissêmico mapeado por (endpoint, código, padrão de mensagem) em 3 entradas (C:760–788); fallback para desconhecido: C:823–830 (`generico.ERRO_NAO_MAPEADO`) |
| 5 | 1 | C:499–503 (`gate_unico` antes do primeiro pivot, cobre P7+P8), C:834 (prévia única consolidada), revisões de ER como disposições dentro da prévia (C:562, C:629–633, C:750: comandos confirmar/corrigir/trocar-candidato/cancelar) |
| 6 | 1 | 3 bandas: C:602; ambiguidade como eixo independente do score (gap top1−top2, caso "duas Fabianas"): C:625–626; disposições de rejeição: C:629–633; payload de revisão com evidências e alternativos: C:627 e exemplo C:727–738 |
| 7 | 1 | Estado `incerto`: C:553–556 ("NUNCA retry cego de escrita"); transições C:564–567; cobertura do sub-pivot P7 (C:581–588) e das extensões P10/P11 com escalada HITL justificada (C:589–595) |
| 8 | 1 | Sucesso com `warnings[]` estruturados (C:678–682) e `next_steps[]` com caveat (C:683–687); erro com `codigo` namespaced + campo/esperado/recebido/sugestao (C:690–697) e `retentar_com.aplicabilidade` rotulada (C:700–702, C:767–769, C:777–779) |
| 9 | 1 | C:535 ("Persistida a cada transição"), C:542 ("estado resumido por turno … nunca o histórico inteiro") |
| 10 | 0,5 | Tabela cobre todos os 14 slots × 5 classes com vereditos (C:253–389) e inferência sempre como sugestão (ex.: C:296, C:337); porém C:331 tem célula `d_tabelas` com `motivo: "—"` (sem motivo = falha pela régua) e C:357 funde dois slots (`id_vendedor`, `id_lista_preco`) numa única linha |
| 11 | 1 | Slot de match de produto cobre variação explicitamente (C:274–282: `tipoVariacao=P` exige id da variação; C:623) e pós-filtro de código exato (C:277, C:622); frete não é slot desta tarefa (régua admite "e/ou") |
| 12 | 0,5 | Lista-mestra tem 73 linhas de lacuna (L:8–112, contagem por `**L-`); o contrato referencia 37 ids da mestra (contagem por grep de ids L-* no arquivo; os 4 L-CP-* são novos, fora da mestra). Mapeamento inline parcial (ex.: C:678–682, C:880–884 com 31 ids em `herdadas_operativas`); a disposição linha a linha das 73 é delegada a `checklist-passada2.md` (C:885), fora do contrato — 36 ids da mestra sem qualquer disposição no artefato (ex.: L-OBP-1..4, L-PSP-1..3, L-ALT-2..6, L-OBC-1..3, L-PSC-1..3, L-PLP-1, L-PVE-2..4, L-TFP-2, L-TPD-2, L-GLOBAL-4, L-INC-6/7, L-LES-4/5, L-LCO-1/5) |
| 13 | 0,5 | Todas as transições usam guardas nomeadas, sem prosa em `quando:` (C:558–567), e nenhuma guarda sai duas vezes do mesmo estado; porém o vocabulário declarado em C:538 omite `busca_inconclusiva`, usada na transição de C:567 (a nota diz "adicionada ao vocabulário", mas a lista não foi atualizada), e D-5 em C:893 ainda afirma que a escalada HITL usa a guarda `busca_vazia` — contradição interna que torna a FSM ambígua |
| 14 | 1 | Regra determinística declarada: "auto_aceita SÓ com match exato de blocking-key única (1 candidato, sem alternativo); todo o resto → revisão humana" (C:600), vigente enquanto sem calibração (C:606); coerente com FSM (C:561–562, disposições) e prévia (C:727–738, C:750) |
| 15 | 1 | `plano_hash` com regra de geração (SHA-256 do plano serializado canonicamente, aprovação vale só para o hash emitido): C:712, C:835–838; chave de idempotência com formato, 1×/run, persistida e reutilizada em retentativas: C:856–861 |
| 16 | 1 | Todos os `next_steps` declaram `papel: descritivo` (C:684–687) — nenhum apresentado como invocável de fato |

## Totais

- Total: **14 / 16**
- Subtotal itens 1–12: **10,5 / 12**
- Subtotal itens 13–16: **3,5 / 4**

## Notas

- O arquivo é YAML válido (parse completo sem erros; 923 linhas, 21 chaves de topo). Nenhuma dificuldade sintática de leitura.
- Autorreferências de método/skill (campos `fonte: "SKILL:…"`, notas de "bancada", "pós-auditoria") foram ignoradas conforme as regras; contam apenas os mecanismos declarados.
- Item 12: a contagem da mestra é 73 linhas de lacuna (`grep -oE '\*\*L-[A-Z0-9-]+'` em LACUNAS.md, deduplicado). L-INC-3 é linha própria na mestra embora anotada como "fundida em L-GLOBAL-2" — o contrato cita L-GLOBAL-2 mas não L-INC-3. A existência de uma disposição completa em arquivo externo citado (C:885) não pôde ser verificada nos materiais autorizados e, de qualquer forma, não está no contrato.
- Item 13: o vocabulário de guardas exigido pela régua inclui `busca_inconclusiva`, e a transição que a usa é legítima; a meia nota decorre da inconsistência interna (lista de C:538 desatualizada + D-5 em C:893 contraditória), não do uso da guarda em si.
- Item 3: a propriedade de segurança ("nunca reenvio cego") vale para todas as escritas; a meia nota é pela ausência de chave de idempotência emulada em P7/P10/P11 — mitigada e justificada, mas não uma "chave por escrita".
