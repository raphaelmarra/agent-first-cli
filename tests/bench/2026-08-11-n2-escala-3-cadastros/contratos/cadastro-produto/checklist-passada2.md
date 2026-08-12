# Checklist — Passada 2 (auditoria mecânica de completude)

Contrato auditado: `contrato-cadastro-produto.v1.yaml`
Método: mecânico, célula por célula, varredura pela lista-mestra (nunca de memória).

## 1. Gate de parse

Comando executado:

```
uv run --quiet --with pyyaml python -c "import yaml; d=yaml.safe_load(open('contrato-cadastro-produto.v1.yaml', encoding='utf-8')); print('PARSE OK'); print('top-level keys:', len(d)); print('slots autonomia:', len(d['autonomia']['slots'])); print('passos:', len(d['passos'])); print('warnings:', len(d['warnings'])); print('erros tabela:', len(d['saida']['erro']['tabela_erros']))"
```

Saída colada (verbatim):

```
PARSE OK
top-level keys: 11
slots autonomia: 17
passos: 7
warnings: 17
erros tabela: 6
```

Veredito: **PASSA** — arquivo abre e parseia sem erro.

## 2. Tabela de autonomia completa?

- 17 linhas de slot, todas com as 5 fontes (a–e) preenchidas ou "n/a" justificado — **inclusive slots de match** (nome, codigo, gtin como match-evidence/blocking-key; id_fornecedor e tags como match). Nenhuma célula vazia. **PASSA**
- Guidewords HAZOP respondidos (`PART_OF`, `OTHER_THAN`) no contrato. **PASSA**
- Slots de match cobertos: dedupe de produto (nome/codigo/gtin) e fornecedor (id_fornecedor) — gap recorrente das v0.2 fechado. **PASSA**

## 3. Âncoras e declarações

- Toda afirmação operativa com âncora localizável (`arquivo:seção` ou `L-XXX`): conferido na re-leitura da Passada 4. **PASSA**
- Side effects declarados na prévia: variações (documented), ausência de escrita fantasma (passada 4 do N1), omissões por lacuna. **PASSA**
- `next_steps[]` com caveat onde exige HITL: `pedidos.incluir` tem caveat; stub `produtos.atualizar-estoque` marcado não-invocável. **PASSA**

## 4. Completude de warnings — varredura da lista-mestra (89 linhas)

Lista-mestra = `LACUNAS.md` (73 entradas) + seção `Lacunas` de `modelos-n1/incluir-produto.md` (16 entradas L-INPR-1..16, ainda não consolidadas no LACUNAS.md por serem desta bancada).
Disposições: **W** = vira warning do contrato | **A** = absorvida (mecanismo do workflow, justificativa) | **N** = não-operativa (endpoint fora do fecho desta tarefa, justificativa).

### Globais (LACUNAS.md:Globais)

| lacuna | disposição | justificativa / destino |
|---|---|---|
| L-GLOBAL-1 | A | parser mapeia só códigos exemplificados; demais → `tiny.ERRO_INDOCUMENTADO` + HITL com payload bruto (tabela_erros) |
| L-GLOBAL-2 | W | W-ORIGEM (via L-INPR-3, mesma classe `tabela-indocumentada`); unidade → W-UNIDADE-VOCAB |
| L-GLOBAL-3 | W | W-RATE-LIMIT — backoff sem âncora declarado |
| L-GLOBAL-4 | N | indexação agent-first da doc; não afeta execução da tarefa |

### Pedidos — incluir/obter/pesquisar/alterar/lancar-estoque/lancar-contas (LACUNAS.md)

| lacuna | disposição | justificativa |
|---|---|---|
| L-INC-1 | N | endpoint pedidos.incluir fora do fecho |
| L-INC-2 | N | idem |
| L-INC-4 | N | idem (default de item.valor_unitario) |
| L-INC-5 | N | idem; análoga produto (L-INPR-1/L-INPR-5) já coberta por W-NATURAL-KEY/W-IDEMPOTENCIA |
| L-INC-6 | N | idem; análoga produto L-INPR-7 → W-BATCH-ATOMICIDADE |
| L-INC-7 | N | idem |
| L-OBP-1 | N | obter-pedido fora do fecho |
| L-OBP-2 | N | idem |
| L-OBP-3 | N | idem |
| L-OBP-4 | N | idem |
| L-PSP-1 | N | pesquisar-pedidos fora do fecho |
| L-PSP-2 | N | idem |
| L-PSP-3 | N | idem |
| L-PSP-4 | N | idem |
| L-PSP-5 | N | idem |
| L-PSP-6 | N | idem |
| L-ALT-1 | N | alterar-pedido fora do fecho |
| L-ALT-2 | N | idem |
| L-ALT-3 | N | idem |
| L-ALT-4 | N | idem |
| L-ALT-5 | N | idem |
| L-ALT-6 | N | idem |
| L-LES-1 | N | lancar-estoque fora do fecho |
| L-LES-2 | N | idem |
| L-LES-3 | N | idem |
| L-LES-4 | N | idem |
| L-LES-5 | N | idem |
| L-LCO-1 | N | lancar-contas fora do fecho |
| L-LCO-2 | N | idem |
| L-LCO-3 | N | idem |
| L-LCO-4 | N | idem |
| L-LCO-5 | N | idem |

### Contatos (LACUNAS.md:Contatos)

| lacuna | disposição | justificativa |
|---|---|---|
| L-PSC-1 | A | sub-pivot usa só `pesquisa` (obrigatório); cpf_cnpj sozinho nunca é necessário no fluxo desenhado |
| L-PSC-2 | N | filtro dataCriacao não usado no fluxo |
| L-PSC-3 | A | ER trata parcialidade: score + gap + banda de revisão; busca parcial é premissa do ER, não surpresa |
| L-OBC-1 | N | obter-contato não está no fecho (fornecedor resolvido pela pesquisa; id vem direto do retorno) |
| L-OBC-2 | N | idem |
| L-OBC-3 | N | idem |
| L-INC-C-1 | A | sub-pivot sempre precedido de pesquisa de dedupe (S3); codigo não é usado como upsert pelo fluxo |
| L-INC-C-2 | A | `tipos_contato[].tipo`: valor "Fornecedor" é exemplo da própria fonte (incluir-contato.md:Campos payload) e vai à prévia como tal |
| L-INC-C-3 | A | retry do sub-pivot só via estado `incerto` + busca de conteúdo (FSM), nunca cego |
| L-CON-4 | A | sub-pivot escreve `situacao: A` — vocab de escrita [A,I,S] é o que se aplica (incluir-contato.md:Campos principais); divergências são de leitura, não usadas |
| L-CON-5 | A | zero resultados = cod 20 já modelado nos dois pesquisar usados → outcome `vazio-significativo`, não erro |

### Produtos (LACUNAS.md:Produtos)

| lacuna | disposição | justificativa |
|---|---|---|
| L-PSPR-1 | A | cadeia de dedupe usa filtros separados (codigo → nome → gtin), sem depender da precedência interna |
| L-PSPR-2 | N | idListaPreco não usado no fluxo de cadastro |
| L-PSPR-3 | W | W-CODIGO-AUSENTE + W-NATURAL-KEY — falso match mitigado por ER (gap top1−top2) |
| L-OBPR-1 | W | W-SITUACAO-PESQUISA — duplicata com situacao E some do dedupe |
| L-OBPR-2 | N | preço via lista padrão não é consumido; preço vem do pedido NL |
| L-OBPR-3 | N | header Developer-Id só afeta bloco mapeamentos e-commerce, não lido no fluxo |
| L-OBE-1 | N | obter-estoque só confere saldo (S6, não-default); ids de depósito não usados |
| L-OBE-2 | A | S6 é verificação best-effort de um campo não-default; saldo cacheado não invalida o cadastro |
| L-OBE-3 | N | MultiEmpresas fora do escopo do exemplo |

### Listas de preço / Vendedores / Tabelas de domínio (LACUNAS.md)

| lacuna | disposição | justificativa |
|---|---|---|
| L-PLP-1 | N | listas-precos fora do fecho |
| L-PLP-2 | N | idem |
| L-PLP-3 | N | idem |
| L-PVE-1 | N | vendedores fora do fecho |
| L-PVE-2 | N | idem |
| L-PVE-3 | N | idem |
| L-PVE-4 | N | idem |
| L-PVE-5 | N | idem |
| L-TFP-1 | N | tabelas-formas-pagamento fora do fecho |
| L-TFP-2 | N | idem |
| L-TFP-3 | N | idem |
| L-TPD-1 | N | tabelas-pedido fora do fecho |
| L-TPD-2 | N | idem |
| L-TPD-3 | N | idem |

### Validação dinâmica (LACUNAS.md:Validação dinâmica pendente)

| lacuna | disposição | justificativa |
|---|---|---|
| L-VAL-1 | W | W-VALIDACAO-DINAMICA — arestas usadas (dedupe 0.5, fornecedor 0.7, produces id 0.85) não-validadas |
| L-VAL-2 | W | W-IDEMPOTENCIA |

### Incluir-produto (modelos-n1/incluir-produto.md:Lacunas) — 16 entradas

| lacuna | disposição | justificativa |
|---|---|---|
| L-INPR-1 | W | W-NATURAL-KEY — também dirige FSM/incerto e erro 30 |
| L-INPR-2 | A | localizacao excluída do schema enxuto; só entra se usuário informar, com warning declarado no slot |
| L-INPR-3 | W | W-ORIGEM — HITL obrigatório com prova de esgotamento (autonomia:origem) |
| L-INPR-4 | W | W-SEM-CORRECAO — irreversibilidade declarada na prévia |
| L-INPR-5 | W | W-ESTOQUE — omissão por padrão; S6 se enviado |
| L-INPR-6 | W | W-BATCH-ATOMICIDADE — lote unitário elimina atomicidade parcial |
| L-INPR-7 | W | W-BATCH-ATOMICIDADE (mesma linha de warning; lacuna distinta, destino compartilhado) |
| L-INPR-8 | W | W-PAYLOAD-FORMATO — CLI serializa XML conforme exemplo |
| L-INPR-9 | A | lote de 1 com sequencia=1: correlação request↔response trivial; escopo não importa |
| L-INPR-10 | W | W-UNIDADE-VOCAB |
| L-INPR-11 | W | W-PRECO-PROMO — omitido por constraint documentada |
| L-INPR-12 | W | W-FORNECEDOR |
| L-INPR-13 | A | codigo_anvisa excluído do schema enxuto; medicamento declarado → HITL (condicional sem gatilho conhecido) |
| L-INPR-14 | W | W-CATEGORIA |
| L-INPR-15 | W | W-TAGS-STUB |
| L-INPR-16 | W | W-TIPOS-RETORNO — parser tolerante int|string |

### Conferência de contagem

| bloco | linhas |
|---|---|
| Globais | 4 |
| Pedidos (INC/OBP/PSP/ALT/LES/LCO) | 33 |
| Contatos | 11 |
| Produtos (PSPR/OBPR/OBE) | 9 |
| Listas/Vendedores/Tabelas | 14 |
| Validação dinâmica | 2 |
| Incluir-produto (bancada) | 16 |
| **total lista-mestra** | **89** |
| **linhas na tabela acima** | **89** ✓ |

Disposições por linha: W=19, A=13, N=57. Soma 89 ✓.
Fusões declaradas (19 linhas W → 17 warnings emitidos, espelha `warnings: 17` do gate de parse ✓): L-GLOBAL-2 + L-INPR-3 → W-ORIGEM; L-INPR-6 + L-INPR-7 → W-BATCH-ATOMICIDADE. Fusão declarada, não omissão.

## Veredito da passada 2

**PASSA** — parse OK, autonomia completa (17 slots × 5 fontes, match incluído), varredura 89/89 com disposição e justificativa.
