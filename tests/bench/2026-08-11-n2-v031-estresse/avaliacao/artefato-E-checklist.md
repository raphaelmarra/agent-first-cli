# Checklist — Passada 2 (auditoria mecânica de completude)

Contrato auditado: `contrato-criar-pedido.v031.yaml` (fonte única).
Lista-mestra: `tests/tiny/LACUNAS.md` (consolidação deduplicada das seções `Lacunas` dos 16 modelos — conferida arquivo a arquivo na leitura: as seções batem com a lista-mestra).

## 1. Gate de parse

Comando executado (venv isolado `.venv-parse` criado na raiz da bancada, fora do diretório de saída):

```
$ .venv-parse/Scripts/python -c "import yaml; d=yaml.safe_load(open('candidato-v031/contrato-criar-pedido.v031.yaml', encoding='utf-8')); ..."
PARSE OK
top-level keys: 16
slots: 17
slots com celula faltante: nenhum
passos: 10
warnings: 21
tabela_de_erros: 11
decisoes_sem_evidencia: 8
```

Histórico do gate: 2 falhas corrigidas antes do OK — (i) `estornos` misturava sequência e chave `nota` no mesmo nível; (ii) scalar `itens[].item.codigo` não citado dentro de flow mapping. Ambas corrigidas no YAML (fonte única), nunca em render.

**Veredito: PASSA** — arquivo abre e parseia sem erro.

Confirmação pós-passada 4 (após inclusão de D9/D10 e reescrita da transição executando→verificado):

```
PARSE OK (pos-passada-4)
decisoes_sem_evidencia: 10
warnings: 21
verificacao_adversarial: pendente externa
```

## 2. Tabela de autonomia completa?

Checagem mecânica (script acima): 17 slots × 5 classes de fonte + veredito — **nenhuma célula vazia**. Toda célula "n/a" carrega justificativa inline (ex.: `d_tabelas: "n/a — sem tabela de contatos"`). Slots de match cobertos explicitamente: `cliente.identidade`, `item.produto`, `item.variacao`, `id_vendedor`, `id_lista_preco` (variação de produto e cliente homônimo entram via `entity_resolution`, gap top1−top2). Guideword PART OF: as 5 classes foram enumeradas por slot, sem exceção. Guideword OTHER THAN: o único slot cuja única fonte é o humano é `item.quantidade` (dado inexistente em qualquer endpoint — veredito ancorado); demais perguntas exigem prova de esgotamento (bandas de ER).

**Veredito: PASSA.**

## 3. Completude de warnings — varredura linha por linha (73 linhas da lista-mestra)

Disposições: **W-xx** = virou warning do contrato | **ABS** = absorvida (justificativa) | **NOP** = não-operativa para esta tarefa (justificativa).

| # | lacuna | disposição | justificativa / destino |
|---|---|---|---|
| 1 | L-GLOBAL-1 (tabelas Status de Processamento / códigos de erro fora do escopo) | W-VOCAB-ERRO | fallback tiny.DESCONHECIDO → HITL |
| 2 | L-GLOBAL-2 (municípios/países/formas envio/NFe sem endpoint) | W-TABELAS-EXTERNAS | campos dependentes omitidos ou vêm do usuário (slots cliente.dados_cadastrais, endereco_entrega, frete) |
| 3 | L-GLOBAL-3 (rate limits/webhooks/deprecações) | W-RATE-LIMIT | CLI conservador; não ancorado |
| 4 | L-GLOBAL-4 (llms.txt só indexa v3; sem OpenAPI v2) | NOP | descoberta/indexação da doc não afeta a execução do workflow sobre os 16 endpoints modelados |
| 5 | L-INC-1 (efeito combinado id_ecommerce/ecommerce/numero_pedido_ecommerce) | W-ECOMMERCE | workflow usa APENAS numero_pedido_ecommerce |
| 6 | L-INC-2 (cpf_cnpj como chave de busca no pivot?) | W-CPF-BUSCA | enviado como dado; busca real via cliente.codigo (slot cliente.identidade) |
| 7 | L-INC-3 (tabelas externas citadas) | ABS | a própria lista-mestra declara "fundida em L-GLOBAL-2" → coberta por W-TABELAS-EXTERNAS |
| 8 | L-INC-4 (default_source de valor_unitario) | W-PRECO | slot item.valor_unitario: inferred + proveniência na prévia |
| 9 | L-INC-5 (idempotência formal do incluir) | W-IDEMPOTENCIA | mitigada por numero_pedido_ecommerce (documented) + FSM incerto |
| 10 | L-INC-6 (limite de lote) | W-LOTE | D3: 1 pedido/chamada |
| 11 | L-INC-7 (assíncrono/status parcial) | W-ASYNC | parser 2 camadas + read-after-write (S7) |
| 12 | L-OBP-1 (id_lista_preco tipado object no obter) | ABS | parser trata o valor como opaco; slot id_lista_preco resolve por (b) contato/(a) tabela, não por este campo |
| 13 | L-OBP-2 (divergências schema obter×incluir) | W-SCHEMA-OBTER | parser da verificação tolera ambos os nomes |
| 14 | L-OBP-3 (frete_por_conta vocab divergente) | W-FRETE-VOCAB | workflow só escreve R/D (slot frete) |
| 15 | L-OBP-4 (quando data_envio/data_entrega são populados) | NOP | campos não alimentam nenhum slot da criação |
| 16 | L-PSP-1 (tipos incoerentes nome_vendedor/idVendedor) | ABS | parser usa os tipos declarados; matching de vendedor usa id/nome, não esses campos de retorno |
| 17 | L-PSP-2 (vocab situacaoOcorrencia) | NOP | filtros de ocorrência não usados pelo workflow |
| 18 | L-PSP-3 (campo de sort indocumentado) | NOP | ordenação não usada |
| 19 | L-PSP-4 (sem exemplo de erro na pesquisa de pedidos) | W-PESQUISA-PEDIDOS | saída de `incerto` exige cod 20 explícito; senão HITL |
| 20 | L-PSP-5 (dataInicial/dataFinal exigência mútua) | ABS | histórico usa cliente/numeroEcommerce; se período for usado, o CLI envia o par junto |
| 21 | L-PSP-6 (situacao "Atendido" fora do enum) | W-SITUACAO | compõe divergência de vocab com L-TPD-3 |
| 22 | L-ALT-1 (alterar payload xml apenas) | NOP | alterar-pedido é pivot de outra tarefa (MECE — escopo.escritas_fora_do_kit) |
| 23 | L-ALT-2 (tipos inconsistentes no retorno de alterar) | NOP | idem #22 |
| 24 | L-ALT-3 (sem erros documentados de alterar) | NOP | idem #22 |
| 25 | L-ALT-4 (idempotência/side effects de alterar) | NOP | idem #22 |
| 26 | L-ALT-5 (exemplo de request truncado) | NOP | idem #22 |
| 27 | L-ALT-6 (alterar com estoque/contas lançados) | NOP | idem #22; a restrição documentada "aberto/aprovado" (alterar-pedido.md:side_effects) reforça a omissão de situacao (W-SITUACAO) |
| 28 | L-LES-1 (sem endpoint de depósitos) | W-LANCAMENTOS | caveat do next_step lançar-estoque; usar default "principal" documentado |
| 29 | L-LES-2 (erros de lancar-estoque indocumentados) | W-LANCAMENTOS | caveat HITL no next_step |
| 30 | L-LES-3 (idempotência/dupla baixa — crítico) | W-LANCAMENTOS | caveat HITL no next_step |
| 31 | L-LES-4 (id_deposito × nome_deposito) | ABS | schema enxuto não envia nome_deposito → interação não se materializa nesta tarefa |
| 32 | L-LES-5 (pré-condição de situação p/ lançar) | NOP | pertence à tarefa-mãe "lançar estoque"; registrada no caveat do next_step |
| 33 | L-LCO-1 (semântica de numero_doc/id) | NOP | campos só existem após a tarefa-mãe "lançar contas"; sem consumo nesta |
| 34 | L-LCO-2 (erros de lancar-contas indocumentados) | W-LANCAMENTOS | caveat HITL no next_step |
| 35 | L-LCO-3 (comportamento sem parcelas) | W-PARCELAS | slot parcelas: omite com warning |
| 36 | L-LCO-4 (dupla geração de títulos — crítico) | W-LANCAMENTOS | caveat HITL no next_step |
| 37 | L-LCO-5 (papel de parcela.destino) | ABS | parcela.destino fora do schema enxuto; registrado para a tarefa-mãe |
| 38 | L-PSC-1 (cpf_cnpj sozinho na pesquisa?) | ABS | constraint Requires documented (`pesquisa` obrigatório) torna a dúvida inoperante: workflow sempre envia `pesquisa`; cpf_cnpj é segundo critério |
| 39 | L-PSC-2 (semântica de dataCriacao) | NOP | filtro não usado |
| 40 | L-PSC-3 (escopo/case/acentos da busca parcial) | ABS | ER com evidências (codigo/cpf_cnpj/cidade) + gap top1−top2 cobre o resíduo (entity_resolution) |
| 41 | L-OBC-1 (crt string vs int) | NOP | crt não entra no schema enxuto nem no payload mínimo de S5 |
| 42 | L-OBC-2 (pessoas_contato interna indocumentada) | NOP | não usada pelo workflow |
| 43 | L-OBC-3 (contatos string vs pessoas_contato array) | NOP | não usada pelo workflow |
| 44 | L-INC-C-1 (codigo como upsert/dedupe no incluir-contato) | W-SUBPIVOT | dedupe prévia por cpf_cnpj (ação documented em when_not_to_use) |
| 45 | L-INC-C-2 (vocab tipos_contato) | NOP | tipos_contato fora do payload mínimo de S5 |
| 46 | L-INC-C-3 (idempotência/dedupe do incluir-contato) | W-SUBPIVOT | FSM incerto: busca de conteúdo antes de reenviar S5 |
| 47 | L-CON-4 (situacao com 3 vocabs divergentes) | W-SUBPIVOT | escrita usa vocab documentado de escrita [A,I,S] (D7 marcada) |
| 48 | L-CON-5 (zero resultados = erro 20; pesquisar-pedidos igual?) | W-PESQUISA-PEDIDOS | outcomes_de_busca: só cod 20 explícito = vazio-significativo |
| 49 | L-PSPR-1 (pesquisa casa nome E código? precedência?) | ABS | pós-filtro local por código exato (D1) torna a precedência irrelevante para o match de SKU |
| 50 | L-PSPR-2 (idListaPreco recalcula preco_promocional?) | W-PRECO | cadeia de preço parcialmente aberta; preço vai à prévia com proveniência |
| 51 | L-PSPR-3 (sem filtro de código exato) | W-PRODUTO-MATCH | D1 + ER gap; risco adversarial #3 |
| 52 | L-OBPR-1 (situacao [A,I] obter vs [A,I,E] pesquisa) | ABS | ER prefere situacao='A'; qualquer outra vai à banda de revisão como evidência negativa |
| 53 | L-OBPR-2 (preço de obter é da lista padrão?) | W-PRECO | slot item.valor_unitario prefere (a) pesquisa com idListaPreco |
| 54 | L-OBPR-3 (header Developer-Id indocumentado) | NOP | bloco mapeamentos e-commerce não é usado pelo workflow |
| 55 | L-OBE-1 (depósitos sem id; lancar-estoque exige id) | W-LANCAMENTOS | compõe L-LES-1; default "principal" documentado |
| 56 | L-OBE-2 (saldo em tempo real ou cacheado?) | W-ESTOQUE | pré-checagem reduz, não zera, o erro 30 |
| 57 | L-OBE-3 (MultiEmpresas sem config) | W-ESTOQUE | saldo por depósito pode vir omitido — workflow usa saldo total |
| 58 | L-PLP-1 (erros[] fora da tabela de retorno) | ABS | parser de 2 camadas tolera erros[] mesmo sem documentação formal |
| 59 | L-PLP-2 (base de cálculo de acrescimo_desconto) | W-PRECO | derivação de preço por percentual PROIBIDA no slot (e_derivacao: n/a) |
| 60 | L-PLP-3 (zero resultados de listas indocumentado) | ABS | regra geral: outcome desconhecido = erro → HITL (veredito do slot id_lista_preco) |
| 61 | L-PVE-1 (busca parcial de vendedor não afirmada) | W-VENDEDOR-BUSCA | falha de resolução omite o campo (opcional) com warning |
| 62 | L-PVE-2 (erros[] fora da tabela) | ABS | parser tolera; cod 2 mapeado na tabela de erros |
| 63 | L-PVE-3 (tipo real de codigo) | ABS | tratado como string (declarado); match usa id |
| 64 | L-PVE-4 (vocab de situacao de vendedor) | ABS | situacao é evidência de ER, não filtro; vocab não bloqueia |
| 65 | L-PVE-5 (zero resultados/erros indocumentados) | ABS | outcome desconhecido = erro → HITL; campo opcional → omite com W-VENDEDOR-BUSCA |
| 66 | L-TFP-1 (schema do retorno indocumentado) | W-FORMA-PAG | forma_pagamento só entra validada ou do usuário |
| 67 | L-TFP-2 (erros indocumentados) | ABS | único erro evidenciado no padrão é cod 2 (mapeado); demais → tiny.DESCONHECIDO |
| 68 | L-TFP-3 (relação códigos × valores dos exemplos) | W-FORMA-PAG | nunca assumir que "dinheiro" da NL é o código da tabela |
| 69 | L-TPD-1 (schema de tabelas-pedido indocumentado) | W-SITUACAO | situacao omitida da escrita |
| 70 | L-TPD-2 (erros indocumentados) | ABS | idem #67 |
| 71 | L-TPD-3 (divergência de vocab de situações) | W-SITUACAO | omissão + warning |
| 72 | L-VAL-1 (61 arestas sem validação por tráfego) | W-VALIDACAO | contrato estático por construção |
| 73 | L-VAL-2 (idempotências de escrita só com execução real) | W-VALIDACAO | mitigações documentadas no contrato (chave, dedupe, FSM) |

**Contagem: 73 linhas = 73 linhas da lista-mestra. Nenhuma lacuna sem disposição.**
Distribuição: 37 linhas viraram warning (condensadas nos 21 W-ids do contrato — um W cobre várias linhas), 18 absorvidas, 18 não-operativas.

## 4. Âncoras, side effects, next_steps

- **Toda afirmação com âncora localizável?** SIM — todas as seções do contrato carregam `ancora:` no formato `arquivo:seção`; as 10 decisões sem âncora possível estão isoladas em `decisoes_sem_evidencia` (D1–D10; D9–D10 nasceram na passada 3, ver achados-passada-3.md A4/A5), marcadas.
- **Side effects declarados?** SIM — os 3 side effects documented do pivot (atualizar cliente, criar marcador, carga por campos de código — incluir-pedido.md:Metadados side_effects) estão em `passos.S6.side_effects_neutralizados` e na `previa_pivot.conteudo`.
- **next_steps com caveat onde exige HITL?** SIM — lancar-estoque e lancar-contas carregam `caveat` com L-LES-1/2/3, L-LCO-3/4 e stubs de estorno; obter-pedido vai sem caveat (read).

**Veredito da passada 2: CONCLUÍDA com artefatos (este checklist + saída do parser colada).**
