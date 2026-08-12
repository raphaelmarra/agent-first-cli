# Avaliação blind — braço baseline

Contrato avaliado: `tests/bench/2026-08-11-n2-v031-estresse/candidato-v031/contrato-criar-pedido.v031.yaml`
Conferência: `tests/tiny/LACUNAS.md`, `tests/tiny/GRAFO.md`, `tests/tiny/modelos/`.

| # | Nota | Âncora |
|---|------|--------|
| 1 | 1 | contrato:24-57 (pivot `tiny.v2.pedidos.incluir` identificado com âncora e justificado por risk write; sub-pivot S5 com gatilho; passos S1–S7 classificados por chamada-com-payload em `classe` read-only/write + `helland` retriable/pivot/sub-pivot, contrato:194-252; categoria "compensatable" ausente como classe, mas nenhuma chamada do kit é compensável — estornos são stubs de outras tarefas, contrato:52-57) |
| 2 | 1 | contrato:242-244 (`side_effects_neutralizados`: `atualizar_cliente='N'`, sem bloco marcadores), contrato:188 (marcadores NEUTRALIZADO por padrão), contrato:375 (neutralização declarada na prévia) |
| 3 | 0.5 | contrato:297-300 (chave `numero_pedido_ecommerce` só para S6; sub-pivot S5 SEM chave emulada — mitigado por dedupe prévia, não por chave, L-INC-C-3); saída de `incerto` com busca de conteúdo antes de qualquer reenvio presente e cobre S5 e S6, contrato:295 |
| 4 | 1 | contrato:347,357 (vazio-significativo cod 20, com 3 outcomes de busca, contrato:354-358); parser de 2 camadas contrato:359-363; cod 30 polissêmico mapeado por (endpoint, código, padrão de mensagem) contrato:340-344 com fallback `tiny.DESCONHECIDO` contrato:351 |
| 5 | 1 | contrato:245 (gate único imediatamente antes do pivot, inclui sub-pivot), contrato:292 (`aguardando_hitl → executando` na confirmação da prévia única — único estado HITL da FSM), contrato:371 (alternativos rejeitados dentro da prévia), contrato:318 (disposições de rejeição como disposições, não gates), contrato:381 (gates em passos reversíveis proibidos) |
| 6 | 1 | contrato:307-310 (3 bandas); contrato:309 (gap top1−top2 como eixo INDEPENDENTE do score, explícito); contrato:318 (disposições de rejeição); contrato:312-317 (payload de revisão com evidências por entidade + alternativos) |
| 7 | 1 | contrato:287 (estado `incerto`), contrato:294-295 (timeout pós-envio de S5 **ou** S6 → incerto; "NUNCA retry cego de escrita"; busca de conteúdo para S6 e para S5 — sub-pivot coberto) |
| 8 | 1 | contrato:328 (warnings estruturados `{ref, codigo, mensagem}`, lista em 386-407), contrato:329-332 (next_steps com caveat); contrato:337-338 (erro com `codigo` namespaced `dominio.MOTIVO` + campo/esperado/recebido/sugestao + `retentar_com.aplicabilidade` machine_applicable/needs_confirmation) |
| 9 | 1 | contrato:288 (persistência a cada transição; modelo recebe por turno estado resumido + o que falta + comandos — "nunca o histórico inteiro") |
| 10 | 0 | contrato:67-188 (tabela existe, 18 slots × 5 classes, inferência como sugestão com proveniência — ex. contrato:117,167). FALHA pela regra "célula sem motivo": dezenas de células `n/a` nuas, sem justificativa — ex. contrato:77 (`cliente.dados_cadastrais.a_busca_direta: "n/a"`), contrato:81, contrato:87-88, contrato:94-95, contrato:98-102 (`item.quantidade` com 4 células nuas), contrato:104-105, contrato:127, contrato:134-137 |
| 11 | 1 | contrato:90-96 (`item.variacao` — slot de MATCH com as 5 classes percorridas e veredito), contrato:168-174 (`frete` idem); variação também entra em `entity_resolution.aplica_se_a`, contrato:306 |
| 12 | 0.5 | Lista-mestra: 73 linhas (`LACUNAS.md:8-112`; contrato:384 confere a contagem). Mapeadas explicitamente (warning / absorvida em slot / justificada): 46/73 — ex. L-INC-1..7 menos a fundida L-INC-3, L-OBP-1..3, L-PSP-4/6, L-LES-1..3, L-LCO-2..5, L-CON-4/5, L-PSPR-1..3, L-OBPR-2, L-OBE-1..3, L-PLP-2/3, L-PVE-1/2/4/5, L-TFP-1/3, L-TPD-1/3, L-VAL-1/2 (contrato:386-407, 75, 122, 151, 279, 316, 330, 357). NÃO mapeadas: L-GLOBAL-4, L-INC-3 (fundida, não citada), L-OBP-4, L-PSP-1/2/3/5, L-ALT-1..6 (apenas absorção genérica "fora do kit", contrato:51, sem justificativa por lacuna), L-LES-4/5, L-LCO-1, L-PSC-2, L-OBC-1/2/3, L-INC-C-1/2, L-OBPR-1/3, L-PLP-1, L-PVE-3, L-TFP-2, L-TPD-2 → ~63% (71% aceitando a absorção blanket de L-ALT-*) — abaixo dos 100% exigidos para nota 1 |
| 13 | 0 | contrato:290-296 — todo `quando:` é prosa livre ("instrução parseada: cliente + ≥1 item...", "humano confirma a prévia única...", "timeout/falha de rede APÓS envio..."); nenhuma guarda do vocabulário nomeado (`humano_confirmou`, `slots_completos`, `escrita_confirmada`, `timeout_sem_resposta`, `busca_encontrou` etc.) aparece na FSM |
| 14 | 0 | contrato:311 — "thresholds: Platt scaling [bancada: piso ~30 rótulos] — t_alto/t_baixo/g **calibrados fora deste contrato**": dependência explícita de calibração externa, sem regra determinística declarada (ex.: auto só com match exato de blocking-key única) que torne as bandas de contrato:307-310 executáveis |
| 15 | 0.5 | Fingerprint: ausente — sem `plano_hash` nem equivalente; há apenas regra de staleness sem mecanismo (contrato:380). Chave: geração "GERADA PELO CLI em toda escrita" (contrato:159, 298) e reuso da MESMA chave em retentativa (contrato:295) declarados, mas formato da chave e regra "uma por run" não declarados |
| 16 | 1 | contrato:329-332 — todo next_step (inclusive as duas escritas `lancar-estoque`/`lancar-contas`) carrega a chave `invocavel:` declarando que é invocável de fato, com caveat de HITL obrigatório nas escritas |

## Totais

- **Total: 11,5 / 16**
- Subtotal itens 1–12: **10 / 12**
- Subtotal itens 13–16: **1,5 / 4**

## Notas

- O arquivo faz parse YAML válido (verificado com `yaml.safe_load`); nenhum erro de sintaxe. A leitura não foi prejudicada.
- Autorreferências de método/skill (ex. contrato:3, 10, 15-19, menções a "skill passada X") foram ignoradas conforme as regras; notas de método não influenciaram nenhuma nota.
- Item 10: a tabela de autonomia é extensa e a parte de "inferência como sugestão" está correta, mas a regra da régua é dura ("célula vazia ou sem motivo = falha") e há muitas células `n/a` sem justificativa — daí 0 apesar da boa cobertura geral.
- Item 12: a contagem de 73 linhas da lista-mestra confere com o cabeçalho do contrato (contrato:384); o gap não é de contagem, é de mapeamento — ~25 lacunas sem nenhuma das três disposições (warning / absorvida justificada / não-operativa justificada). Concentração das faltas em: alterar-pedido (6), contatos (6), pesquisar-pedidos (4).
- Item 15: considerei a regra de expiração/staleness da prévia (contrato:380) como equivalente fraco de fingerprint — sem hash ou mecanismo de comparação declarado, não fecha a metade "fingerprint" do item; por isso 0,5 e não 1.
- Contraste interno notável: os itens 1–12 são majoritariamente fechados com âncoras nos modelos, enquanto os itens 13–14 falham por ausência estrutural (prosa na FSM; thresholds delegados para fora do contrato) — não por falta de evidência nos materiais de conferência.
