# Checklist — Passada 2 (auditoria mecânica de completude)
## Bancada: 2026-08-12-n2-v033-envelope-er · Candidato: skill v0.3.3 · Tarefa: criar pedido (Tiny v2)

Contrato auditado: `candidato-v033/contrato-criar-pedido.v033.yaml`

---

## 1. Gate de parse — PASSOU

Comando (da raiz do projeto):

```
.venv/Scripts/python.exe -c "import yaml; yaml.safe_load(open('tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml', encoding='utf-8'))" && echo "PARSE OK (final)"
```

Saída colada:

```
PARSE OK (final)
```

(Primeira execução, antes da substituição do placeholder de `plano_hash`, também retornou `PARSE OK`.)

## 2. Gate de envelope (v0.3.3) — PASSOU

Cada um dos 5 envelopes de exemplo do contrato (`saidas.exemplos.*`) validado contra
`metodologia/nucleo-2/formato/envelope.schema.json` (draft 2020-12) com a lib
`jsonschema` v4.26. Validador: `candidato-v033/validar_envelopes.py` (carrega o
contrato, extrai os exemplos, computa o `plano_hash` real — SHA-256 do plano
serializado canonicamente sem o campo — e valida um a um).

Comando (da raiz do projeto):

```
.venv/Scripts/python.exe tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/validar_envelopes.py
```

Saída final colada (0 violações, após inserir o hash computado no contrato):

```
PLANO_HASH_COMPUTADO=49178814bbb7c3974a3ee2f9f6110cedb528efb0c2881d5d469754551b02a795
[OK] sucesso: 0 violacoes
[OK] erro_negocio: 0 violacoes
[OK] erro_protocolo: 0 violacoes
[OK] previa: 0 violacoes
[OK] dry_run: 0 violacoes
RESULTADO: PASS (0 violacoes)
```

Iterações até 0 violações: **1** (a primeira validação já passou; o contrato foi
escrito com o schema aberto ao lado — lição D6 aplicada).

## 3. Guardas tipadas (v0.3.3) — PASSOU

Varredura mecânica: toda transição da FSM tem `quando:` no vocabulário nomeado
(`humano_confirmou | humano_rejeitou | slots_completos | escrita_confirmada |
timeout_sem_resposta | busca_encontrou | busca_vazia`). Saída colada:

```
GUARDAS: 10 transicoes, 0 fora do vocabulario
```

Nota honesta: a transição `incerto → aguardando_hitl` dos pivots P10/P11 usa
`busca_vazia` como aproximação para "busca de conteúdo não modelada" — o
vocabulário não tem guarda para escalação direta. Registrado no contrato
(nota da transição + D-5) e no achado A-2 da passada 3.

## 4. Tabela de autonomia completa — PASSOU

Varredura mecânica: todas as entradas de `passada_autonomia` têm as 5 classes
preenchidas com `veredito` + `motivo` + `fonte` (inclusive slots de match —
produto/variação coberto em `itens[].produto`, cliente homônimo coberto no scorer
de ER + `ambiguidade`). Saída colada:

```
AUTONOMIA: 13 entradas x 5 classes; celulas incompletas: 0
```

(13 entradas cobrem os 14 slots: `id_vendedor` e `id_lista_preco` dividem uma
entrada — mesma junção de slots aparentados observada no contrato de referência
`metodologia/nucleo-2/formato/contrato-pedido-criar.v0.1.yaml`; precisão da
justificativa corrigida pós-auditoria 2026-08-12.)

## 5. Completude de warnings — varredura pela lista-mestra

Lista-mestra: `tests/tiny/LACUNAS.md` (consolidado deduplicado — as seções
`Lacunas` de cada modelo estão fundidas nele, prefixo por endpoint). **73 linhas**
na lista-mestra; **73 linhas** na tabela abaixo. Varredura linha por linha, nunca
de memória. Disposições: **warning** (vira `warnings[]` do envelope) /
**absorvida** (mecanismo do contrato, com justificativa) / **não-operativa**
(fora do caminho desta tarefa, com justificativa).

| # | lacuna | disposição | justificativa ancorada |
|---|---|---|---|
| 1 | L-GLOBAL-1 | absorvida | códigos fora do mapa → `generico.ERRO_NAO_MAPEADO` + HITL; consumidor tolera código desconhecido (schema, regra 4) |
| 2 | L-GLOBAL-2 | absorvida | payload enxuto omite cidade/país/forma_envio/tabela NFe; autonomia `dados_fiscais_endereco_cliente.d_tabelas` = reprovada_operacionalmente |
| 3 | L-GLOBAL-3 | absorvida | retry conservador por tabela (D-6); `Retry-After` do servidor vence política local (`saidas.retry`) |
| 4 | L-GLOBAL-4 | não-operativa | afeta descoberta da doc, não a execução (modelo já extraído e congelado em tests/tiny) |
| 5 | L-INC-1 | absorvida | payload omite `id_ecommerce`/`ecommerce`; só `numero_pedido_ecommerce` (chave CLI) é enviado |
| 6 | L-INC-2 | absorvida | ressalva explícita no slot `dados_fiscais_endereco_cliente`: "não contar com cpf_cnpj como chave" |
| 7 | L-INC-3 | absorvida | fundida em L-GLOBAL-2 (ver linha 2) |
| 8 | L-INC-4 | **warning** | `pedido.VALOR_UNITARIO_INFERIDO` no exemplo de sucesso; preço destacado na prévia com proveniência |
| 9 | L-INC-5 | **warning** | `pedido.IDEMPOTENCIA_EMULADA`; chave WF-<16 hex> + dedupe parcial documentado |
| 10 | L-INC-6 | absorvida | workflow envia exatamente 1 pedido por chamada — limite de lote irrelevante |
| 11 | L-INC-7 | absorvida | parser de 2 camadas (status global × `registros[].registro.status`) declarado em `saidas.outcomes_busca_nota` |
| 12 | L-OBP-1 | não-operativa | P9 lê apenas id/numero/itens/totais; `id_lista_preco` do retorno não é consumido |
| 13 | L-OBP-2 | absorvida | P9 verifica campos estáveis; `info_adicional` (nome divergente) não é usado |
| 14 | L-OBP-3 | não-operativa | payload enxuto não envia `frete_por_conta` |
| 15 | L-OBP-4 | não-operativa | `data_envio`/`data_entrega` não usados na verificação |
| 16 | L-PSP-1 | absorvida | busca de conteúdo usa só `numeroEcommerce`; `idVendedor`/`nome_vendedor` não usados |
| 17 | L-PSP-2 | não-operativa | filtros de ocorrência não usados |
| 18 | L-PSP-3 | não-operativa | ordenação irrelevante para busca por chave exata |
| 19 | L-PSP-4 | absorvida | D-4 + L-CP-3: zero-resultados presumido como "não gravou" |
| 20 | L-PSP-5 | não-operativa | filtros de data não usados na busca de conteúdo |
| 21 | L-PSP-6 | absorvida | compõe L-CP-1: `situacao` omitida; warning `pedido.SITUACAO_OMITIDA` |
| 22 | L-ALT-1 | absorvida | caveat do next_step `alterar-pedido` (payload xml apenas) |
| 23 | L-ALT-2 | não-operativa | incoerência no exemplo de retorno de alterar; esta tarefa não altera |
| 24 | L-ALT-3 | absorvida | caveat do next_step `alterar-pedido` (erros indocumentados) |
| 25 | L-ALT-4 | não-operativa | alterar-pedido é tarefa futura com contrato próprio |
| 26 | L-ALT-5 | não-operativa | exemplo truncado da doc; esta tarefa não altera |
| 27 | L-ALT-6 | não-operativa | acoplamento estoque/contas em alteração; fora desta tarefa |
| 28 | L-LES-1 | absorvida | caveat do next_step `lancar-estoque` + L-CP-4 (default "principal") |
| 29 | L-LES-2 | absorvida | caveat do next_step (erros indocumentados) |
| 30 | L-LES-3 | absorvida | caveat do next_step + `incerto`→HITL (D-5) |
| 31 | L-LES-4 | não-operativa | payload enxuto não envia `nome_deposito` |
| 32 | L-LES-5 | absorvida | extensão com gate próprio; situação confirmada via obter-pedido (P9) antes da nova prévia |
| 33 | L-LCO-1 | não-operativa | `numero_doc` só existe na tarefa futura de lançar contas |
| 34 | L-LCO-2 | absorvida | caveat do next_step `lancar-contas` |
| 35 | L-LCO-3 | absorvida | `pre_condicao` de P11: confirmar parcelas via obter-pedido antes |
| 36 | L-LCO-4 | absorvida | caveat do next_step + `incerto`→HITL (D-5) |
| 37 | L-LCO-5 | não-operativa | payload enxuto não envia `parcela.destino` |
| 38 | L-PSC-1 | absorvida | pesquisa sempre com `pesquisa` (obrigatório); `cpf_cnpj` só como refinador |
| 39 | L-PSC-2 | não-operativa | `dataCriacao` não usado |
| 40 | L-PSC-3 | absorvida | scorer conservador: busca parcial fraca nunca auto-aceita → revisão humana |
| 41 | L-OBC-1 | não-operativa | `crt` não vai ao payload |
| 42 | L-OBC-2 | não-operativa | `pessoas_contato` não usado |
| 43 | L-OBC-3 | não-operativa | sobreposição de campos de contato; não usados |
| 44 | L-INC-C-1 | absorvida | P7 não envia `codigo`; dedupe via pesquisa prévia por `cpf_cnpj` |
| 45 | L-INC-C-2 | absorvida | `tipos_contato[].tipo='Cliente'` vai à prévia marcado (`ramo_cliente_inexistente.campos_marcados`) |
| 46 | L-INC-C-3 | absorvida | busca prévia por cpf_cnpj + `recuperacao_incerto` de P7 |
| 47 | L-CON-4 | absorvida | escrita usa o vocab documentado da escrita [A,I,S]; desempate de ER usa o vocab da pesquisa ["Ativo","Excluido"] |
| 48 | L-CON-5 | absorvida | outcomes de busca são 3 (`ok/vazio-significativo/erro`) + presunção L-CP-3 |
| 49 | L-PSPR-1 | absorvida | D-1 (pós-filtro de igualdade exata) + scorer conservador |
| 50 | L-PSPR-2 | absorvida | D-3 (promocional se != 0) + warning de preço inferido |
| 51 | L-PSPR-3 | absorvida | D-1; sem pós-filtro exato não há auto_aceita de produto |
| 52 | L-OBPR-1 | absorvida | filtro padrão da pesquisa já exclui "E"; scorer conservador nunca auto-aceita ambíguo |
| 53 | L-OBPR-2 | absorvida | `valor_unitario` vem de `produtos.pesquisa?idListaPreco=`, não de obter |
| 54 | L-OBPR-3 | não-operativa | bloco `mapeamentos` (Developer-Id) não usado |
| 55 | L-OBE-1 | absorvida | compõe L-CP-4 |
| 56 | L-OBE-2 | absorvida | ressalva em `estoque_ok`; se saldo cacheado aprovar e o pivot falhar → cod 30 mapeado (`ESTOQUE_INSUFICIENTE`) |
| 57 | L-OBE-3 | absorvida | ressalva em `estoque_ok`; falha de leitura → needs_confirmation |
| 58 | L-PLP-1 | absorvida | parser tolerante de 2 camadas |
| 59 | L-PLP-2 | absorvida | autonomia `valor_unitario.d_tabelas` = aprovada_com_ressalva: percentual não é usado para calcular preço |
| 60 | L-PLP-3 | absorvida | L-CP-3 (zero resultados presumido) |
| 61 | L-PVE-1 | absorvida | ressalva no fallback de `id_vendedor` (busca parcial não afirmada) |
| 62 | L-PVE-2 | absorvida | parser tolerante de 2 camadas |
| 63 | L-PVE-3 | não-operativa | usa-se `vendedor.id` (int); tipo de `codigo` irrelevante |
| 64 | L-PVE-4 | não-operativa | filtro de situacao de vendedor não usado |
| 65 | L-PVE-5 | absorvida | L-CP-3 |
| 66 | L-TFP-1 | **warning** | `pedido.FORMA_PAGAMENTO_SCHEMA_ABERTO` (com L-TFP-3) |
| 67 | L-TFP-2 | absorvida | parser tolerante; falha de leitura de tabela → HITL |
| 68 | L-TFP-3 | **warning** | mesmo warning da linha 66 |
| 69 | L-TPD-1 | absorvida | `situacao` omitida (L-CP-1); tabela só consultada se o usuário pedir situação específica → parser tolerante |
| 70 | L-TPD-2 | absorvida | idem L-TFP-2 |
| 71 | L-TPD-3 | absorvida | compõe L-CP-1; warning `pedido.SITUACAO_OMITIDA` |
| 72 | L-VAL-1 | absorvida | arestas usadas com confidence declarada; nenhuma é tratada como validada |
| 73 | L-VAL-2 | absorvida | idempotência emulada (chave WF) em P8; P10/P11 com `incerto`→HITL (D-5) |

Resumo: 4 linhas viram warning (L-INC-4, L-INC-5, L-TFP-1, L-TFP-3 → 3 warnings
distintos no envelope, pois L-TFP-1/3 dividem um código), 48 absorvidas,
21 não-operativas. Lacunas novas deste desenho (L-CP-1..4) registradas no
contrato; L-CP-1 também vira warning (`pedido.SITUACAO_OMITIDA`).

## 6. Âncoras, side effects, next_steps — PASSOU

- Toda afirmação carrega `fonte` com abreviatura do vocabulário fechado do
  cabeçalho (`M:`, `GRAFO`, `LAC`, `SKILL`, `SCHEMA`) — verificável por lint.
- Side effects do pivot neutralizados por padrão (`atualizar_cliente="N"`,
  `marcadores[]` omitido) e declarados em `side_effects_neutralizados` da prévia.
- `next_steps[]`: os 3 de escrita (`alterar-pedido`, `lancar-estoque`,
  `lancar-contas`) com `exige_hitl: true` + `caveat` ancorado; `obter-pedido`
  read-only com `exige_hitl: false`. Todos com `papel: descritivo` — nenhum alvo
  tem contrato N2 próprio nesta bancada (regra v0.3.3: `invocavel` só com contrato).

## Veredito da passada 2

**CONCLUÍDA** — parse OK, 5/5 envelopes conformes (0 violações), 10/10 guardas
tipadas, 65/65 células de autonomia preenchidas, varredura de warnings 73/73
linhas da lista-mestra.
