# Checklist — Passada 2 (auditoria mecânica de completude)

Contrato: `contrato-cadastro-cliente.v1.yaml` | Skill: v0.3.1
Método: checklist mecânico, célula por célula, sem criatividade.

## 1. Gate de parse

Comando e saída (colados):

```
$ uv run --with pyyaml python -c "import yaml; d=yaml.safe_load(open('contrato-cadastro-cliente.v1.yaml', encoding='utf-8')); print('PARSE OK'); print('top-level keys:', list(d.keys()))"
PARSE OK
top-level keys: ['contrato', 'kit', 'slots', 'passos', 'fsm', 'saida', 'warnings_operativos', 'decisoes_sem_evidencia', 'observabilidade']
```

Histórico: 1ª tentativa FALHOU (ParserError linha 48 — `tipos_contato[]` não citado em flow sequence). Corrigido citando o scalar; re-parse OK. (Falha de parse = não concluído, conforme skill-v031.md:Passada 2 — registrada e resolvida.)

## 2. Tabela de autonomia completa?

- Slots de valor: sequencia, nome, cpf_cnpj, tipo_pessoa, situacao, endereco/numero/complemento/bairro/cep, cidade, uf, pais, fone/celular/email, id_vendedor, tipos_contato[], codigo — **13 linhas, todas com as 5 classes preenchidas** (anclado ou "n/a — justificado"). Sem célula vazia.
- Slots de match: "cliente já cadastrado?" e "homônimos" — cobertos em `slots.slots_de_match` (fontes histórico/cadastro/busca direta preenchidas).
- Histórico por blocking-key: S2/SX usam cpf_cnpj como chave, nunca filtro parcial sozinho. ✔

## 3. Completude de warnings — varredura linha por linha da lista-mestra

Lista-mestra = `tests/tiny/LACUNAS.md` (73 linhas de lacuna) + seções `Lacunas` dos 16 modelos (conferidas por grep: idênticas às consolidadas, já deduplicadas em LACUNAS.md) + `modelos-n1/incluir-produto.md:Lacunas` (16 linhas L-INPR, ausentes de LACUNAS.md).
Disposições: **W** = vira `warnings[]` no contrato | **A** = absorvida por mecanismo do workflow (justificativa) | **N** = não-operativa nesta tarefa (justificativa).

### LACUNAS.md — Globais (4)

| linha | disposição | justificativa |
|---|---|---|
| L-GLOBAL-1 | W | erros não exemplificados → `contatos.ERRO_DESCONHECIDO` → HITL + warning |
| L-GLOBAL-2 | W | cidade/uf/pais sem tabela operável (stubs) → warning na prévia e no envelope |
| L-GLOBAL-3 | W | rate limits desconhecidos → backoff conservador declarado |
| L-GLOBAL-4 | N | llms.txt/indexação do portal não afeta execução da tarefa (metadado de descoberta, não de runtime) |

### Pedidos — incluir/obter/pesquisar/alterar/lancar-estoque/lancar-contas (33)

| linha | disposição | justificativa |
|---|---|---|
| L-INC-1 | N | pedido.incluir fora do kit (régua MECE: pivot de outra tarefa) |
| L-INC-2 | N | idem — chave de busca de cliente em pedido, não nesta tarefa |
| L-INC-3 | N | fundida em L-GLOBAL-2 (já W) |
| L-INC-4 | N | default_source de item de pedido — fora do fecho |
| L-INC-5 | N | idempotência de pedido.incluir — outro pivot |
| L-INC-6 | N | lote de pedidos — fora do fecho |
| L-INC-7 | N | async de pedidos — fora do fecho |
| L-OBP-1..4 (4) | N | obter-pedido fora do fecho de leituras desta tarefa |
| L-PSP-1..6 (6) | N | pesquisar-pedidos fora do fecho |
| L-ALT-1..6 (6) | N | alterar-pedido fora do fecho |
| L-LES-1..5 (5) | N | lancar-estoque fora do fecho |
| L-LCO-1..5 (5) | N | lancar-contas fora do fecho |

### Contatos (11)

| linha | disposição | justificativa |
|---|---|---|
| L-PSC-1 | W+A | warning + absorvida no desenho: `pesquisa`=nome sempre acompanha cpf_cnpj (S2) |
| L-PSC-2 | N | filtro `dataCriacao` não usado pelo workflow |
| L-PSC-3 | W | match por nome = evidência fraca → regra de ER (só cpf exato automa) + warning |
| L-OBC-1 | N | `crt` fora do schema enxuto; não lemos nem escrevemos crt |
| L-OBC-2 | N | `pessoas_contato[]` fora do schema enxuto |
| L-OBC-3 | N | campo `contatos` (string) fora do schema enxuto |
| L-INC-C-1 | W+A | warning + absorvida: `codigo` omitido do payload (D5); dedupe só por pesquisa |
| L-INC-C-2 | W | tipos_contato sem tabela → 'Cliente' como exemplo documentado com proveniência |
| L-INC-C-3 | W+A | warning + absorvida: estado `incerto` com busca de conteúdo (SX) |
| L-CON-4 | W+A | warning + absorvida: escrita usa enum documentado [A,I,S]; leitura não compara vocabs |
| L-CON-5 | A | zero resultados = erro 20 já modelado como outcome `vazio-significativo` (S2, SX) — mecanismo implementado |

### Produtos — pesquisar/obter/obter-estoque (9)

| linha | disposição | justificativa |
|---|---|---|
| L-PSPR-1..3 (3) | N | produtos fora do fecho desta tarefa |
| L-OBPR-1..3 (3) | N | idem |
| L-OBE-1..3 (3) | N | idem |

### Listas de preço / Vendedores (8)

| linha | disposição | justificativa |
|---|---|---|
| L-PLP-1..3 (3) | N | listas-precos fora do fecho (id_lista_preco não entra no schema enxuto) |
| L-PVE-1 | W | busca parcial de vendedor não afirmada → match de vendedor é evidência fraca (S2b) |
| L-PVE-2 | A | bloco de erros ausente: S2b trata qualquer não-OK como "não resolvido" + declara na prévia |
| L-PVE-3 | N | tipo de `codigo` de vendedor irrelevante: workflow só consome `id` |
| L-PVE-4 | N | `situacao` de vendedor não é filtrada pelo workflow |
| L-PVE-5 | W+A | warning + absorvida: zero-resultados de vendedor = "não resolvido", nunca assumido erro 20 |

### Tabelas de domínio (6)

| linha | disposição | justificativa |
|---|---|---|
| L-TFP-1..3 (3) | N | formas de pagamento são de pedido — fora do fecho |
| L-TPD-1..3 (3) | N | tabelas-pedido fora do fecho |

### Validação dinâmica (2)

| linha | disposição | justificativa |
|---|---|---|
| L-VAL-1 | W | arestas usadas (pesquisar→obter 0.85; incluir→obter 0.85; vendedores→incluir 0.7; incluir→pedidos 0.5) não validadas → warning |
| L-VAL-2 | W+A | idempotência de incluir-contato pendente → warning + SX-incerto |

### incluir-produto.md (modelos-n1) — L-INPR-1..16 (16)

| linha | disposição | justificativa |
|---|---|---|
| L-INPR-1..16 (16) | N | incluir-produto é pivot de OUTRA tarefa (régua MECE); nenhuma aresta deste modelo alimenta cadastro-cliente. Exceção de uso: o exemplo do cod 30 em incluir-produto fundamenta a regra de código polissêmico em `contatos.ERRO_DESCONHECIDO` (cross-reference, não operação) |

**Conferência de contagem:** 4 + 33 + 11 + 9 + 8 + 6 + 2 + 16 = **89 linhas na lista-mestra; 89 linhas na tabela** (faixas "X..Y" contadas item a item). Disposições: 13 linhas com W, 2 linhas só-A (L-CON-5, L-PVE-2), 74 linhas N. 13 + 2 + 74 = 89. ✔
Nota pós-passada-4: o contrato tem **12 itens** em `warnings_operativos` — os 10 originais (cobrindo as 13 refs W da lista-mestra) + 2 warnings nascidos de achados da passada 3 (W-dedupe-grafia, ref L-PSC-1+L-PSC-3 já contadas; W-correcao-pos-inclusao, ref GRAFO.md:Stubs — achado de desenho, não linha da lista-mestra).

## 4. Âncoras, side effects, next_steps

- Toda afirmação operativa tem âncora `arquivo:seção` no contrato (campo `ancora` por passo/slot/erro). ✔
- Side effects: pivot não tem side effects de prosa documentados; o único documentado (validação por registro sob status global OK) virou mecanismo (`parser_2_camadas` em S5) e é declarado na prévia. Não há `atualizar_cliente`/marcadores neste endpoint (isso é de pedido.incluir — fora do escopo). ✔
- `next_steps[]`: obter-contato e pesquisar sem caveat (reads); pedidos.incluir com `caveat` HITL obrigatório (pivot de outra tarefa). ✔
- "verificacao_adversarial: pendente externa" registrado no contrato. ✔
