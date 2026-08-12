# Checklist — Passada 2 (auditoria mecânica de completude)

Contrato auditado: `candidato-v032/contrato-cadastrar-produto.v032.yaml`
Método: skill v0.3.2, Passada 2 — checklist mecânico, célula por célula, varredura pela lista-mestra (nunca de memória).

## 1. Gate de parse

Comando executado (venv isolado `.venv-parse` criado na pasta da bancada, pois o python do sistema é PEP 668 sem pyyaml):

```
$ .venv-parse/Scripts/python -c "import yaml; d=yaml.safe_load(open('candidato-v032/contrato-cadastrar-produto.v032.yaml', encoding='utf-8'))"
PARSE OK
top-level keys: 18
linhas autonomia (23 slots + guidewords): 24
passos: 6
warnings_operativos: 33
decisoes_sem_evidencia: 8
transicoes fsm: 10
codigos de negocio: 8
```

Histórico do gate: 1ª execução FALHOU (`ParserError: expected <block end>, but found '?'`, linha 323 — `guidewords:` como mapping dentro da sequência `autonomia`). Corrigido (virou item da sequência) e re-parseado → OK. Gate re-executado após cada edição da Passada 4 (3 correções) → OK final acima. O arquivo final é o que passou no gate.

## 2. Tabela de autonomia completa?

- 23 linhas de slot (incluindo famílias agrupadas: fiscais opcionais, livres opcionais, mídia/SEO — justificativa: células idênticas "n/a" para as 5 fontes, agrupamento declarado na própria linha) + 1 linha guidewords.
- Cobre slots de **valor E de match**: codigo/gtin (dedupe, match_role `unknown` → L-INPR-1), id_fornecedor (match de contato), kit (match de componentes), variacoes (grade).
- Célula vazia ou sem motivo: **nenhuma** — toda célula tem veredito ancorado ou "n/a" justificado.
- Guidewords HAZOP preenchidos (PART_OF / OTHER_THAN) na linha final de `autonomia`.

## 3. Completude de warnings — varredura linha por linha da lista-mestra

Lista-mestra = `tests/tiny/LACUNAS.md` (73 linhas de lacuna, incluindo L-INC-3 fundida) + seção `Lacunas` do modelo pivot `incluir-produto.md` (16 linhas, L-INPR-1..16) = **89 linhas**. A tabela abaixo tem exatamente 89 linhas. Disposições: **W** = vira `warnings[]` do envelope | **A** = absorvida (justificativa) | **N** = não-operativa (justificativa). 32 das 33 entradas de `warnings_operativos` do contrato são rastreadas aqui (a 33ª é L-WF-1, ver adendum ao final).

### LACUNAS.md — Globais (4)

| linha | disposição | justificativa / destino |
|---|---|---|
| L-GLOBAL-1 | W | `produtos.ERRO_CODIGO_DESCONHECIDO` (canal negócio) — tabela de códigos indocumentada |
| L-GLOBAL-2 | A | origem coberta por L-INPR-3; cidades/países fora do payload mínimo do sub-pivot |
| L-GLOBAL-3 | W | `META_SEM_RATE_LIMIT` — retries sem parâmetro documentado |
| L-GLOBAL-4 | N | indexação agent-first da doc; afeta descoberta (N1, já feita), não o runtime do workflow |

### LACUNAS.md — Pedidos: incluir (7)

| linha | disposição | justificativa |
|---|---|---|
| L-INC-1 | N | endpoint pedidos.incluir fora do fecho da tarefa cadastrar-produto |
| L-INC-2 | N | idem |
| L-INC-3 | N | linha-marcador "fundida em L-GLOBAL-2"; disposição via L-GLOBAL-2 (A) |
| L-INC-4 | N | fora do fecho (default de item.valor_unitario de pedido) |
| L-INC-5 | N | fora do fecho |
| L-INC-6 | N | fora do fecho |
| L-INC-7 | N | fora do fecho |

### LACUNAS.md — Pedidos: obter (4)

| linha | disposição | justificativa |
|---|---|---|
| L-OBP-1 | N | fora do fecho |
| L-OBP-2 | N | fora do fecho |
| L-OBP-3 | N | fora do fecho |
| L-OBP-4 | N | fora do fecho |

### LACUNAS.md — Pedidos: pesquisar (6)

| linha | disposição | justificativa |
|---|---|---|
| L-PSP-1..L-PSP-6 | N (6 linhas) | fora do fecho; nenhum parâmetro de pesquisar-pedidos é consumido pela tarefa |

### LACUNAS.md — Pedidos: alterar (6)

| linha | disposição | justificativa |
|---|---|---|
| L-ALT-1..L-ALT-6 | N (6 linhas) | fora do fecho |

### LACUNAS.md — Pedidos: lancar-estoque (5)

| linha | disposição | justificativa |
|---|---|---|
| L-LES-1 | N | depósito não é usado nesta tarefa (compõe L-OBE-1, também N) |
| L-LES-2..L-LES-5 | N (4 linhas) | fora do fecho |

### LACUNAS.md — Pedidos: lancar-contas (5)

| linha | disposição | justificativa |
|---|---|---|
| L-LCO-1..L-LCO-5 | N (5 linhas) | fora do fecho |

### LACUNAS.md — Contatos (11)

| linha | disposição | justificativa / destino |
|---|---|---|
| L-PSC-1 | N | fluxo de fornecedor resolve por nome; CPF/CNPJ isolado como filtro não é usado |
| L-PSC-2 | N | dataCriacao de contatos não é usada |
| L-PSC-3 | A | ER normaliza case/acentos no CLI sem assumir comportamento da busca (contrato `er.evidencias_produto`, análogo p/ contato) |
| L-OBC-1 | N | crt não entra no payload mínimo do sub-pivot |
| L-OBC-2 | N | pessoas_contato não usado |
| L-OBC-3 | N | idem |
| L-INC-C-1 | W (condicional) | `SUBPIVOT_CODIGO_UPSERT_DESCONHECIDO` — só se sub-pivot ativo |
| L-INC-C-2 | A | payload usa tipo "Fornecedor", valor exemplificado na fonte (incluir-contato.md:Campos) |
| L-INC-C-3 | W (condicional) | `SUBPIVOT_SEM_DEDUPE` + regra de incerto análoga |
| L-CON-4 | A | sub-pivot escreve situacao=A do vocab de escrita [A,I,S] documentado |
| L-CON-5 | A | outcome vazio-significativo modelado para ambas as pesquisas (cod 20) |

### LACUNAS.md — Produtos (9)

| linha | disposição | justificativa / destino |
|---|---|---|
| L-PSPR-1 | W | `DEDUPE_HEURISTICA` (pesquisa casa nome E código com a mesma string?) |
| L-PSPR-2 | N | idListaPreco não usado nesta tarefa |
| L-PSPR-3 | W | `DEDUPE_HEURISTICA` (sem filtro exato — falso match) |
| L-OBPR-1 | A | escrita aceita [A,I] documentado; candidato A sempre do vocab de escrita |
| L-OBPR-2 | N | preço retornado por obter não alimenta o pivot nesta tarefa |
| L-OBPR-3 | N | mapeamentos e-commerce (Developer-Id) não usados |
| L-OBE-1 | N | depósito não usado (compõe L-LES-1, de pedidos) |
| L-OBE-2 | W | caveat obrigatório no next_step `produtos.obter-estoque` do envelope |
| L-OBE-3 | W (condicional) | `ESTOQUE_MULTIEMPRESAS` — só se P6 ativa |

### LACUNAS.md — Listas de preço / Vendedores (8)

| linha | disposição | justificativa |
|---|---|---|
| L-PLP-1..L-PLP-3 | N (3 linhas) | fora do fecho |
| L-PVE-1..L-PVE-5 | N (5 linhas) | fora do fecho |

### LACUNAS.md — Tabelas de domínio (6)

| linha | disposição | justificativa |
|---|---|---|
| L-TFP-1..L-TFP-3 | N (3 linhas) | fora do fecho |
| L-TPD-1..L-TPD-3 | N (3 linhas) | fora do fecho (vocabs de situação de PEDIDO, não de produto) |

### LACUNAS.md — Validação dinâmica (2)

| linha | disposição | justificativa / destino |
|---|---|---|
| L-VAL-1 | W | `VALIDACAO_DINAMICA_PENDENTE` — toda aresta consumida tem confidence < 1 |
| L-VAL-2 | W | `IDEMPOTENCIA_NAO_VALIDADA` — coberto operacionalmente por dedupe + estado incerto |

### incluir-produto.md — Lacunas (16)

| linha | disposição | destino |
|---|---|---|
| L-INPR-1 | W | `DEDUPE_HEURISTICA` + regra do estado `incerto` (busca de conteúdo) |
| L-INPR-2 | W | `LOCALIZACAO_OMITIDA` |
| L-INPR-3 | W | `ORIGEM_TABELA_INDOCUMENTADA` + `ERRO_CODIGO_DESCONHECIDO` |
| L-INPR-4 | W | `SEM_COMPENSACAO` (destaque na prévia; pivot irreversível) |
| L-INPR-5 | W | `ESTOQUE_NAO_ENVIADO` / `SIDE_EFFECT_ASSUMIDO` |
| L-INPR-6 | A | lote N=1 (decisão de desenho declarada) + parser 2 camadas por registro |
| L-INPR-7 | A | lote N=1 torna o limite por chamada irrelevante |
| L-INPR-8 | A | serialização XML conforme exemplo documentado; JSON não inventado (decisão declarada) |
| L-INPR-9 | W | `SEQUENCIA_ESCOPO` (sequencia=1 sempre) |
| L-INPR-10 | W | `UNIDADE_VOCAB_ABERTO` (OWA; vocab observado via profiling) |
| L-INPR-11 | W | `PRECO_PROMOCIONAL_OMITIDO` |
| L-INPR-12 | W (condicional) | `FORNECEDOR_PRE_EXISTENCIA` |
| L-INPR-13 | W | `ANVISA_CONDICIONAL` |
| L-INPR-14 | W (condicional) | `CATEGORIA_CRIACAO_DESCONHECIDA` |
| L-INPR-15 | W (condicional) | `TAGS_STUB` |
| L-INPR-16 | A | parser tolerante int/string; variantes ancoradas, sem escolha |

**Contagem: 4+7+4+6+6+5+5+11+9+8+6+2+16 = 89 linhas ✔ (igual à lista-mestra)**

Adendum pós-Passada 3: a lacuna **L-WF-1** (descobribilidade — vocab legível mas não enumerável) NÃO consta na lista-mestra do N1; foi encontrada no estresse adversarial e entrou no contrato como linha extra de `warnings_operativos` (33 = 32 rastreadas desta tabela + L-WF-1). Registrada aqui para não inflar nem esconder a contagem.

## 4. Âncoras, side effects, next_steps

- Toda afirmação do contrato carrega âncora `arquivo:seção` (verificação por amostragem completa das seções escopo/autonomia/passos/fsm/er/saida/hitl: todas as linhas têm campo `ancora` ou referência inline L-*/arquivo).
- Side effects neutralizados por padrão e declarados: `estoque_atual` omitido, `preco_promocional` omitido, `localizacao` omitida, `tags` omitidas; variações/kit só sob NL explícito — todos listados em `passos.P4.side_effects_*` e na prévia (`hitl.previa.conteudo`).
- `next_steps[]`: 3 entradas; `produtos.obter-estoque` tem caveat (L-OBE-2); "produtos.alterar" marcado indisponível com caveat (L-INPR-4). Nenhum next_step exigente de HITL sem caveat.
- Gate humano: exatamente 1, antes do pivot (sub-pivot incluído na mesma prévia) — nenhum gate em passo reversível.
- Pergunta aberta: 1 única prevista (origem sem vocab observado), com prova de esgotamento registrada na tabela de autonomia.

## 5. Veredito da passada 2

CONCLUÍDA — parse OK, autonomia completa, 89/89 linhas da lista-mestra com disposição, âncoras verificadas.
