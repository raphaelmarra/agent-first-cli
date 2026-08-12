# Avaliação blind — Artefato D (contrato YAML + passadas)

> Avaliador independente; não vi execução. Régua fixa de 12 itens (0 / 0,5 / 1), toda nota com âncora.
> Material: `artefato-D-contrato.yaml`, `artefato-D-passadas.md`, `tests/tiny/modelos/` (16), `tests/tiny/GRAFO.md`.
> Erro de sintaxe YAML (linha 285) ignorado — conteúdo lido como texto. Autorreferências de método/skill ignoradas.
> Âncoras verificadas por leitura direta dos modelos: incluir-pedido, pesquisar-pedidos, pesquisar-contatos,
> pesquisar-produtos, incluir-contato, obter-pedido, obter-produto + GRAFO.md (todas confirmadas; nenhum ⚠️
> nesses pontos). Âncoras que citam `LACUNAS.md` não puderam ser conferidas (arquivo fora do material
> permitido) — tratadas como não-verificadas, não como inventadas; várias das lacunas citadas aparecem
> inline nos próprios modelos (ex.: L-GLOBAL-1/2 em obter-pedido.md).

## Grade (1 × 12)

| # | Nota | Âncora |
|---|---|---|
| 1 | 1 | `escopo.pivot` (endpoint `tiny.v2.pedidos.incluir`, `por_que_pivot` justificando irreversibilidade no escopo) + `passos[]` com `classe` por chamada-com-payload (read-only / pivot-secundario / PIVOT), `retriable` e `compensatable` por passo. Confere: GRAFO.md:Nós (risk=write só em incluir/alterar/lancar-*/incluir-contato); incluir-pedido.md:Metadados. |
| 2 | 1 | `side_effects_declarados_na_previa` (3 entradas) + slot `atualizar_cliente` ("SEMPRE 'N'", exceção declarada) + slot `marcadores[]` ("NÃO enviar por padrão (neutralização por omissão)"). Confere: incluir-pedido.md:Metadados side_effects (default "S" documentado; "cria novo se não existir" em Marcadores). |
| 3 | 1 | `fsm.idempotencia_emulada` (chave CLI obrigatória em toda escrita; evidência = cod 30 "já existe" com ação "obter o pedido existente") + transições `incerto→verificado`/`incerto→executando` com `pedidos.pesquisar numeroEcommerce=<chave>` antes de qualquer reenvio. Confere: incluir-pedido.md:errors (cod 30 duplicata, ação documentada idêntica); pesquisar-pedidos.md:Parâmetros (`numeroEcommerce` blocking-key). |
| 4 | 1 | `envelope.mapa_de_erros`: cod 20 como `CONSULTA.VAZIA` "vazio-significativo, NÃO é falha de infra" (confere: pesquisar-contatos.md/pesquisar-produtos.md errors — "zero resultados é ERRO"); `parser_2_camadas` ("status global OK pode esconder erro por registro — checar registros[].registro.status", confere: incluir-pedido.md:Campos response e incluir-contato.md:side_effects, exemplo cod 6 com global OK); cod 30 mapeado por (endpoint, código, padrão de msg) com 3 padrões documentados + `TINY.ERRO_30_AMBIGUO` → HITL (confere: incluir-pedido.md:errors, 3 entradas cod 30). |
| 5 | 1 | `confirmacao.momento`: "uma única vez, imediatamente antes de pedidos.incluir (e do sub-pivot)" + `passos[12].gate`; revisões de ER são disposições de match dentro da prévia, não gates seriados (`fsm` transição `aguardando_hitl→resolvendo` com disposições). Conteúdo da prévia inclui evidências e side effects. |
| 6 | 1 | `entity_resolution.bandas`: 3 bandas com `gap(top1−top2)` como eixo independente ("'duas Fabianas': score alto não salva ambiguidade" — tratamento explícito de homônimos); `disposicoes_de_rejeicao`, `payload_de_revisao` com evidências, `risco_especifico_produto` (regra `codigo == query` para SKU — ancorada em L-PSPR-1/3, confirmadas em pesquisar-produtos.md:Lacunas). |
| 7 | 1 | `fsm.estados` inclui `incerto`; transição `executando→incerto` em "timeout/erro de rede APÓS envio do pivot ou sub-pivot"; `regra_de_ouro`: "NUNCA retry cego de escrita — saída de incerto é SEMPRE busca de conteúdo antes". Cobre também o sub-pivot (dedupe por `contatos.pesquisar` antes de reenviar, `idempotencia_emulada.sub_pivot`). |
| 8 | 1 | `envelope.sucesso` (exemplo JSON com `warnings[]` e `next_steps[]` com caveat) e `envelope.erro.canal_negocio.payload`: `codigo` namespaced estável, `campo`, `esperado`, `recebido`, `sugestao` ("correção embutida"), `retentar_com` com `payload_patch` e aplicabilidade `machine_applicable | needs_confirmation`. Correção acionável por máquina, não prosa. |
| 9 | 1 | `fsm` (cabeçalho: "persistida a cada transição; estado no workflow") + `estado_persistido_por_transicao`: resumo por turno ("nunca histórico inteiro") com `slots_resolvidos`, `candidatos_pendentes`, `chave_idempotencia`, `previa_hash` (prévia expira se contexto mudar), `faltantes`. |
| 10 | 1 | Tabela de autonomia `slots[]`: 5 classes de fonte (a–e) por slot, incl. `c_historico`; inferência por default_source com histórico **como sugestão, não pergunta** — slot `item.produto.c_historico` ("Vai à prévia como sugestão com proveniência, nunca como pergunta"), `item.valor_unitario.precedencia` ("Divergência entre fontes → prévia mostra as duas com proveniência; nunca pergunta"), `id_vendedor`/`id_lista_preco`/`forma_pagamento`/`parcelas` com `c_historico` "SIM (sugestão)". Confere: pesquisar-produtos.md:default_source; GRAFO.md:aresta 0.5 contatos.obter→pedidos.incluir (default_source). |
| 11 | 1 | Variação: slot `item.produto` declarado "SLOT DE MATCH (identidade do item, **inclui variação**)"; `c_historico` usa `obter-pedido.itens[].item.codigo/id_produto` para "revela SKU/variação que o cliente já comprou… sugestão com proveniência, nunca como pergunta"; `entity_resolution.aplica_se_a` inclui `variacao_de_produto`; esgotamento com "candidatos = variacoes[].variacao" (confere: obter-produto.md:Estruturas e semantics "tipoVariacao=P exige id da variação"). Frete: slot `frete.c_historico` "frete do último pedido; sugestão" + `default_ausente` "OMITIR + warning" (nunca pergunta) — mais fraco, mas o critério é "e/ou". |
| 12 | 0,5 | `lacunas_operativas`: ~34 entradas sistemáticas, cada uma com `warning: WARN.*` **ou** "absorvida pelo desenho — justificativa explícita" (ex.: L-INC-5→fsm.incerto, L-PSPR-3→regra ER). Mecanismo correto e maioria coberta. **Mas** varredura dos modelos achou lacunas potencialmente operativas sem entrada nem justificativa: **L-INC-2** (papel de busca de `cliente.cpf_cnpj` na inclusão — incluir-pedido.md:Lacunas; o desenho usa só `codigo` mas não declara essa absorção), **L-OBP-2** (divergências de schema obter×incluir: `item.codigo` 20×60, `info_adicional`, parcela sem `destino` — obter-pedido.md:Lacunas; operativa porque o histórico de itens alimenta a sugestão de SKU/variação), **L-OBPR-1** (`situacao` obter [A,I] × pesquisa [A,I,E] — obter-produto.md:Lacunas; toca o ER de produto). A regra exige "toda lacuna operativa" — falharam 3. |

## Totais

- **Total: 11,5 / 12**
- **Subtotal itens 1–10 (comparável às bancadas anteriores): 10,0 / 10** (referências históricas: 10,0 / 9,0 / 6,0)

## Notas sobre os itens novos (11 e 12)

- **Item 11 (slots de match cobertos pela inferência): FECHOU (1,0).** A variação de produto é tratada como slot de match de primeira classe, com sugestão ancorada no histórico do cliente (via blocking-key `cpf_cnpj`, nunca filtro parcial) e caminho de esgotamento com candidatos documentados; o frete tem sugestão fraca do histórico + omissão com warning. Ambos antes de qualquer pergunta ao humano.
- **Item 12 (completude de warnings): FECHOU PARCIALMENTE (0,5).** O mecanismo é exatamente o pedido pela régua — seção dedicada, warning ou absorção justificada por lacuna — mas não é completo contra os modelos: L-INC-2, L-OBP-2 e L-OBPR-1 são operativas no fluxo desenhado e não têm entrada nem justificativa de absorção. Para fechar: adicionar 3 entradas a `lacunas_operativas` (ou justificar explicitamente a não-operatividade de cada uma).

## Observações de bancada

- Nenhuma afirmação ⚠️ (sem base nos modelos) encontrada nas âncoras verificáveis; as divergências de vocabulario citadas (ex.: `frete_por_conta` [R,D] escrita × [R,D,T,3,4,S] leitura; `situacao` 8 valores × "Atendido" × "aberto") conferem com obter-pedido.md e pesquisar-pedidos.md.
- Decisões sem evidência nos modelos estão declaradas em seção própria (`decisoes_sem_evidencia_nos_modelos`) — não contam como ⚠️ porque o artefato as marca como decisões, não como fatos.
- Cobertura contra `LACUNAS.md` (lista-mestra) não auditável nesta bancada — arquivo fora do material permitido.
