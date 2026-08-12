# Achados — Passada 3 (estresse adversarial) + Passada 4 (coerência)

Contrato atacado: `contrato-criar-pedido.v031.yaml`. Método: pré-mortem (Klein) + tentativa de quebra contra os 16 modelos + GRAFO + LACUNAS.

## Pré-mortem — "este workflow falhou em produção; por quê?"

### PM-1 (mais provável): cod 30 polissêmico mal mapeado → ação errada com efeito real

Cenário: o pivot retorna cod 30 "Produto PROD-001 sem estoque disponível" e o classificador, lendo só o código numérico, segue a ação de outro cod 30 — "pesquisar/incluir contato" (incluir-pedido.md:errors documenta TRÊS condições distintas sob cod 30). Resultado: sub-pivot S5 cadastra um contato desnecessário (escrita real, idempotência desconhecida — L-INC-C-3) e o pedido continua sem estoque.

**Cobertura no contrato:** tabela_de_erros mapeia por (endpoint, código, **padrão de mensagem**) — os 3 padrões documentados têm regex própria; mensagem fora dos padrões cai em `tiny.PEDIDO.ERRO_30_DESCONHECIDO` → `needs_confirmation` → HITL com a mensagem crua. Âncora: incluir-pedido.md:errors (3 entradas cod 30 com mensagens distintas); L-GLOBAL-1 (tabela completa fora do escopo → fallback obrigatório).

**Status: COBERTO.**

### PM-2: timeout após o POST do pivot + retry cego → pedido duplicado

Cenário: rede cai depois do envio de `pedido.incluir`. Idempotência formal não declarada (L-INC-5). Um retry automático criaria pedido em dobro — e não há estorno/cancelamento de pedido evidenciado no escopo (escopo.estornos: só stubs de estoque/contas).

**Cobertura no contrato:** estado `incerto` da FSM proíbe retry cego; a saída é busca de conteúdo por `numeroEcommerce` (blocking-key documented — pesquisar-pedidos.md:Parâmetros) e o reenvio, quando legítimo, usa a MESMA chave gerada pelo CLI — a rejeição de duplicata é documented (incluir-pedido.md:errors). Mesmo mecanismo para S5 via contatos.pesquisar (proteção mais fraca: L-INC-C-3, registrada em W-SUBPIVOT).

**Status: COBERTO** (dentro do limite estático — L-VAL-2: só execução real confirma).

### PM-3: falso match de produto por busca parcial → item errado no pedido

Cenário: usuário diz "SKU X"; `produtos.pesquisar pesquisa="X"` faz busca parcial (pesquisar-produtos.md:Parâmetros, "ou parte") e não há filtro de código exato (L-PSPR-3); "X" casa substring de "X-100", "AX", etc. Se a casa nome E código com a mesma string também é aberto (L-PSPR-1). Pedido criado com o produto errado — pivot sem compensação.

**Cobertura no contrato:** pós-filtro local por código exato (D1, marcada sem evidência); ER com gap top1−top2 como eixo independente ("duas Fabianas"); prévia exibe codigo/gtin/tipoVariacao do candidato antes do pivot (payload 200–400 tokens). Âncoras: pesquisar-produtos.md:Lacunas; skill passada 1.5.

**Status: COBERTO com decisão sem evidência registrada (D1).**

## Ataques contra os modelos (erro não mapeado? código polissêmico? ramo sem saída?)

### A1 — Ramo sem saída: vendedor/listas/pedidos-pesquisa com zero resultados de formato indocumentado

Se `vendedores.pesquisar` ou `listas-precos.pesquisar` retorna "sem resultados" num formato não documentado (L-PVE-5, L-PLP-3) e o parser assumisse lista vazia, o workflow seguiria como "não encontrado" sem certeza. **Resolução (já no contrato):** regra outcomes_de_busca — só cod 20 explícito é vazio-significativo; qualquer outro formato é erro (`tiny.DESCONHECIDO`) → HITL. Vendedor/lista são opcionais: falha omite o campo com W-VENDEDOR-BUSCA, sem bloquear o pivot. **Status: COBERTO.**

### A2 — Saída de `incerto` depende de pesquisar-pedidos, cujo erro/vazio é indocumentado

A FSM usa `pedidos.pesquisar numeroEcommerce=...` para decidir reenvio — mas zero resultados desse endpoint não tem formato documentado (L-PSP-4, L-CON-5). Se vier erro não-20, a regra A1 impede falso "não achou → reenvie". **Status: COBERTO pela mesma regra + W-PESQUISA-PEDIDOS.**

### A3 — Sub-pivot S5 com status global OK e erro por registro

`contato.incluir` documenta validação POR REGISTRO: exemplo com status global "OK" e registro Erro cod 6 (incluir-contato.md:side_effects — documented). Um parser de 1 camada tomaria o contato como criado e o pivot falharia com cod 30 cliente-não-encontrado. **Resolução (já no contrato):** parser_2_camadas obrigatório em S5 e S6. **Status: COBERTO (âncora direta).**

### A4 — NOVO: `cliente.nome` REQUIRED com string(30) — overflow indocumentado

A tabela exige `cliente.nome` (constraint Requires) e limita a 30 chars (incluir-pedido.md:Campos > Cliente); nenhum modelo diz se nomes maiores são rejeitados ou cortados. **Resolução aplicada na passada 4:** D9 — CLI trunca a 30 com aviso na prévia; cross-reference adicionada em `schema_enxuto.cliente.nome`. **Status: RESOLVIDO (decisão sem evidência registrada).**

### A5 — NOVO: S7 cod 32 logo após inclusão (assíncrono — L-INC-7)

Se o read-after-write rodar antes do pedido estar visível, cod 32 ("Pedido não localizado" — obter-pedido.md:errors) derrubaria a verificação de um pedido criado. **Resolução aplicada na passada 4:** transição executando→verificado agora tolera até 3 re-leituras com espera crescente (D10); persistindo → `incerto` sem reenvio (S6 já confirmou). **Status: RESOLVIDO.**

### A6 — Erro documentado não mapeado?

Varredura: cod 2 (16/16 modelos), 20 (contatos/produtos), 30 polissêmico (incluir-pedido), 31 (incluir-pedido, obter-pedido), 32 (4 obters), registro cod 6 (incluir-contato), vendedor inexistente (incluir-contato nota 7; incluir-pedido nota sem código — cai no fallback ERRO_30_DESCONHECIDO se vier como 30, ou tiny.DESCONHECIDO → HITL). Erros indocumentados (lancar-*, alterar, tabelas, PSP/LCO/LES) estão fora do pivot desta tarefa e cobertos por caveat de next_step + tiny.DESCONHECIDO. **Status: nenhum erro documentado sem linha na tabela_de_erros.**

### A7 — Arestas 0.5/0.7 tratadas como fato

O workflow depende de arestas não validadas (ex.: contatos.pesquisar → pedidos.incluir por `cliente.codigo`, 0.7 naming; carga de dados do banco, 0.5 doc-note). Se `cliente.codigo` NÃO carregar o cadastro, o pedido nasce sem endereço — silencioso. **Resposta:** é o limite estático do N1 — W-VALIDACAO (L-VAL-1) segue no envelope de sucesso para o consumidor saber; a prévia mostra o que será escrito (se endereço não aparece, o humano vê). Não há mitigação adicional sem execução real. **Status: ASSUMIDO e registrado (não inventado).**

## Passada 4 — coerência

Correções aplicadas ao contrato (fonte única): D9 + cross-ref em schema_enxuto; D10 + transição FSM executando→verificado reescrita. Re-leitura integral após as correções:

- D9/D10 não quebram outras seções: schema_enxuto referencia D9; FSM referencia D10; checklist-passada-2 cita D1–D8 — atualizado? A seção 4 do checklist diz "D1–D8" → corrigir para D1–D10 (feito em seguida).
- Contagem de warnings inalterada (21 W-ids); nenhum achado novo exigiu warning novo (A4/A5 viraram D, não W — são decisões, não lacunas dos modelos).

**Convergência:** ciclo 2→4 fechado com zero achados novos com âncora após a re-leitura — critério de parada atingido.

**Gate externo:** "verificação adversarial: pendente externa" (registrado no contrato) — quem dispara é o orquestrador.
