# Achados — Passada 3 (estresse adversarial próprio)

Pré-mortem (Klein): "este workflow falhou em produção — por quê?" + tentativa de quebra contra os modelos.
Cada achado com âncora; resolução aplicada na Passada 4 e refletida no contrato.

## Pré-mortem — os 3 motivos mais prováveis

### ACH-1 — Dedupe às cegas: natural key desconhecida + busca só parcial
**Cenário de falha:** o agente pesquisa `pesquisa=CAN-001`, recebe cod 20 (vazio-significativo), conclui "não existe" e cadastra — mas a duplicidade do Tiny disparava por outro campo (gtin? nome? combinação? — L-INPR-1). Pivot executado → erro 30 per-registro → tarefa "falhou" depois do gate humano. Reverso: busca parcial retorna "CANETA-0012" para "CAN-001" (sem filtro exato — L-PSPR-3) e o agente conclui "já existe" sem pivot.
**Âncoras:** incluir-produto.md:Lacunas L-INPR-1 (crítica); pesquisar-produtos.md:Lacunas L-PSPR-3; incluir-produto.md:errors (ação documentada: "dedupe prévio via produtos.pesquisa.php e/ou obter o id existente").
**Cobertura no contrato:** cadeia de filtros codigo→nome→gtin (S1); ER com gap top1−top2 como eixo independente (nenhum auto-aceite com gap baixo); erro 30 mapeado com `sugestao` estruturada ("executar S1+S2 e devolver o id existente; NÃO reenviar") e `retentar_com.aplicabilidade: needs_confirmation`; saída "já_existia" vira sucesso com id, não falha.
**Resíduo:** se a natural key for uma combinação não coberta pelos 3 filtros, o erro 30 ainda protege — e o workflow converte em entrega do id existente. Coberto operacionalmente; a lacuna segue registrada (W-NATURAL-KEY).

### ACH-2 — Campo obrigatório sem vocab: `origem`
**Cenário de falha:** agente infere "0" (nacional, senso comum de ERP) e cadastra produto com origem fiscal errada — erro SILENCIOSO, sem endpoint de alteração conhecido para corrigir (L-INPR-4). Dado fiscal errado persistido é o pior outcome desta tarefa.
**Âncoras:** incluir-produto.md:Estrutura ("Código conforme Tabela Origem", required sim); incluir-produto.md:Lacunas L-INPR-3 (crítica, tabela-indocumentada, "nem evidência de existência de endpoint"); L-INPR-4.
**Cobertura no contrato:** derivação explicitamente PROIBIDA no slot `origem` (autonomia: "inferir = inventar"); HITL obrigatório com prova de esgotamento (fontes a–e ancoradas); pivot bloqueado sem valor humano; W-ORIGEM no envelope de sucesso.
**Resíduo:** nenhum — é o desenho correto sob a regra-mãe (lacuna se registra, nunca se inventa).

### ACH-3 — Parser de 1 camada perde erro de registro sob status global OK
**Cenário de falha:** batch retorna `status: "OK"` global com `registros[].registro.status: "Erro"` — o 0.8B lê "OK" e declara sucesso sem produto criado. É o modo de falha mais traiçoeiro: sucesso falso.
**Âncoras:** incluir-contato.md:side_effects (documented: exemplo cod 6 com status global "OK" — "validação é POR REGISTRO"); incluir-produto.md:Campos response (`registros[].registro.status/codigo_erro` condicionais).
**Cobertura no contrato:** `parser_2_camadas` obrigatório; transição executando→verificado exige S4 OK **por registro** + read-after-write S5 conferindo campos persistidos (outcome verificável — skill:Saída).
**Resíduo:** L-INPR-16 (id/codigo_erro podem vir string) — parser tolerante int|string declarado (W-TIPOS-RETORNO). Coberto.

## Quebra contra os modelos — varredura adicional

### ACH-4 — Código polissêmico 30 mapeado por endpoint ✔ (sem ação)
cod 30 = duplicidade em produtos.incluir vs "Cliente não encontrado" em pedidos.incluir (GRAFO.md:Arestas 0.5). Contrato já mapeia por (endpoint, código, padrão de mensagem) — `polissemia_cod30`. Verificado presente.

### ACH-5 — Ramo sem saída operacional: duplicata confirmada
Se S1+S2 confirmam que o produto JÁ existe, o workflow não pode executar o pivot (erro 30 garantido). Contrato tem transição `resolvendo → verificado` com `ja_existia: true` — saída operacional existe. Verificado presente.

### ACH-6 — Ramo sem saída: fornecedor não encontrado E humano não quer cadastrar
S3 vazio-significativo + rejeição do sub-pivot → o campo `id_fornecedor` é opcional (incluir-produto.md:Estrutura) → omitir e seguir com W-FORNECEDOR. Contrato cobre ("sem match → sub-pivot ENTRA NA PRÉVIA **ou omitir o campo**"). Verificado presente.

### ACH-7 — Timeout entre S4 enviado e resposta perdida
idempotent: false + natural key desconhecida → retry cego pode duplicar SEM o erro 30 proteger. Contrato: estado `incerto`, busca de conteúdo por blocking-key antes de qualquer reenvio, reenvio máximo 1× → HITL. Verificado presente. Ressalva honesta: se a inclusão persistiu mas a busca de conteúdo falhar por eventualidade (ex.: propagação lenta — não documentada, L-GLOBAL-3 cobre silêncio de comportamento assíncrono? Não — L-INPR-6/L-INC-7 análogo tratam de status por registro; propagação não é documentada), o reenvio único pode gerar duplicata real. Mitigação final: erro 30 se a natural key casar; caso contrário duplicata sem compensação conhecida (L-INPR-4) → registrado como RESÍDUO ACEITO com warning W-IDEMPOTENCIA. Sem evidência nos modelos para fazer melhor.

### ACH-8 — `formato=json` no request vs payload XML serializado
O exemplo serializa XML no parâmetro `produto` (`$produto = '<produtos>...</produtos>'`) e `formato=JSON` só define o RETORNO; aceite de JSON no parâmetro produto não é evidenciado (L-INPR-8). Contrato: W-PAYLOAD-FORMATO manda o CLI serializar XML form-encoded conforme o exemplo. Verificado presente.

### ACH-9 — situacao "A" e tipo "P" inferidos — violam "lacuna nunca se inventa"?
NÃO: ambos têm vocab documentado ([A,I] e [P,S] — incluir-produto.md:Estrutura); o que se infere é a ESCOLHA dentro do enum, com proveniência declarada, indo à prévia como sugestão confirmável pelo humano (skill:Passada 1.1 — "inferido vai à prévia como sugestão com proveniência"). Diferente de `origem`, onde o VOCAB inteiro é lacuna → lá a inferência é proibida. Distinção deliberada e ancorada.

### ACH-10 — Gate humano em passo reversível?
Nenhum: S1–S3 e S5–S6 são reads sem gate; gate único antes do pivot (S4), com sub-pivot S3b dentro da mesma prévia. Conforme skill:Regras inegociáveis.

## Convergência (Passada 4)

Ciclo 1: 10 achados → 7 já cobertos no contrato (verificados por re-leitura integral), 3 com resíduo registrado (ACH-1 parcial, ACH-2 zero, ACH-3 parcial, ACH-7 resíduo aceito declarado). Correções aplicadas neste ciclo:
1. Contagem do checklist passada 2 corrigida (Contatos 11 linhas; disposições W=19/A=13/N=57; fusões 19→17 explicitadas).
2. ACH-7 promovido a resíduo aceito explícito (estava implícito no FSM).

Ciclo 2 (re-leitura integral do contrato após correções): nenhum achado novo com âncora. **Critério de convergência atingido** (loop 2→4 com zero achados novos num ciclo inteiro).

## Pendência estrutural

**verificacao_adversarial: pendente externa** — quem dispara é o orquestrador, nunca o executor (skill:Gate externo). Registrado no contrato (`meta.verificacao_adversarial`).
