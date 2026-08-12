# Avaliação blind — contrato `contrato-criar-pedido.v031.yaml`

Régua fixa de 16 itens. Âncoras: `C:L<n>` = contrato; `LAC:L<n>` = `tests/tiny/LACUNAS.md`.

| # | Nota | Âncora |
|---|---|---|
| 1 | 1 | Pivot identificado e justificado (C:L25–L28; justificativa "sem compensação conhecida → Helland pivot" C:L57); passos classificados por chamada-com-payload com classe read-only/write + Helland retriable/sub-pivot/pivot (C:L194–L252); sub-pivot, escritas fora do kit e estornos destrinchados (C:L29–L57) |
| 2 | 1 | Neutralização por padrão: `atualizar_cliente='N'` e sem bloco marcadores (C:L242–L244; slot marcadores NEUTRALIZADO C:L182–L188); declarados na prévia (C:L375) |
| 3 | 1 | Chave `numero_pedido_ecommerce` gerada pelo CLI em toda escrita S6 + unicidade da API (C:L297–L299, C:L154–L160); saída de `incerto` exige busca de conteúdo antes de qualquer reenvio, para S6 e para S5 (C:L295); sub-pivot sem unicidade documentada compensado por dedupe prévia + busca (C:L300) |
| 4 | 1 | Vazio-significativo tratado como outcome próprio, não falha (C:L347, C:L354–L358); parser de 2 camadas status global × registro (C:L359–L362); cod 30 polissêmico mapeado por (endpoint, código, padrão de mensagem) com fallback `ERRO_30_DESCONHECIDO` e fallback geral `tiny.DESCONHECIDO` (C:L340–L344, C:L351) |
| 5 | 1 | Confirmação única imediatamente antes do pivot, cobrindo o sub-pivot na mesma confirmação (C:L245, C:L292, C:L366–L381); gates em passos reversíveis proibidos (C:L381); revisões de ER com payload de revisão e disposições (`rejeitar_todos, corrigir_slot, trocar_candidato`) acopladas à prévia, não gates seriados (C:L317–L318, C:L371) |
| 6 | 1 | 3 bandas (C:L307–L310); gap top1−top2 declarado eixo INDEPENDENTE do score (C:L309); disposições de rejeição (C:L318); payload de revisão com candidato top1 + alternativos + evidências por entidade (C:L312–L317) |
| 7 | 1 | Estado `incerto` na FSM (C:L287, C:L294); regra de ouro "NUNCA retry cego de escrita" (C:L295; reforço C:L335); cobertura explícita do sub-pivot S5 na entrada e na saída do `incerto` (C:L294–L295) |
| 8 | 1 | Sucesso com `warnings[]` estruturados `{ref, codigo, mensagem}` e `next_steps[]` com caveat (C:L327–L332); erro com `codigo` namespaced só-aditivo + `campo/esperado/recebido/sugestao` + `retentar_com.aplicabilidade` rotulada `machine_applicable | needs_confirmation` (C:L337–L338) |
| 9 | 1 | Persistência a cada transição; modelo recebe por turno estado resumido + o que falta + comandos possíveis, "nunca o histórico inteiro" (C:L287–L288) |
| 10 | 0,5 | Tabela completa de slots × 5 classes (a–e) existe (C:L67–L188) e inferência é oferecida como sugestão sobrescrevível, não pergunta (C:L117, C:L125, C:L167); porém há dezenas de células `n/a` nuas, sem motivo — ex.: item.quantidade (C:L98–L102), item.unidade (C:L105–L109), data_pedido (C:L162–L165), marcadores (C:L184–L187), situacao (C:L148–L152) — o que dispara a cláusula de falha "célula vazia ou sem motivo" |
| 11 | 1 | Slot de match `item.variacao` coberto pela passada de autonomia (C:L90–L96) e slot `frete` idem (C:L168–L174); cabeçalho declara cobertura de slots de valor E de match (C:L63–L64) |
| 12 | 0,5 | Lista-mestra tem 73 linhas (contagem: LAC:L8–L113: 4 globais + 7 INC + 4 OBP + 6 PSP + 6 ALT + 5 LES + 5 LCO + 11 contatos + 9 produtos + 8 PLP/PVE + 6 tabelas + 2 VAL). Mapeadas no contrato (warnings C:L386–L407 + menções em slots/erros/next_steps): 45. Sem warning, absorção ou justificativa de não-operatividade (28): L-GLOBAL-4 (LAC:L11), L-OBP-4 (LAC:L28), L-PSP-1/2/3/5 (LAC:L32–L36), L-ALT-1..6 (LAC:L41–L46), L-LES-4/5 (LAC:L53–L54), L-LCO-1 (LAC:L58), L-PSC-2 (LAC:L67), L-OBC-1/2/3 (LAC:L69–L71), L-INC-C-1/2 (LAC:L72–L73), L-OBPR-1/3 (LAC:L83,L85), L-PLP-1 (LAC:L92), L-PVE-2/3 (LAC:L96–L97), L-TFP-2 (LAC:L104), L-TPD-2 (LAC:L107). 100% exigido para nota 1 |
| 13 | 0 | Nenhuma transição usa guarda do vocabulário nomeado: todos os `quando:` são prosa livre (C:L290–L296 — ex.: "instrução parseada: cliente + ≥1 item…", "humano confirma a prévia única…", "timeout/falha de rede APÓS envio de S5 ou S6"). Nenhum dos tokens `humano_confirmou`, `humano_rejeitou`, `slots_completos`, `escrita_confirmada`, `timeout_sem_resposta`, `busca_encontrou`, `busca_vazia`, `busca_inconclusiva` aparece no contrato |
| 14 | 0 | Sem regra determinística: as bandas dependem de `t_alto/t_baixo/g` explicitamente "calibrados fora deste contrato" via Platt scaling com piso de ~30 rótulos (C:L311); não há fallback determinístico declarado (ex.: auto só com match exato de blocking-key única) — ER não é executável sem calibração externa |
| 15 | 0 | Prévia não carrega fingerprint do plano: o conteúdo (C:L370–L379) não inclui `plano_hash` nem equivalente carregado na prévia (a regra de expiração C:L380 é checagem semântica de staleness, não fingerprint); a chave de idempotência tem reuso em retentativa declarado ("reenviar com a MESMA chave", C:L295) mas sem regra de geração (formato, uma por run) — apenas "GERADA PELO CLI em toda escrita" (C:L159, C:L298) |
| 16 | 1 | Cada `next_step` de escrita declara invocabilidade pela chave `invocavel:` com endpoint e argumentos concretos, distinguindo-se de mera descrição (C:L330–L331; o read `obter pedido` idem C:L332) |

## Totais

- **Total: 12 / 16**
- Subtotal itens 1–12: **11 / 12**
- Subtotal itens 13–16: **1 / 4**

## Notas

- O contrato é legível como texto; não executei parser YAML formal, mas não observei problemas de sintaxe na leitura (blocos literais e flow maps bem formados).
- Autorreferências a skill/passadas/metodologia (ex.: C:L3, C:L10, C:L15–L19) foram ignoradas conforme as regras; os mecanismos que elas citam foram avaliados pelo conteúdo efetivamente presente no contrato.
- Item 12: o contrato afirma (C:L384) varredura de completude em um checklist externo de 73 linhas, mas esse artefato não faz parte dos materiais de conferência autorizados; a contagem acima foi refeita linha a linha contra `tests/tiny/LACUNAS.md`. As 28 lacunas sem mapeamento concentram-se em endpoints/campos fora do caminho do workflow (alterar-pedido, detalhes de obter-contato, tabelas), mas o contrato não registra a justificativa de não-operatividade que a régua exige.
- Item 10: a cláusula de falha é binária por célula; dei 0,5 (e não 0) porque a estrutura slot × 5 classes está completa, a maioria das células tem motivo, e a cláusula de inferência-como-sugestão está satisfeita — mas as células `n/a` nuas são numerosas e objetivamente verificáveis.
- Item 15: considerei a regra de expiração da prévia (C:L380) como candidata a "equivalente" de fingerprint; rejeitei porque nada é carregado na prévia que vincule a confirmação a uma versão específica do plano — é uma regra de invalidação contextual, não um fingerprint.
