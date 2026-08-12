# Artefatos das passadas — contrato criar-pedido v1

> Prova de método da skill `projetar-workflow-agent-first` v0.3: nenhuma passada se declara
> concluída sem artefato. Fonte única do desenho: `contrato-criar-pedido.v1.yaml`.
> Base de evidência: `tests/tiny/modelos/*.md` (16), `tests/tiny/GRAFO.md`, `tests/tiny/LACUNAS.md`.

## Passada 0 — Escopo (lista de passos candidatos, tipados)

Derivação do grafo: **1 pivot + fecho transitivo de leituras** (consumes de `pedidos.incluir`).
Régua MECE: toda escrita é pivot de exatamente uma tarefa — `lancar-estoque`, `lancar-contas`
e `alterar` são pivots de tarefas-mãe próprias; estornos (stubs) vinculam-se a elas
(`compensa → tarefa-mãe`), não a esta.

| # | endpoint | tipo | papel na tarefa | âncora |
|---|---|---|---|---|
| 1 | tabelas.pedido | read | vocab situacao/forma_envio/forma_frete | GRAFO.md:arestas 0.5 |
| 2 | tabelas.formas-pagamento | read | vocab forma_pagamento | GRAFO.md:aresta 0.5 |
| 3 | contatos.pesquisar | read | match do cliente | GRAFO.md:aresta 0.7 |
| 4 | contatos.obter | read | defaults do cliente (lista, vendedor, situação) | GRAFO.md:aresta 0.5 default_source |
| 5 | produtos.pesquisar | read | match do produto + preço por lista | GRAFO.md:0.7; pesquisar-produtos.md:default_source |
| 6 | produtos.obter | read | variação/unidade/situação | GRAFO.md:0.7 |
| 7 | produtos.obter-estoque | read | pré-checagem de saldo | GRAFO.md:0.5 (erro "sem estoque") |
| 8 | vendedores.pesquisar | read | id_vendedor (se utterance nomeia) | GRAFO.md:0.7 |
| 9 | listas-precos.pesquisar | read | valida id_lista_preco | GRAFO.md:0.7 |
| 10 | pedidos.pesquisar | read | histórico (blocking-key) + dedupe + saída de `incerto` | pesquisar-pedidos.md:Parâmetros |
| 11 | contatos.incluir | **sub-pivot** | cadastrar cliente inexistente — entra na mesma prévia | incluir-pedido.md:errors cod 30; GRAFO.md:sequence 0.5 |
| 12 | pedidos.incluir | **PIVOT** | criar o pedido — escrita sem compensação documentada no escopo | incluir-pedido.md:Metadados |
| 13 | pedidos.obter | read | read-after-write (outcome verificável) | GRAFO.md:0.85 |

Fora do escopo (com destino): `lancar-estoque`/`lancar-contas` → `next_steps[]` com caveat HITL;
`alterar` → tarefa irmã; stubs externos → não invocáveis (comportamento nunca evidenciado, GRAFO.md:Stubs).

## Passada 2 — Auditoria mecânica de completude (checklist preenchido)

| Checagem | Resultado | Evidência |
|---|---|---|
| Tabela de autonomia completa (todos os slots × 5 classes, valor E match) | ✅ 21 slots, 105 células, nenhuma vazia; "n/a" sempre justificado | contrato:`slots` |
| Slots de match cobertos (cliente, produto, variação, lista, vendedor) | ✅ slots `cliente` e `item.produto` com as 5 classes; variação/lista/vendedor tratados como match em `entity_resolution.aplica_se_a` | contrato:`slots`, `entity_resolution` |
| Completude de warnings: toda lacuna operativa tem `warnings[]` ou absorção justificada | ✅ 34 entradas cobrindo L-GLOBAL-1..3, L-INC-1..7, L-CON-4/5, L-PSC-1/3, L-PSPR-1..3, L-OBPR-2, L-OBE-1..3, L-PLP-2/3, L-PVE-1/5, L-TFP-1/3, L-TPD-1/3, L-PSP-4/5/6, L-OBP-1/3, L-LES-*, L-LCO-*, L-ALT-*, L-INC-C-*, L-VAL-1/2 + 3 lacunas novas (L-WF-1..3) | contrato:`lacunas_operativas` |
| Toda afirmação com âncora localizável (`arquivo:seção`) | ✅ — verificado por amostragem integral na re-leitura da passada 4; âncoras apontam para modelos/GRAFO/LACUNAS apenas | contrato inteiro |
| Side effects declarados na prévia | ✅ atualizar_cliente='N', marcadores omitidos, sub-pivot | contrato:`side_effects_declarados_na_previa`, `confirmacao` |
| `next_steps[]` com caveat onde exige HITL | ✅ lancar_estoque e lancar_contas com caveat obrigatório | contrato:`envelope.sucesso` |
| Schema enxuto (≤30 campos, ≤2 níveis, enums curtos) | ✅ 10 campos, 2 níveis, zero enums longos | contrato:`schema_entrada.totais` |
| FSM com `incerto` + saída por busca de conteúdo; idempotência emulada | ✅ | contrato:`fsm` |
| Gate humano só antes do pivot | ✅ única confirmação; revisões de ER são disposições de match, não gate de passo | contrato:`confirmacao`, `fsm` |
| Erros em 2 canais + 3 outcomes de busca + parser 2 camadas + código polissêmico por (endpoint, código, msg) | ✅ | contrato:`envelope` |

Não concluído / fora de alcance da bancada: renders gerados (Markdown, Arazzo, introspecção) —
a skill os exige como artefatos GERADOS a partir do YAML e não há gerador no escopo desta
bancada; `metodologia/nucleo-2/formato/` (referência de estrutura do envelope) é diretório
proibido aqui — a estrutura segue a descrição inline da skill. Log JSONL de trajetória:
especificado no contrato (`trajetoria`), ligado na primeira execução real (não nesta bancada).

## Passada 3 — Estresse adversarial (pré-mortem)

**"Este workflow falhou em produção — por quê?"** Os 3 motivos mais prováveis:

1. **Falso match de produto gravado no pivot.** `produtos.pesquisar` casa nome E código com a
   mesma string, sem precedência (L-PSPR-1) e sem filtro de código exato (L-PSPR-3): "SKU X"
   pode casar com o nome de outro produto. Pivot irreversível no escopo ⇒ pedido errado criado.
   *Cobertura:* regra ER `codigo == query` para query em formato de SKU; gap top1−top2 como eixo
   independente; prévia com evidências (200–400 tokens); histórico do cliente como desempate
   (contrato:`entity_resolution.risco_especifico_produto`, `confirmacao`).
2. **Timeout após envio do pivot → retry cego → pedido duplicado.** Idempotência formal
   indocumentada (L-INC-5); só `numero_pedido_ecommerce` tem rejeição de duplicata evidenciada.
   *Cobertura:* chave CLI obrigatória em toda escrita; estado `incerto` com busca de conteúdo
   (`numeroEcommerce`, blocking-key documentada) antes de qualquer reenvio; cod 30 "já existe"
   tratado como sucesso-idempotente (contrato:`fsm.incerto`, `idempotencia_emulada`, mapa de erros).
3. **Código polissêmico 30 mal mapeado → steering errado** (ex.: cadastrar contato duplicado
   quando o erro era estoque; ou retentar quando era duplicata). Tabela de códigos completa
   fora do escopo (L-GLOBAL-1).
   *Cobertura:* mapa por (endpoint, código, padrão de mensagem) com os 3 padrões documentados;
   padrão não reconhecido ⇒ `TINY.ERRO_30_AMBIGUO` → HITL com mensagem crua, nunca adivinhar
   (contrato:`envelope.mapa_de_erros`).

**Erros documentados não mapeados?** Varredura dos 16 modelos: 2, 31, 30×3 (incluir-pedido);
2, 31, 32 (obter-pedido); constraint "≥1 parâmetro" sem formato (pesquisar-pedidos — absorvida:
CLI sempre envia cpf_cnpj); 2, 20 (pesquisar-contatos/produtos); 2, 32 (obter-contato/produto/
estoque); 2, 6, id_vendedor inexistente sem código exemplificado (incluir-contato); 2
(listas/vendedores); nenhum (tabelas.*, lancar-*, alterar). **Achados:** (a) erro de
id_vendedor inexistente no sub-pivot estava fora do mapa; (b) erros indocumentados de
`tabelas.*` estavam fora do mapa. → Resolvidos na passada 4.

**Ramo sem saída operacional?** Cliente só existe excluído (situacao E): ER penaliza E/I →
revisão humana com evidências → disposições (rejeitar_todos | corrigir_slot | trocar_candidato)
→ saída: sub-pivot de recadastro ou falha explícita. Produto pai sem variação escolhida:
candidatos = variações documentadas [obter-produto.md:Estruturas] → revisão. Sem ramo cego
encontrado.

## Passada 4 — Coerência

Correções aplicadas ao contrato a partir da passada 3:

1. Adicionado ao mapa de erros: `CONTATOS.VENDEDOR_INEXISTENTE` (incluir-contato nota 7,
   código não exemplificado → machine_applicable: re-resolver ou omitir).
2. Adicionado ao mapa de erros: `TINY.ERRO_INDOCUMENTADO` para `tabelas.*` (L-TFP-2/L-TPD-2)
   com degradação definida (slots dependentes caem em "omitir + warning").
3. Adicionada regra de paginação na ER (contrato documenta pagina/numero_paginas em todos os
   pesquisar); regra de parada marcada como decisão sem evidência nos modelos.
4. Dedupe do sub-pivot em `incerto` precisado: `pesquisa` + `cpf_cnpj` juntos (L-PSC-1).

Re-leitura integral do contrato após as correções: nenhuma quebrou outra parte (mapa de erros
só-aditivo; paginação não altera bandas; dedupe do sub-pivot consistente com FSM e L-PSC-1).
**Convergência: ciclo 2→4 rodado; zero achados novos com âncora no ciclo final.**

## Gate externo

**Verificação adversarial: PENDENTE EXTERNA** — quem dispara é o orquestrador, nunca o executor.
Registrado no contrato (`verificacao_adversarial` + `verificacao_adversarial_nota`).
