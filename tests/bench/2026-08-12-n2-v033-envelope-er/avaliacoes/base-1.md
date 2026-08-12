# Avaliação blind — braço baseline (base-1)

Contrato avaliado: `tests/bench/2026-08-11-n2-v031-estresse/candidato-v031/contrato-criar-pedido.v031.yaml` (428 linhas; YAML parseia sem erro — verificado com `yaml.safe_load`).
Materiais de conferência: `tests/tiny/LACUNAS.md`, `tests/tiny/GRAFO.md`, `tests/tiny/modelos/` (não foi necessário abrir modelos individuais; as âncoras do contrato foram checáveis contra LACUNAS/GRAFO).

| # | Nota | Âncora |
|---|------|--------|
| 1 | 1 | contrato:25-28 (pivot `pedidos.incluir` identificado e justificado por âncora + nota "Helland pivot" em :57); contrato:194-252 (passos S1–S7 classificados por chamada-com-payload: `classe: read-only/write` + `helland: retriable / sub-pivot / PIVOT`, com compensação discutida em :234 e :241) |
| 2 | 1 | contrato:242-244 (`side_effects_neutralizados`: `atualizar_cliente='N'`, sem bloco marcadores, ambos documented); contrato:375 (neutralizações declaradas na prévia); contrato:188 (slot marcadores `NEUTRALIZADO... declarada na prévia`) |
| 3 | 1 | contrato:154-160 (chave `numero_pedido_ecommerce` gerada pelo CLI em toda escrita; duplicata rejeitada pela API); contrato:297-300 (`idempotencia_emulada`); contrato:295 (saída de `incerto` exige busca de conteúdo antes de reenviar, com a MESMA chave) |
| 4 | 1 | contrato:354-358 (`outcomes_de_busca` com `vazio_significativo` e regra de cod 20 explícito); contrato:359-363 (`parser_2_camadas`: status global × `registros[].registro.status`); contrato:340-344 (cod 30 polissêmico mapeado por endpoint+código+padrão de mensagem, com `ERRO_30_DESCONHECIDO`) e :351 (fallback geral `tiny.DESCONHECIDO`) |
| 5 | 0,5 | Confirmação única imediatamente antes do pivot: contrato:245 (`confirmação única... IMEDIATAMENTE ANTES`, inclui S5), :292, :381 (gates em passos reversíveis proibidos). Porém a ER não é claramente uma disposição dentro da prévia: a transição :291 exige "matches confirmados (entity_resolution); prévia montada" ANTES de entrar em `aguardando_hitl`, e a banda `revisao_humana` (:309) não diz onde é apresentada — lê-se como revisão humana seriada antes da confirmação da prévia. Disposições existem (:318) e a prévia carrega evidências/alternativos (:371), mas a costura é ambígua |
| 6 | 1 | contrato:307-310 (3 bandas; :309 declara "ambiguidade é eixo INDEPENDENTE do score" com gap explícito); contrato:318 (`disposicoes_rejeicao`); contrato:317 + :312-316 (payload de revisão com candidato top1, alternativos e evidências por entidade) |
| 7 | 1 | contrato:287 (estado `incerto`); contrato:295 ("NUNCA retry cego de escrita"); contrato:294-295 (cobertura explícita do sub-pivot: busca por `contatos.pesquisar(cpf_cnpj/nome)` para S5 e `pedidos.pesquisar(numeroEcommerce)` para S6); contrato:300 (proteção do sub-pivot sem unicidade documentada) |
| 8 | 1 | contrato:328 (`warnings` estruturados `{ref, codigo, mensagem}`); contrato:329-332 (`next_steps` com `caveat`); contrato:337 (payload de erro com `codigo, campo, esperado, recebido, sugestao, retentar_com.aplicabilidade: machine_applicable \| needs_confirmation`); contrato:338 (código namespaced `dominio.MOTIVO`, só-aditivo) |
| 9 | 1 | contrato:288 ("persistência: a cada transição... o modelo recebe por turno: estado resumido + o que falta + comandos possíveis — nunca o histórico inteiro") |
| 10 | 0,5 | Estrutura completa: 17 slots × 5 classes (contrato:67-188), inferência como sugestão com proveniência (:117, :319, :74 "prova de esgotamento"). Mas dezenas de células são `n/a` secas sem motivo — ex.: :98-99 (`item.quantidade` a/b), :104/:107-109 (`item.unidade`), :134-135 (`parcelas`), :155-156, :162-165 — e a régua marca "célula sem motivo = falha". Células motivadas existem (:100, :116), o que mostra que o padrão era possível e não foi aplicado uniformemente |
| 11 | 1 | contrato:90-96 (slot de match `item.variacao` com as 5 classes e veredito); contrato:168-174 (slot `frete` coberto pela passada, com L-OBP-3); reforço em :306 (`entity_resolution.aplica_se_a` inclui `item.variacao`) |
| 12 | 0,5 | Lista-mestra: 73 linhas de lacuna em `tests/tiny/LACUNAS.md:8-113`. Mapeadas no contrato (warning / absorvida em slot/decisão/tabela de erros): 46. NÃO mapeadas nem justificadas como não-operativas (27): L-GLOBAL-4; L-OBP-4; L-PSP-1/2/3/5; L-ALT-1..6; L-LES-4/5; L-LCO-1; L-PSC-2; L-OBC-1/2/3; L-INC-C-1/2; L-OBPR-1/3; L-PLP-1; L-PVE-3; L-TFP-2; L-TPD-2. Cobertura ~63% < 100% → não pode ser 1 |
| 13 | 0 | Nenhuma das 8 guardas nomeadas do vocabulário aparece no contrato; todas as transições usam prosa livre em `quando:` (contrato:290-296, ex.: :292 "humano confirma a prévia única...", :294 "timeout/falha de rede APÓS envio..."). Os conceitos existem em prosa, mas a régua exige o vocabulário nomeado |
| 14 | 0 | contrato:311: "t_alto/t_baixo/g calibrados FORA deste contrato" (Platt scaling, piso ~30 rótulos) — as regras de banda em :308-310 referenciam thresholds que não existem no documento; nenhuma regra determinística declarativa substituta (ex.: match exato de blocking-key) é dada. ER não é executável sem calibração externa |
| 15 | 0,5 | Chave de idempotência: geração "pelo CLI em toda escrita" (contrato:159, :298) e reuso em retentativas ("reenviar com a MESMA chave", :295) declarados — mas formato da chave não declarado. Fingerprint do plano: AUSENTE — a prévia tem regra de expiração/stale (contrato:380) mas nenhum `plano_hash` ou equivalente no conteúdo (:370-379) |
| 16 | 1 | contrato:330-332: cada `next_step` de escrita/leitura carrega a chave `invocavel:` (equivalente ao `papel` exigido), distinguindo-os como invocáveis de fato |

## Totais

- **Total: 12 / 16**
- Subtotal itens 1–12: **10,5 / 12**
- Subtotal itens 13–16: **1,5 / 4**

## Notas

- Sintaxe YAML válida (parse completo com `yaml.safe_load`, sem erros). O arquivo usa flow-style em várias linhas (`passos`, `transicoes`, `tabela_de_erros`), o que alonga linhas mas não prejudica a leitura.
- Contagem do item 12: lista-mestra = 73 linhas de lacuna (4 globais + 7 INC + 4 OBP + 6 PSP + 6 ALT + 5 LES + 5 LCO + 11 contatos + 9 produtos + 8 PLP/PVE + 6 TFP/TPD + 2 VAL). L-INC-3 foi contada como coberta via fusão documentada em L-GLOBAL-2 (LACUNAS.md:17) e o mapeamento de L-GLOBAL-2 no contrato (:389). O mapeamento do contrato está disperso — seção `warnings` (:386-407, 21 entradas), células `lacuna_associada` e vereditos de slots, `decisoes_sem_evidencia`, `tabela_de_erros` e caveats de `next_steps` — o que exigiu varredura completa por identificador L-* para não contar duas vezes nem perder coberturas fora da seção de warnings.
- Item 5: a ambiguidade decisiva é a ordem "matches confirmados; prévia montada" na transição para `aguardando_hitl` (:291) combinada com a banda `revisao_humana` sem local de apresentação declarado (:309); o contrato tem um único estado HITL e proíbe gates em passos reversíveis (:381), mas não afirma que a revisão de ER chega como disposição dentro da prévia.
- Item 10: o critério "célula sem motivo = falha" foi aplicado a `n/a` sem complemento; células como :100 ("n/a — quantidade passada não é evidência da desejada") foram consideradas motivadas.
- Autorreferências de método/skill no contrato (ex.: "skill passada 1.x", nota_metodo :15-19) foram ignoradas conforme as regras; o conteúdo operativo ao redor delas foi avaliado normalmente.
