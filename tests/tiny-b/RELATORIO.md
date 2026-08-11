# RELATORIO — braço B (A/B v3.3exp): dependências do "criar pedido" (Tiny v2)

> Executor: 1 agente (braço B). Método: skill estável `modelar-api-agent-first` + spec v3.2 + os 6 patches da `modelar-api-agent-first-v33exp`. Fontes: exclusivamente `tests/tiny/fontes/` (congeladas) + `LINKS.md` como índice. Nenhum acesso à web, nenhum conhecimento externo sobre Tiny/Olist, nenhum arquivo do braço A lido.

## 1. Entregas

- `modelos/*.md` — 16 modelos (um por endpoint), estrutura ODG embutida (nó, arestas, metadados por campo/endpoint, lacunas locais).
- `GRAFO.md` — 16 nós + 13 stubs externos + 52 arestas deduplicadas.
- `LACUNAS.md` — 7 divergências intra-fonte (A1–A7), 3 tabelas indocumentadas (B1–B3), 5 de erros (C), 6 de idempotência/pré-condição (D), 12 de comportamento (E), 4 de inventário (F), 3 de grafo (G).
- Este relatório.

## 2. Método executado

1. **Etapa 0 (inventário):** superfície agent-first checada nas fontes congeladas — `llms.txt` e `nav-v2.txt` lidos; cobertura do llms.txt verificada (Patch 2, ver §4). Os 16 alvos confirmados na nav v2. Renders `.md` oficiais usados como base de extração (Patch 1); HTML congelado mantido como fonte de auditoria (não necessitado — renders completos).
2. **Etapa 1, passadas 1–2:** matches estruturais (nome+tipo 0.85) e naming (0.7) sobre os campos das tabelas dos renders. Passada 3 (embeddings) **não executada** — sem runtime de embeddings no ambiente; pares não resolvidos caíram na passada 4 (ver §6).
3. **Etapa 1, passada 4 (prosa):** leitura das notas/observações de **todas** as 16 páginas; obrigatória para os 6 endpoints de escrita (incluir-pedido, alterar-pedido, lancar-estoque, lancar-contas, incluir-contato — e nenhum outro de escrita no escopo... na prática 5 writes + incluir-contato = 5 write + tabelas read). Produziu as arestas `writes` (atualizar_cliente, marcador fantasma, baixa de estoque, contas a receber), constraints IDL e errors.
4. **Patch 6 (estabilidade solo):** (a) extração das afirmações de prosa de todos os endpoints com âncoras, durante a escrita dos modelos; (b) **depois de terminada a extração geral**, re-derivação de cada afirmação re-lendo a âncora na fonte congelada via grep (`atualizar_cliente`, "Marcadores não encontrados", "Ao menos um parâmetro", "substitui completamente", "baixa automática", "Developer-Id", vocabs de situacao/frete etc.) — **nunca re-lendo os modelos**; (c) confronto. Resultado: **~40 âncoras verificadas, 100% localizáveis, 0 oscilações** — nenhuma afirmação rebaixada a lacuna por instabilidade. Detalhe operacional: dois greps iniciais falharam por causa do escape `\_` do markdown (`atualizar\_cliente`); repetidos com padrão correto, confirmaram as âncoras.
5. **Amostragem (QA v3.2):** a verificação Patch 6 re-leu âncoras em **16/16 fontes** (≥10%, mín. 3 — excedido).
6. **Auditoria adversarial: pendente externa** — registrada em todos os artefatos; não me auto-auditei além do acima.

## 3. Estatísticas

**Arestas (52 únicas):**

| evidence.kind | confidence | n |
|---|---|---|
| schema-match (nome+tipo) | 0.85 | 13 |
| naming-heuristic | 0.7 | 21 |
| doc-note (prosa) | 0.5 | 18 |
| runtime-trace (validated) | 1.0 | 0 |

| tipo | n |
|---|---|
| consumes/produces | 39 |
| writes | 4 (incluir→contato, incluir→marcadores, lancar-estoque→saldo, lancar-contas→contas a receber) |
| sequence | 9 |

**Lacunas:** 45 entradas deduplicadas (A7+B3+C5+D6+E12+F4+G3) + 52 arestas <1.0 pendentes de validação dinâmica (G1). Classificações novas: 7 `divergencia-intra-fonte`, 3 `tabela-indocumentada`.

**Afirmações de prosa (passada 4):** ~40 extraídas com âncora; 100% re-localizadas na verificação; 0 instáveis. Proveniência dos metadados: esmagadoramente `documented` (tabelas + notas); `inferred` apenas em: idempotência de leituras (trivial), idempotent do alterar (full replace), constraint AtLeastOne do item de pedido (G2), defaults (`default_source` sempre aponta para endpoint produtor documentado).

**Completude (checklist enforced):** 6/6 endpoints de escrita com `risk`, `semantics`, `errors`, `constraints` — preenchidos ou com lacuna registrada (alterar/lancar-*/tabelas têm `errors` como lacuna, não inventado).

## 4. Como cada um dos 6 patches mudou a execução

- **Patch 1 (probe `<url>.md`):** decisivo. As fontes congeladas já continham o render markdown oficial por página ao lado do HTML — usei os `.md` como base de extração integral (tabelas limpas, sem scraping de HTML de 300–800 KB/página). O HTML ficou como fonte de auditoria e não foi necessário. Sem o patch, eu teria raspado HTML à custa de ~10× mais tokens.
- **Patch 2 (cobertura do llms.txt):** evitou um erro de fonte. O `llms.txt` congelado é da **API v3** (`/api-reference/...`, "Olist ERP API v3", specs swagger v3). Verifiquei os 16 alvos contra o índice: **0/16 cobertos** (são v2, `/api-v2/...`). Conclusão registrada: llms.txt inválido como superfície para estes alvos; caí para os probes seguintes (renders `.md` por página). Cobertura registrada em LACUNAS.md (F3). Bônus: o índice v3 confirma a existência de contrapartes v3 (não usado — fora de escopo).
- **Patch 3 (`AtLeastOne`):** aplicado 1×, exatamente onde a doc o diz: pesquisar-pedidos ("(1) Ao menos um parâmetro de pesquisa deve ser informado" sobre 14 campos). Sem o patch eu teria forçado `relational` genérico. Nos demais pesquisar, `pesquisa` é obrigatória sozinha — não há AtLeastOne (distinção preservada). Uma 2ª ocorrência candidata (`item.id_produto`⊕`item.codigo` no incluir) ficou como `inferred` + lacuna G2, porque a doc não a declara — o patch não autoriza inventar constraint.
- **Patch 4 (`divergencia-intra-fonte`):** gerou as 7 lacunas A1–A7, o bloco mais rico do LACUNAS.md. A regra "nunca escolher variante silenciosamente" foi crítica no vocab de `situacao` do pedido: 4 grafias em 4 páginas (8 valores formais, "aprovado", "Atendido", "aberto"/"aprovado"). Sem o patch, eu provavelmente teria adotado a lista de 8 do obter-pedido como verdade e perdido "Atendido" e a divergência de case — que é exatamente o tipo de armadilha que quebra um agente operando a API.
- **Patch 5 (`tabela-indocumentada`):** reclassificou o que seria "lacuna externa" genérica: as duas páginas de tabelas (formas-pagamento, pedido) **existem mas não têm schema de retorno** — só prosa exemplificativa ("Retorna... como:"). Vocab de `forma_pagamento` e `situacao` virou B1/B2 com os dois endpoints marcados como candidatos a validação dinâmica (uma chamada real revela o enum — o que muda o plano da fase 2: priorizar essas 2 chamadas).
- **Patch 6 (estabilidade solo com distância de contexto):** estruturei o trabalho em duas fases — extrair tudo com âncoras primeiro, verificar depois re-lendo só as âncoras na fonte (grep), nunca os modelos. 40/40 estáveis. Registro honesto: a variante multiagente (3 extrações independentes, mediana) segue mais forte — aqui a "independência" é simulada por distância temporal e proibição de re-ler o próprio texto; um viés de leitura sistemático meu passaria pelas duas fases. O grep como verificador ajudou (é mecânico, não reinterpreta), mas só confirma que a âncora existe — não que minha paráfrase é fiel.

## 5. Custo estimado (tempo/tokens por fase)

| fase | tempo (min) | tokens in/out (est.) | observação |
|---|---|---|---|
| Leitura de método (briefing, AGENTS, skill estável+exp, spec v3.2) | ~5 | ~12k in | 4 documentos |
| Etapa 0 (llms.txt, nav-v2, LINKS) | ~3 | ~15k in | cobertura Patch 2 |
| Leitura das 16 fontes `.md` | ~25 | ~115k in | incluir-pedido (760 linhas) e obter-pedido (536) dominam |
| Escrita dos 16 modelos | ~50 | ~70k out | 1–2 por resposta; incluir-pedido o mais caro (~15k out) |
| Verificação Patch 6 (greps de âncora) | ~8 | ~6k in | 13 greps, 100% hits |
| GRAFO + LACUNAS | ~15 | ~20k out | dedup manual das 52 arestas |
| RELATORIO | ~8 | ~5k out | este arquivo |
| **Total** | **~115 min** | **~150k in / ~95k out** | 1 agente, 0 subagentes |

## 6. O que a skill ainda não cobre (gaps observados)

1. **Mix de versões da API na mesma doc.** llms.txt v3 + nav v2 no mesmo portal. O Patch 2 cobre "alvo fora do índice", mas não orienta o contrário: quando a superfície agent-first cobre uma *versão diferente* da API dos alvos, vale registrar a contraparte como dado (shadow/par) ou ignorar? Decidi ignorar (escopo), mas foi decisão minha, não da skill.
2. **Passada 3 sem runtime de embeddings.** A skill assume a ferramenta; executor solo em ambiente cru não tem como rodá-la. Falta um fallback normativo ("sem embeddings, pares não resolvidos vão para passada 4" — foi o que fiz, por conta própria).
3. **Escape de markdown nas âncoras.** As tabelas do render escapam `_` como `\_`; um auditor (ou o próprio Patch 6) que busca o trecho literal "como o usuário lê" não acha. Sugestão: a regra de âncora deveria dizer "cite o texto desescapado + indique a tabela", ou aceitar ambas as formas.
4. **Erros que só existem em exemplos.** Vários `errors` vêm de blocos "Exemplos de retorno", não de tabela normativa. Tratei como `documented`, mas a spec não distingue "documentado em tabela" de "documentado em exemplo" — a força probatória é diferente (ex.: `nome_vendedor` tipo `int` vs exemplo string, A6, é justamente um conflito tabela↔exemplo).
5. **Campos de response com `required` declarado** (`data_atualizacao` "obrigatório" no obter-contato) — a ontologia de slots não diz como marcar required em campo de saída, nem o que significa (sempre presente? presente mas vazio? o exemplo mostra `""` em vários).
6. **Self-edges e edges de sequence.** `produtos.obter → produtos.obter` (kit/variação-pai) e os vários `sequence` (estornos, pré-checagem de estoque) não têm regra de confidence própria — usei naming 0.7 / doc-note 0.5 por analogia. A tabela de confidence não cobre `sequence`.
7. **Stubs sem evidência de existência.** A regra v3.2 exige link de navegação para stub externo — ótimo — mas não diz o que fazer com a referência que *deveria* ter nó e não tem (meu caso: `id_deposito` sem endpoint de depósitos na nav). Virei lacuna G3; poderia ser normativo.
8. **Dedup de arestas bidirecionais** (produtor↔consumidor vistos dos dois lados, meu caso 6 vs 52 do GRAFO) — o linter deveria normatizar "uma aresta por (from,to,type,field)"; resolvi manualmente.
9. **Constraint entre parâmetro e valor de outro campo** (`crt` desconsiderado se `tipo_pessoa="F"`; campos pessoais só para "F") — usei `relational`, mas a taxonomia IDL não tem "aplicável-condicional"; `AtLeastOne` (Patch 3) não cobre esse caso.

## 7. Pendências declaradas

- Auditoria adversarial: **pendente externa** (orquestrador dispara; afirmação sem âncora localizável deve ser removida e virar lacuna).
- Validação dinâmica (fase 2): prioridade 1 = `tabelas.pedido.php` e `tabelas.formas.pagamento.php` (resolvem B1/B2 e parcialmente A1); prioridade 2 = idempotências D1–D3; depois as 52 arestas.
- Passada 3 (embeddings): não executada — se o orquestrador quiser cobertura formal das 4 passadas, rodar com runtime próprio sobre os pares com confidence ≤0.7.
