# Pesquisa I — Engenharia reversa do caso `pedido.criar` (do modelo N1 real)

> **Frente I da Onda 3 de pesquisas do Núcleo 2 (2026-08-11).** Missão: derivar o workflow de negócio "criar pedido" na mão, passo a passo, a partir do material real que o Núcleo 1 produziu para o Tiny v2 (16 modelos em `tests/tiny/modelos/`, grafo em `tests/tiny/GRAFO.md`, 73 lacunas em `tests/tiny/LACUNAS.md`), aplicando as metodologias já validadas nas frentes B (Helland, FSM, confirmação única, idempotência emulada) e E (ER 3 bandas, gap top1−top2, OWASP 4 níveis). O objetivo não é desenhar bonito — é **extrair requisitos concretos para a spec do N2 que só aparecem olhando um caso real**.
>
> Convenção: toda afirmação sobre a API cita `arquivo:seção` do material local; afirmações metodológicas citam a pesquisa da Onda 1/2 que as validou. Inferências marcadas `[inferência do pesquisador]`. O que os modelos não dizem vira **lacuna explícita**, nunca suposição (regra do projeto).
>
> **Comparação com o esboço artesanal:** `casos/tiny/pedido.criar.md` é tratado como hipótese anterior — a seção 9 compara o que ele acertou, o que ele não podia ver e o que os modelos respondem às suas 3 decisões abertas.

---

## 1. O workflow completo, passo a passo (com as fontes de cada passo)

Entrada presumida (a mesma do esboço, `casos/tiny/pedido.criar.md:Entrada`): linguagem natural tipo `"cliente": "Fabiana", "itens": [{"descricao": "sacola kraft 30x40", "qtd": 500}]`. Nenhum id interno é conhecido no início — **todo identificador precisa ser resolvido por busca**, porque o payload de escrita exige dados resolvidos (`cliente.nome` + `itens[].item.{descricao,unidade,quantidade,valor_unitario}` obrigatórios — `modelos/incluir-pedido.md:Campos (request)`).

### Fase A — resolução de entidades (tudo leitura)

**Passo A1 — resolver o cliente** → `tiny.v2.contatos.pesquisar` (POST `/api2/contatos.pesquisa.php`).
- Parâmetro `pesquisa` é **obrigatório** e é busca parcial ("Nome ou código **(ou parte)** do contato") — `modelos/pesquisar-contatos.md:Parâmetros (request)`.
- Filtros adicionais com papel de chave exata: `cpf_cnpj` (match_role `blocking-key`), `idVendedor` — mesmo arquivo.
- Retorno por candidato: `id`, `codigo`, `nome`, `fantasia`, `tipo_pessoa`, `cpf_cnpj`, endereço completo, `email`, `fone`, **`id_lista_preco`**, `id_vendedor`, `nome_vendedor`, `situacao` ("Ativo"/"Excluido") — `modelos/pesquisar-contatos.md:Campos (response)`. A lista de preço do cliente vem **na própria pesquisa** — não é preciso obter o contato para sabê-la.
- **Zero resultados é ERRO (codigo_erro 20)**, não lista vazia — `modelos/pesquisar-contatos.md:Metadados errors`. O branch "cliente não existe" chega como erro, não como resultado (detalhe na seção 6.1).
- Três desfechos (aplicando ER 3 bandas, frente B §2.1 / frente E §3):
  - **1 candidato, banda auto** → segue com `contato.id` + `codigo`.
  - **ambíguo** (gap top1−top2 pequeno, frente E §3.1) → HITL de match com candidatos + evidência (seção 3.3).
  - **zero (erro 20)** → HITL propondo cadastro → passo A1b.

**Passo A1b (condicional) — cadastrar o cliente** → `tiny.v2.contatos.incluir` (POST `/api2/contato.incluir.php`).
- É o desfecho documentado do erro 30 de incluir-pedido ("Cliente ... não encontrado" → "pesquisar contato ou incluir antes") — `modelos/incluir-pedido.md:Metadados errors`; `modelos/incluir-contato.md:semantics.when_to_use`.
- Obrigatórios: `sequencia`, `nome`, `situacao` (enum de escrita [A,I,S]) — `modelos/incluir-contato.md:Campos (payload)`.
- **Armadilha real**: validação é POR REGISTRO — `status` global pode vir "OK" com `registros[].registro.status = "Erro"` (documentado, exemplo "Erro - Dados inválidos") — `modelos/incluir-contato.md:Metadados side_effects`. O workflow precisa checar os dois níveis (seção 6.2).
- Retorna `contato.id` (aresta schema-match 0.85 para obter-contato — `GRAFO.md:Arestas confidence 0.85`).

**Passo A2 — enriquecer o cliente** → `tiny.v2.contatos.obter` (POST `/api2/contato.obter.php`) com o `id` resolvido.
- Papel documentado: "pré-preencher payload de pedido, validar lista de preço/vendedor do cliente" — `modelos/obter-contato.md:semantics.when_to_use`. Aresta `produces (default_source) cliente.*` para pedidos.incluir — `GRAFO.md:Arestas confidence 0.5` ("registros encontrados carregam dados adicionais do banco").
- Produz: endereço completo (10+ campos que o payload do pedido aceita em `cliente.*`), `cpf_cnpj`, `tipo_pessoa`, `id_lista_preco`, `id_vendedor` — `modelos/obter-contato.md:Campos (response)`.
- Erro 32 "Contato não localizado" cobre o caso de cadastro excluído entre a pesquisa e o obter — mesmo arquivo, `errors`.
- `[inferência do pesquisador]`: se A1 já trouxe tudo que o payload precisa (endereço vem na pesquisa), A2 é **opcional** — mas é a única fonte de `ie`, `email_nfe`, `limite_credito` e da `situacao` no vocab de leitura. Manter como passo condicional: executar só se faltar campo que o payload vai usar.

**Passo A3 — histórico do cliente (fonte de defaults)** → `tiny.v2.pedidos.pesquisar` (POST `/api2/pedidos.pesquisa.php`).
- Filtros utilizáveis: `cliente` ("Nome ou código do cliente **(busca parcial)**", match-evidence), `cpf_cnpj` (blocking-key), `dataInicial/dataFinal`, `situacao`, `numeroEcommerce` — `modelos/pesquisar-pedidos.md:Parâmetros (request)`. Constraint: **ao menos um parâmetro** é obrigatório (nota (1), mesmo arquivo).
- Para histórico **do candidato certo** (desempate de homônimos), o filtro correto é `cpf_cnpj` do candidato, não `cliente` — o filtro `cliente` é busca parcial por nome e não desambigua duas Fabianas. Derivação direta dos match_roles de `modelos/pesquisar-pedidos.md:Parâmetros` — `[inferência do pesquisador]` quanto ao uso para desempate (os modelos não dizem para que serve o filtro).
- Retorno é subconjunto (id, numero, data, nome, valor, vendedor, situacao) — `modelos/pesquisar-pedidos.md:Campos (response)`. Para extrair defaults de pagamento/frete/lista, obter o pedido mais recente via `tiny.v2.pedidos.obter`, que retorna `forma_pagamento`, `meio_pagamento`, `condicao_pagamento`, `frete_por_conta`, `forma_envio`, `valor_frete`, `id_lista_preco`, `id_vendedor` — `modelos/obter-pedido.md:Campos (response)`.
- **Lacuna que pesa aqui**: L-PSP-4 — pesquisar-pedidos não tem nenhum exemplo de erro documentado; não se sabe se "cliente sem histórico" vem como erro 20 (padrão contatos/produtos) ou lista vazia (`LACUNAS.md:Pedidos — pesquisar-pedidos`, L-CON-5 registra a dúvida explicitamente). O workflow deve aceitar **as duas formas** como "sem histórico" (requisito R2, seção 7).

**Passo A4 — tabela de preço do cliente** (ordem de precedência derivada das arestas):
1. `contato.id_lista_preco` (já veio em A1/A2) — arestas `contatos.pesquisar/obter → listas-precos.pesquisar` e `listas-precos.pesquisar → pedidos.incluir` (`GRAFO.md:Arestas confidence 0.7`).
2. Se ausente: `id_lista_preco` do último pedido (A3 + obter-pedido).
3. Validar a existência da lista via `tiny.v2.listas-precos.pesquisar` — único pesquisar do escopo com `pesquisa` **opcional** (listagem total possível) — `modelos/pesquisar-listas-precos.md:Parâmetros (request)`.
- Lacuna: L-PLP-3 — zero resultados de listas-precos não documentado (`LACUNAS.md:Listas de preço`).

**Passo A5 — resolver cada item** → `tiny.v2.produtos.pesquisar` (POST `/api2/produtos.pesquisa.php`) por item da entrada.
- `pesquisa` obrigatório, busca parcial por nome/código — `modelos/pesquisar-produtos.md:Parâmetros (request)`. Blocking-keys disponíveis: `gtin`, `idListaPreco`, `idTag`.
- **Passar `idListaPreco` (do passo A4) na própria pesquisa**: o retorno traz `preco`/`preco_promocional` **"calculados conforme lista informada"** — `modelos/pesquisar-produtos.md:Parâmetros (request)` + `default_source` modelado (provenance `inferred`, "candidato forte; a doc não afirma que pedido.incluir aplica a lista" — L-INC-4). É o mecanismo concreto para resolver `item.valor_unitario` (obrigatório no payload) **antes do pivot**, sem depender do servidor calcular.
- Retorno por candidato: `id`, `nome`, `codigo`, `preco`, `preco_promocional`, `unidade`, `gtin`, **`tipoVariacao` [N,P,V]**, `situacao` — `modelos/pesquisar-produtos.md:Campos (response)`.
- Zero resultados = erro 20 (documentado) — mesmo arquivo, `errors`.
- **Segundo nível de resolução**: se o match cair em produto `tipoVariacao = "P"` (pai), o item do pedido precisa do id **da variação**, não do pai → `tiny.v2.produtos.obter` retorna `variacoes[].variacao.{id,codigo,preco,grade[]}` — `modelos/obter-produto.md:semantics.when_to_use` ("tipoVariacao=P exige id da variação") e `Campos (response)`. O esboço artesanal não previa este nível.
- Lacunas que afetam o match: L-PSPR-1 (`pesquisa` casa nome E código com a mesma string? — risco de a query "30x40" casar com o `codigo` de outro produto), L-PSPR-3 (sem filtro de código exato — falso match possível) — `LACUNAS.md:Produtos`.

**Passo A6 — pré-checagem de estoque** → `tiny.v2.produtos.obter-estoque` (POST `/api2/produto.obter.estoque.php`) por produto resolvido.
- Motivação documentada: incluir-pedido rejeita com erro 30 "Produto ... sem estoque disponível", e a ação modelada é "consultar saldo antes de incluir" — `modelos/incluir-pedido.md:Metadados errors`; `modelos/obter-estoque.md:semantics.when_to_use`. Aresta `sequence` incluir→obter-estoque — `GRAFO.md:Arestas confidence 0.5`.
- Retorna `saldo` total e por depósito — `modelos/obter-estoque.md:Campos (response)`.
- Lacunas: L-OBE-1 (depósitos vêm com `nome` **sem id** — lancar-estoque exige `id_deposito`), L-OBE-2 (saldo em tempo real ou cacheado? — a pré-checagem pode mentir), L-OBE-3 (pré-condição de configuração MultiEmpresas) — `LACUNAS.md:Produtos`.
- `[inferência do pesquisador]`: comparar `saldo ≥ quantidade` do item e, se insuficiente, **não abortar** — marcar o item na prévia de confirmação como "sem estoque confirmado" e deixar o humano decidir (o erro 30 do pivot é a rede de segurança). Decisão de desenho a validar em bancada.

**Passo A7 — vocabs de pagamento e frete** → `tiny.v2.tabelas.formas-pagamento` e `tiny.v2.tabelas.pedido`.
- `forma_pagamento` do payload exige "Código conforme tabela de formas" (aresta vocab 0.5 — `modelos/incluir-pedido.md:Campos (request)`); o endpoint de tabela existe mas **seu retorno é indocumentado** (sem tabela nem exemplo) — `modelos/tabelas-formas-pagamento.md:Campos (response)`, L-TFP-1. Idem `situacao`/`forma_envio` via tabelas-pedido — `modelos/tabelas-pedido.md:Campos (response)`, L-TPD-1.
- Consequência: **o enum de forma_pagamento não é fechável a partir da doc** — o workflow não pode enumerar as opções com confiança. Fontes alternativas de vocab, por ordem: (a) histórico do cliente (A3: `forma_pagamento` do último pedido — `modelos/obter-pedido.md:Campos (response)`); (b) HITL. `[inferência do pesquisador]`: chamar o endpoint de tabela em runtime e tratar o retorno como descoberta dinâmica é viável (o endpoint existe e é read-only), mas o schema só será conhecido na validação dinâmica — até lá, o parser deve ser tolerante (requisito R8, seção 7).

### Fase B — prévia, confirmação, pivot

**Passo B1 — montar a prévia** (o "terraform plan" do caso — frente E §5.1): agrega tudo que as fases A resolveram + origem de cada valor (informado / inferido-do-histórico / calculado-pela-lista / match-auto / match-HITL). Payload concreto na seção 4.

**Passo B2 — confirmação única** → estado `aguardando_hitl`. Um gate só, antes da única escrita sem compensação direta (padrão validado na frente E §5: terraform plan→apply, CFN change sets, GOV.UK check-answers, LangGraph interrupt). Disposições da rejeição: `rejeitar` / `corrigir <slot>` / `trocar candidato` (frente E §6).

**Passo B3 — PIVOT: incluir o pedido** → `tiny.v2.pedidos.incluir` (POST `/api2/pedido.incluir.php`).
- **Gerar e enviar `numero_pedido_ecommerce`** com uma chave determinística do workflow (ex.: `n2-<uuid da execução>`). É a única âncora de dedupe que a API documenta: duplicata é **rejeitada** com erro 30 "Pedido com número ... já existe", e a ação modelada é "obter o pedido existente em vez de re-incluir" — `modelos/incluir-pedido.md:Metadados errors`. É a idempotência emulada da frente B §4.1 concretizada: o Tiny não tem `Idempotency-Key`, mas tem uma chave de negócio com constraint de unicidade. `[inferência do pesquisador]`: usar `numero_pedido_ecommerce` como idempotency-key de fato — os modelos só documentam a rejeição de duplicata, não que o campo foi pensado para isso; e L-INC-1 (efeito de combinar `id_ecommerce`/`ecommerce`) recomenda enviar **só** `numero_pedido_ecommerce`, sem os campos irmãos.
- **Decidir `cliente.atualizar_cliente` explicitamente**: o default documentado é "S" — incluir o pedido **reescreve o cadastro do cliente** com o que estiver no payload ("Por padrão, os dados do cliente são atualizados" — `modelos/incluir-pedido.md:Campos (request) Cliente` + aresta `writes` 0.5 em `GRAFO.md:Arestas confidence 0.5`). `[inferência do pesquisador]`: o workflow deve enviar `atualizar_cliente = "N"` por padrão (escrita colateral não solicitada num cadastro que pode ter dados melhores que os do payload) e declarar isso na prévia — o esboço artesanal não via este efeito.
- Idem `marcadores[].marcador.descricao`: "cria novo se não existir" (`modelos/incluir-pedido.md:Campos (request) Marcadores`) — não enviar marcadores no piloto.
- **Enviar 1 pedido por chamada.** O endpoint aceita lote (retorno é lista de registros; L-INC-6 — tamanho máximo indocumentado) e a validação é por registro (mesma estrutura de incluir-contato). `[inferência do pesquisador]`: lote de 1 elimina a classe inteira de erro parcial — `registros[]` vira sempre 1 registro, dedupe e read-after-write ficam triviais.
- Checar **os dois níveis** do retorno: `retorno.status` e `retorno.registros[].registro.status` (estrutura documentada — `modelos/incluir-pedido.md:Campos (response)`).
- Sucesso produz `pedido.id` e `pedido.numero` — `modelos/incluir-pedido.md:Nó produces`; arestas schema-match 0.85 para obter/alterar/lancar-* (`GRAFO.md:Arestas confidence 0.85`).

**Passo B4 — read-after-write** → `tiny.v2.pedidos.obter` com o `id` retornado; comparar campo a campo com o pretendido (frente B §5: modelo spec/status do Kubernetes, não basta "existe").
- **Armadilha real**: o schema de leitura **diverge** do de escrita — `item.codigo` string(20) vs (60); `info_adicional` vs `informacao_adicional`; parcela sem `destino` no retorno — L-OBP-2 (`modelos/obter-pedido.md:Lacunas`). A comparação campo a campo precisa de um **mapa de equivalência**, não de igualdade de nomes (requisito R11, seção 7).
- Vocabs divergentes complicam a comparação de `situacao` (L-TPD-3: obter lista 8 valores, pesquisa exemplifica "Atendido", alterar cita "aberto"/"aprovado") e de `frete_por_conta` (L-OBP-3: leitura [R,D,T,3,4,S] vs escrita [R,D]).

**Passo B5 (pós-pivot, fora do escopo mínimo) — lançamentos** → `tiny.v2.pedidos.lancar-estoque` e `tiny.v2.pedidos.lancar-contas`.
- São escritas separadas, cada uma com efeito próprio: baixa de estoque (`modelos/lancar-estoque.md:semantics.side_effects`) e geração de títulos a receber (`modelos/lancar-contas.md:semantics.side_effects`).
- **Idempotência desconhecida e crítica nos dois** (L-LES-3: dupla baixa; L-LCO-4: dupla geração de títulos — `LACUNAS.md:Pedidos — lancar-*`). Diferente do pivot, **não há chave de dedupe disponível** para esses endpoints — o retry seguro deles não tem âncora documentada. `[inferência do pesquisador]`: até a validação dinâmica, tratá-los como escrita sem rede de segurança — gate humano próprio ou execução manual; não incluir no piloto automatizado.

### Sequência consolidada

```text
A1 contatos.pesquisar("Fabiana")        [read] ── erro 20 → A1b contatos.incluir [write, gate]
A2 contatos.obter(id)                   [read, condicional]
A3 pedidos.pesquisar(cpf_cnpj=…)        [read] → pedidos.obter(último)  [read]   (defaults)
A4 listas-precos.pesquisar              [read, condicional — validar id_lista_preco]
A5 produtos.pesquisar(desc, idListaPreco)  [read, por item]
   └─ tipoVariacao=P → produtos.obter(id)  [read, escolher variação]
A6 produtos.obter-estoque(id)           [read, por item]
A7 tabelas.formas-pagamento / tabelas.pedido  [read, vocab — schema indocumentado]
B1 montar prévia (origem de cada valor)
B2 confirmação única                    [HITL — único gate obrigatório]
B3 pedidos.incluir (1 pedido, numero_pedido_ecommerce=chave, atualizar_cliente="N")  [PIVOT]
B4 pedidos.obter(id) — comparar campo a campo (com mapa de equivalência)  [read]
B5 lancar-estoque / lancar-contas       [writes pós-pivot — fora do piloto]
```

---

## 2. Classificação Helland × OWASP de cada passo

Metodologia: frente B §1.1 (Helland: retriable / compensatable / pivot) fundida com frente E §4.1 (OWASP AISVS C9.2: read-only / reversible / external-reversible / irreversible; "compensatable ≈ reversible, pivot ≈ sem compensação" — fusão proposta e validada na frente E, implicação 7).

| Passo | Endpoint | Helland | OWASP | Fundamento (fonte local) |
|---|---|---|---|---|
| A1–A7 (todas as buscas e tabelas) | pesquisar-*/obter-*/tabelas.* | **retriable** (à vontade) | **read-only** | `risk: read` e `side_effects: []` em todos os modelos de leitura (`modelos/pesquisar-contatos.md:Metadados` e irmãos) |
| A1b incluir-contato | contato.incluir | **compensatable presumido** | **external-reversible presumido** | Escrita sem endpoint de reversão no escopo; stub `contatos.alterar` existe só na nav (`GRAFO.md:Stubs externos`) — correção existe, exclusão não é evidenciada. **Lacuna**: mecanismo de reversão de contato não documentado → tratar como irreversível até validação |
| **B3 incluir-pedido** | pedido.incluir | **PIVOT** | **external-reversible** | É a escrita sem volta do fluxo. A reversão não é direta: existe stub `pedidos.atualizar-situacao` na nav (`GRAFO.md:Stubs externos`) e o vocab de leitura inclui "Cancelado" (`modelos/obter-pedido.md:Campos (response)`) — cancelamento **presumível, não evidenciado**. Side effects próprios (atualiza cliente, cria marcador) **não revertem junto** (`modelos/incluir-pedido.md:semantics.side_effects`) |
| B3a correção pós-pivot | pedido.alterar | compensação **parcial** | reversible **com janela** | "Apenas pedidos com situação 'aberto' ou 'aprovado' podem ser alterados" + "substitui completamente os dados anteriores" (`modelos/alterar-pedido.md:semantics.side_effects`). Corrige o pedido, não os side effects (L-ALT-4/6: re-baixa estoque? atualiza cliente? — indocumentado) |
| B5 lancar-estoque | pedido.lancar.estoque | **pivot secundário** | **external-reversible presumido** | Efeito real em estoque (`modelos/lancar-estoque.md:semantics.side_effects`); reversão só via stub `pedidos.estornar-estoque` na nav (`GRAFO.md:Stubs externos`) — existe, não modelado |
| B5 lancar-contas | pedido.lancar.contas | **pivot secundário** (blast radius financeiro) | **external-reversible presumido** | Gera títulos a receber (`modelos/lancar-contas.md:semantics.side_effects`); reversão só via stub `pedidos.estornar-contas`. Blast radius só eleva o gate (frente E §4.1, "worst-case governs") |

**Achados desta classificação:**

1. **O pivot é menos duro que um pivot puro — mas a suavização é presumida, não evidenciada.** Existe janela de correção (alterar, só em "aberto"/"aprovado") e cancelamento presumível (atualizar-situacao→"Cancelado"), ambos fora do modelo confiável (L-ALT-3/4/6 + stub). A confirmação única antes do pivot continua obrigatória: as compensações são exatamente as partes **não validadas** do sistema. `[inferência do pesquisador — a classificação dos stubs como reversões é existência na nav, não comportamento]`
2. **Nenhum passo é OWASP `reversible` de verdade** (sistema desfaz com um comando direto): todas as reversões dependem de endpoints não modelados. A classificação OWASP do caso inteiro fica **refém da fase 2 do N1** (modelar/validar os stubs de estorno e atualizar-situacao).
3. **O pivot escreve em 3 recursos, não em 1** (pedido + cadastro do cliente + marcadores — `modelos/incluir-pedido.md:semantics.side_effects`). A análise de reversibilidade por endpoint **subestima** o blast radius; a análise correta é por **chamada com o payload concreto** (com `atualizar_cliente="N"` e sem marcadores, o pivot escreve só o pedido). Requisito R4, seção 7.
4. **Os pivots secundários (B5) são mais irreversíveis na prática que o pivot principal**: movimentam estoque e financeiro, não têm chave de dedupe, e suas reversões são stubs. A ordem "criar → lançar estoque → lançar contas" (documentada em `modelos/lancar-estoque.md:semantics.when_to_use`) é uma sequência de pivots em cascata — cada um precisa do seu próprio gate ou de evidência de idempotência.

---

## 3. Mapa de Entity Resolution

Metodologia: frente B §2 (Fellegi-Sunter simplificado: campos raros pesam mais) + frente E §3.1 (gap top1−top2 como eixo independente) e §3.2 (o que mostrar ao revisor).

### 3.1 Onde há match no workflow

| Busca | Query (match-evidence) | Blocking-keys (peso alto) | Evidências de desempate no próprio retorno | Lacunas que degradam o match |
|---|---|---|---|---|
| `contatos.pesquisar` (cliente) | `pesquisa` — parcial, "ou parte" (`modelos/pesquisar-contatos.md:Parâmetros`) | `cpf_cnpj`, `idVendedor`; `codigo` no retorno | `cpf_cnpj`, cidade/uf, `email`, `fone`, `tipo_pessoa`, **`id_lista_preco`**, `nome_vendedor`, `situacao` (Ativo/Excluido) | L-PSC-1 (cpf_cnpj sozinho? `pesquisa` é obrigatório), L-PSC-3 (case/acentos/escopo da busca parcial desconhecidos) |
| `produtos.pesquisar` (itens) | `pesquisa` — parcial, nome ou código | `gtin`, `idListaPreco`, `idTag`; `codigo` no retorno | `codigo`, `gtin`, `unidade`, `preco`, `tipoVariacao`, `situacao` | L-PSPR-1 (nome E código com a mesma string? precedência?), L-PSPR-3 (sem filtro de código exato — falso match), L-PSPR-2 (preco_promocional recalculado?) |
| `vendedores.pesquisar` (opcional) | `pesquisa` — **parcial não afirmada** (L-PVE-1) | `codigo` | `cpf_cnpj`, `email`, cidade/uf | L-PVE-1/3/4/5 — endpoint pouco evidenciado |
| `listas-precos.pesquisar` (validação) | `pesquisa` — **opcional** (única do escopo) | — | `descricao`, `acrescimo_desconto` | L-PLP-1/2/3 |
| `pedidos.pesquisar` (histórico/reconciliação) | `cliente` — parcial | `numero`, `cpf_cnpj`, `numeroEcommerce`, `idVendedor` | `numero_ecommerce`, `data_pedido`, `valor`, `situacao` | L-PSP-1/3/4/5/6 |

**Pesos por evidência (aplicando Fellegi-Sunter, frente B §2.1):** `cpf_cnpj` e `gtin` são os campos raros (peso alto, quase decisivos); `codigo` é intermediário (raridade depende do cadastro; em produtos o código é curto e sequencial em muitas lojas — `[inferência do pesquisador]`, calibrar na amostra real); `nome`/primeiro nome ("Fabiana") é campo comum, peso baixo — insuficiente sozinho, que é exatamente o caso da entrada do esboço.

### 3.2 O caso "duas Fabianas" (ambiguidade concreta)

Cenário: `contatos.pesquisar(pesquisa="Fabiana")` retorna 2+ candidatas. Aplicando a frente E §3.1 (perplexidade condicional: score alto do top1 **não basta** se o gap top1−top2 é pequeno):

1. **Score por evidências** sobre os campos do retorno: nome completo vs. query, cidade/uf (se o usuário deu contexto), `cpf_cnpj` (se o usuário deu documento — mata o match na hora), `situacao` ("Excluido" derruba o candidato — vocab da pesquisa é [Ativo, Excluido], `modelos/pesquisar-contatos.md:Campos (response)`).
2. **Gap top1−top2 pequeno → banda de revisão mesmo com top1 alto.** Regra validada conceitualmente (perplexidade condicional, arXiv 2608.01401 citado na frente E §3.1); a regra por gap é `[E]` da frente E (implicação 5).
3. **Evidência de desempate que o modelo de ER não vê** (contexto de negócio, frente B §2.2 e frente E §3.2): para cada candidata, histórico via `pedidos.pesquisar(cpf_cnpj=<da candidata>)` — o filtro `cpf_cnpj` é blocking-key documentado (`modelos/pesquisar-pedidos.md:Parâmetros`) e desambigua o que o filtro `cliente` (parcial) não desambiguaria. Cada candidata vai ao revisor com: dados cadastrais lado a lado + decomposição do score + `id_lista_preco` + últimos pedidos (data, valor, situação — subconjunto de `modelos/pesquisar-pedidos.md:Campos (response)`).
4. **Disposição do revisor**: escolher candidata / cadastrar nova (A1b) / abortar — as 3 disposições da frente E §6 (`corrigir slot`, `trocar candidato`, `rejeitar`).

### 3.3 Produto: o falso match estrutural

Dois riscos que só os modelos revelam:
- **L-PSPR-3**: não existe filtro de código exato — se o usuário dá o SKU e o workflow busca por `pesquisa=<sku>`, a busca parcial pode retornar dezenas de candidatos cujo nome contém a string do SKU. Mitigação derivável: score alto para concordância **exata** de `codigo` no retorno (campo presente — `modelos/pesquisar-produtos.md:Campos (response)`), mas a certeza de que o candidato certo está na página exige paginar (`pagina`/`numero_paginas` documentados, 100/página). Requisito R12 (paginação no resolvedor), seção 7.
- **Variações**: match no pai (`tipoVariacao="P"`) não é match utilizável — o item precisa do id da variação (`modelos/obter-produto.md:semantics.when_to_use`). O resolvedor de produto é **em dois níveis** (pesquisa → obter) sempre que tipoVariacao ∈ {P, V}.

---

## 4. Payload da confirmação única (o que o humano vê antes do pivot)

Derivado dos campos reais dos modelos; restrições de forma da frente C (S1: saída ≤200–500 tokens) e frente E §5 (padrão validado: uma página de revisão, seções, ação nomeada, "Change" por seção = `corrigir <slot>`). Cada valor carrega **origem** — é o que permite ao revisor (ou à 0.8B apresentando ao humano) julgar o que foi inferido vs. informado.

```json
{
  "acao": "criar_pedido",
  "cliente": {
    "id": 12345, "codigo": "CLI009", "nome": "Fabiana Souza Ltda",
    "cpf_cnpj": "12.345.678/0001-90", "cidade_uf": "Curitiba/PR",
    "match": {"query": "Fabiana", "banda": "auto", "gap_top1_top2": 0.31},
    "origem": "contatos.pesquisar → auto-aceito"
  },
  "itens": [
    {"id_produto": 777, "codigo": "SAC-K30", "descricao": "Sacola kraft 30x40",
     "unidade": "UN", "quantidade": 500, "valor_unitario": 0.82,
     "preco_origem": "lista 'Atacado' (id 3) via produtos.pesquisar?idListaPreco",
     "estoque": {"saldo": 1200, "suficiente": true},
     "match": {"banda": "auto"}}
  ],
  "lista_preco": {"id": 3, "descricao": "Atacado", "origem": "cadastro do cliente"},
  "pagamento": {"forma_pagamento": "boleto", "origem": "último pedido do cliente (12/07/2026)",
                "vocab_confiavel": false},
  "frete": {"frete_por_conta": "D", "origem": "último pedido do cliente"},
  "vendedor": {"id_vendedor": 9, "origem": "cadastro do cliente"},
  "total_estimado": 410.00,
  "efeitos_colaterais": {
    "atualizar_cliente": "N (não altera o cadastro do cliente)",
    "marcadores": "nenhum",
    "chave_dedupe": "n2-7f3a9c2e (numero_pedido_ecommerce)"
  },
  "opcoes": ["confirmar", "corrigir <slot>", "trocar candidato <slot>", "rejeitar"]
}
```

Notas de derivação (tudo com lastro local):
- `valor_unitario` é **obrigatório** no payload (`modelos/incluir-pedido.md:Campos (request) Itens`) e seu default_source é lacuna (L-INC-4) — por isso a prévia mostra `preco_origem`: o preço é **decisão do CLI** (via `idListaPreco` — `modelos/pesquisar-produtos.md:default_source`), não do servidor. `[inferência do pesquisador]`: como L-INC-4 impede afirmar que o Tiny recalcula, o CLI sempre envia preço explícito calculado por ele.
- `total_estimado`: incluir-pedido não documenta cálculo de totais; obter-pedido retorna `total_produtos`/`total_pedido`/`valor_desconto`/`outras_despesas` (`modelos/obter-pedido.md:Campos (response)`). **Lacuna**: se o servidor recalcula/valida o total. A prévia mostra Σ(qtd×valor) **marcado como estimativa** e o read-after-write (B4) é quem confirma o total real. `[inferência do pesquisador]` na fórmula.
- `vocab_confiavel: false` em pagamento: porque L-TFP-1/3 (schema e relação código↔valor da tabela indocumentados — `modelos/tabelas-formas-pagamento.md:Lacunas`). A prévia deve sinalizar quais valores vieram de vocab não fechável.
- `efeitos_colaterais`: seção obrigatória — os side effects são documentados (`modelos/incluir-pedido.md:semantics.side_effects`) e invisíveis no payload; o revisor precisa vê-los declarados (blast radius real, seção 2 achado 3).
- Tamanho: o exemplo acima tem ~230 tokens JSON — dentro do orçamento S1 da frente C (≤200–500). `[inferência do pesquisador]` na contagem.

---

## 5. Estados incertos: timeout após POST incluir-pedido

Metodologia: frente B §4.2 (hierarquia de recuperação: chave → busca de conteúdo → estado `incerto` + humano; nunca retry cego).

**Cenário**: B3 enviado, timeout/conexão cortada antes da resposta. O pedido pode ou não existir. Retry cego arrisca duplicar (idempotência formal indocumentada — L-INC-5).

**Recuperação desenhada (tudo ancorado nos modelos):**

1. **Primeira busca — pela chave de dedupe**: `pedidos.pesquisar(numeroEcommerce="n2-7f3a9c2e")`. `numeroEcommerce` é parâmetro documentado com match_role blocking-key (`modelos/pesquisar-pedidos.md:Parâmetros (request)`) e o retorno traz `numero_ecommerce` + `id` (`Campos (response)`). Encontrou → o pedido existe: obter via B4 e seguir. **Por isso B3 deve gerar a chave SEMPRE** — sem ela, a reconciliação cai no passo 2, muito mais fraco.
2. **Segunda busca — por conteúdo** (se a chave não foi usada): `pedidos.pesquisar(cpf_cnpj=<cliente>, dataInicial/dataFinal=<janela do dia>)` e comparar itens via `pedidos.obter` de cada candidato. Ambíguo por construção (dois pedidos idênticos no mesmo dia são indistinguíveis) → estado `incerto` → HITL.
3. **"Não encontrado" tem formato desconhecido**: L-PSP-4 — pesquisar-pedidos não documenta erro/zero-resultados (`modelos/pesquisar-pedidos.md:Lacunas`). O resolvedor deve tratar **erro 20-like E lista vazia** como "ausente" (requisito R2). Isso é contornável mas precisa estar na spec.
4. **Janela de reconciliação**: a chave `numero_pedido_ecommerce` é um **constraint de unicidade permanente** (duplicata rejeitada sempre — `modelos/incluir-pedido.md:Metadados errors`), não um token que expira como a janela de 24h do Stripe (frente B §4.1). `[inferência do pesquisador]`: a reconciliação pode acontecer a qualquer tempo depois do timeout — não há janela que feche; a janela prática é "imediatamente, no mesmo workflow, antes de qualquer reenvio". Adicionalmente `pedidos.pesquisar` tem `dataAtualizacao` (polling incremental documentado — `modelos/pesquisar-pedidos.md:Parâmetros`), que serve para reconciliação assíncrona tardia.
5. **Segundo envio protegido**: se a busca não achou e o workflow reenvia, o reenvio com a **mesma** `numero_pedido_ecommerce` é protegido pelo servidor: se o primeiro POST tinha na verdade gravado, o segundo é rejeitado com erro 30 "já existe" — e a ação documentada é "obter o pedido existente em vez de re-incluir" (`modelos/incluir-pedido.md:Metadados errors`). Ou seja: **mesmo a falha da reconciliação degrada para um erro terminal informativo, não para uma duplicata** — desde que a chave exista. Este é o achado que torna o pivot operacionalmente seguro sem idempotência formal.

**Estados da FSM que o caso exige** (refinando o enum genérico da frente B, implicação 1): `coletando → resolvendo → aguardando_hitl → executando_pivot → verificando → concluido | incerto → reconciliando → (verificando | aguardando_hitl) | rejeitado | compensando`. O estado `compensando` usa alterar-pedido (janela "aberto"/"aprovado" — `modelos/alterar-pedido.md:semantics.side_effects`) e, quando modelados, os stubs de estorno.

---

## 6. Os erros reais e como cada um deforma o desenho

### 6.1 cod 20 — zero-resultados-é-erro

Documentado em contatos (`modelos/pesquisar-contatos.md:Metadados errors`: "zero resultados é ERRO, não lista vazia — afrouxar filtro; **não tratar como falha de infra**") e produtos (`modelos/pesquisar-produtos.md:errors`); **desconhecido** em vendedores (L-PVE-5), listas (L-PLP-3) e pedidos (L-PSP-4/L-CON-5). Impactos:
- No modelo de 2 canais da frente D, cod 20 **não é erro de infra nem de domínio-falha — é um outcome de busca** ("não achou"). O workflow precisa de um terceiro rótulo para ele: canal 2 chega ao modelo/executor como **resultado informativo** que dispara o branch "cadastrar novo" (A1b) ou "afrouxar filtro", nunca retry nem abort. `[inferência do pesquisador — o enquadramento como outcome; o comportamento do endpoint é documentado]`
- Ação "afrouxar filtro" documentada pressupõe estratégia de query progressiva (termo completo → primeiro nome → fragmento) — o resolvedor de ER precisa de **mais de uma query por entidade** antes de declarar ausência. E a lacuna L-PSC-3 (case/acentos) significa que "afrouxar" inclui normalização de acentos — `[inferência do pesquisador]`.

### 6.2 Erro por registro com status global OK

Documentado em incluir-contato (status global "OK" + registro com `status: "Erro"`, codigo_erro 6 — `modelos/incluir-contato.md:semantics.side_effects`) e a estrutura de `registros[].registro.status` existe também em incluir-pedido (`modelos/incluir-pedido.md:Campos (response)`). Impacto: **todo parser de escrita do workflow é de duas camadas** — `retorno.status` E cada `registro.status`. Com lote de 1 (seção 1, B3), a segunda camada degenera para um único registro, mas continua obrigatória. Composição com L-INC-7 (status_processamento por registro vs global indocumentado): a semântica exata de `status_processamento` é lacuna (L-GLOBAL-1 — a tabela "Status de Processamento" nunca foi transcrita) → o workflow deve despachar **só por `status`/`codigo_erro`**, ignorando `status_processamento` até a fase 2. Requisito R3.

### 6.3 idListaPreco recalculando preços

Documentado: "preços calculados conforme lista informada" (`modelos/pesquisar-produtos.md:Parâmetros (request)`); modelado como `default_source` **inferred** de `item.valor_unitario` com a ressalva "a doc não afirma que pedido.incluir aplica a lista" (mesmo arquivo, L-INC-4). Impacto no desenho:
- **O preço se resolve deterministicamente antes do pivot**: A4 (lista do cliente) alimenta A5 (`idListaPreco`) que produz o `valor_unitario` já com desconto da lista. Sem isso, o workflow teria que calcular `preco × (1 + acrescimo_desconto/100)` — e L-PLP-2 (base de cálculo indocumentada) tornaria esse cálculo especulativo. O endpoint poupa a lacuna. 
- Ressalvas: L-PSPR-2 (promocional também recalcula? — afeta qual campo usar) e a direção do sinal de `acrescimo_desconto` (exemplo mostra negativos — inferred em `modelos/pesquisar-listas-precos.md:Campos (response)`). Como o preço vem pronto do servidor, essas lacunas ficam **fora do caminho crítico**.

### 6.4 Os outros erros que dirigem o desenho

| Erro (fonte) | Efeito no workflow |
|---|---|
| cod 30 polissêmico: cliente não encontrado / sem estoque / **duplicata** (`modelos/incluir-pedido.md:Metadados errors` — 3 condições, mesmo código) | **codigo_erro sozinho não é despachável mecanicamente** — a distinção está na mensagem ("Cliente com código X não encontrado" vs "Produto Y sem estoque" vs "número Z já existe"). O CLI precisa mapear (endpoint, codigo_erro, padrão da mensagem) → código interno namespaced (frente D, implicação 8), extraindo o identificador interpolado para metadado estruturado (regra AIP-193, frente D §3.2). Requisito R5 |
| cod 30 duplicata → "obter o pedido existente" | É a rede de segurança da idempotência emulada (seção 5, item 5) |
| cod 31 campo obrigatório com o campo na mensagem ("O campo cliente.nome é obrigatório" — `modelos/incluir-pedido.md:errors`) | Caso ideal de correção embutida: o campo vem nomeado → mapear para `campo` estruturado do envelope (frente D §3) e `retentar_com` com aplicabilidade `machine_applicable` quando o valor é derivável |
| cod 2 token inválido (todos os modelos) | Canal 1 puro (frente D §1.2): nunca chega ao modelo como resultado; o runtime conserta credencial |
| cod 32 não localizado (obter-contato/pedido/produto) | Re-resolver id via pesquisa — ação documentada em cada modelo; implica que **ids cacheados expiram** (cadastro excluído entre pesquisa e obter) — o workflow não pode assumir que id resolvido no início do turno ainda existe no pivot |
| erro de situação não alterável (alterar-pedido — condição documentada, formato indocumentado, L-ALT-3) | Antes de compensar via alterar: `pedidos.obter` e checar `situacao ∈ {aberto, aprovado}` — mas o vocab de leitura é "Em aberto"/"Aprovado" (`modelos/obter-pedido.md:Campos (response)`) e o de alterar é "aberto"/"aprovado" (L-TPD-3) → comparação de vocab precisa de normalização. Requisito R11 |

---

## 7. Requisitos extraídos para a spec do N2 (o que só apareceu olhando o caso real)

Lista numerada — cada item virou requisito porque o caso concreto o exigiu. Marcação `[N]`/`[E]` na seção 9.

- **R1 — Erro de negócio viaja no corpo, não no transporte.** Todos os 16 endpoints devolvem `retorno.status ∈ {OK, Erro}` + `codigo_erro` no corpo (estrutura comum dos modelos); o HTTP status não é citado em nenhum modelo como sinal de erro. O classificador de erro do CLI **não pode depender de status HTTP** — a tabela de decisão de erro (frente B §6.2) opera sobre `retorno.status`/`codigo_erro`, não sobre 4xx/5xx. `[inferência do pesquisador que o HTTP é 200 em erros de negócio — os modelos não transcrevem a camada HTTP; o que é fato: o contrato de erro é no corpo]`
- **R2 — "Não encontrado" é polimórfico: erro cod 20 OU lista vazia.** Confirmado como erro em contatos/produtos; desconhecido em pedidos/vendedores/listas (L-PSP-4, L-PVE-5, L-PLP-3). O resolvedor trata as duas formas como outcome "ausente" e nunca como falha (seção 6.1).
- **R3 — Status em duas camadas.** Checar `retorno.status` E `registros[].registro.status` em toda escrita (seção 6.2); despachar por `status`/`codigo_erro`, ignorando `status_processamento` (L-GLOBAL-1).
- **R4 — A prévia de confirmação deve declarar side effects, e o CLI deve neutralizá-los por padrão.** `atualizar_cliente="N"`, sem marcadores — porque o default documentado da API escreve em cadastro alheio (`modelos/incluir-pedido.md:Campos (request) Cliente`). A análise de risco é por chamada-com-payload, não por endpoint (seção 2, achado 3).
- **R5 — Códigos de erro de API legada podem ser polissêmicos.** O mapeamento para o código interno namespaced usa (endpoint, codigo_erro, padrão de mensagem); identificadores interpolados na mensagem viram metadados estruturados (seção 6.4).
- **R6 — Idempotência emulada via chave de negócio com unicidade, gerada sempre.** `numero_pedido_ecommerce` gerado pelo CLI em todo pivot; persistida na FSM antes do envio; reconciliação por blocking-key antes de qualquer reenvio (seção 5). Generalização: **procurar no modelo N1 campos com rejeição-de-duplicata documentada — eles são as idempotency-keys de fato de APIs legadas**.
- **R7 — Preços e defaults se resolvem no CLI, não no servidor.** Enquanto L-INC-4 estiver aberta, `valor_unitario` é sempre explícito, calculado via `pesquisar-produtos?idListaPreco` (seção 6.3). A prévia mostra a origem de cada valor.
- **R8 — Vocabs não fecháveis pela doc viram descoberta dinâmica tolerante ou HITL.** Endpoints de tabela com retorno indocumentado (L-TFP-1, L-TPD-1): chamar em runtime com parser tolerante; fallback = histórico do cliente; fallback final = perguntar. A prévia sinaliza `vocab_confiavel: false` (seção 4).
- **R9 — Um registro por chamada em endpoints de lote.** Elimina erro parcial, simplifica dedupe e read-after-write (seção 1, B3).
- **R10 — Compensação exige read-before-write e pré-condição de estado.** alterar-pedido é full-replace ("campos omitidos são perdidos" — `modelos/alterar-pedido.md:semantics.side_effects`) e só em "aberto"/"aprovado": toda correção pós-pivot começa com `pedidos.obter` (re-enviar tudo) + checagem de situação com vocab normalizado.
- **R11 — Read-after-write precisa de mapa de equivalência de campos, não de igualdade de nomes.** Drift documentado obter×incluir (L-OBP-2: `info_adicional`×`informacao_adicional`, tamanhos, `destino`) e drift de vocabs (L-TPD-3, L-OBP-3). O mapa é artefato do workflow, derivado das lacunas do N1.
- **R12 — O resolvedor de ER pagina.** 100 registros/página com `pagina`/`numero_paginas` em todas as pesquisas (modelos de pesquisa, `Campos (response)`); sem filtro de código exato em produtos (L-PSPR-3), o candidato certo pode estar na página 2+. Query progressiva ("afrouxar filtro" documentado) com normalização de acentos `[inferência]`.
- **R13 — Resolução de produto é em dois níveis quando há variação.** `tipoVariacao="P"` → obter e escolher variação (`modelos/obter-produto.md:semantics.when_to_use`). O contrato do workflow precisa modelar "item resolvido" como (id, id_variacao?) — `[inferência do pesquisador]` na forma do contrato.
- **R14 — Ids resolvidos expiram.** cod 32 documentado nos obter-* — re-resolver no erro em vez de abortar (seção 6.4).
- **R15 — Reversões não modeladas não existem para o workflow.** Os stubs de estorno/atualizar-situacao são existência na nav, não comportamento (`GRAFO.md:Stubs externos` — "comportamento nunca evidenciado"). Até a fase 2 do N1, lancar-estoque/lancar-contas ficam fora da automação ou atrás de gate humano próprio (seção 2, achado 4).
- **R16 — O histórico do cliente é fonte de defaults E de evidência de match, mas o filtro certo é cpf_cnpj, não nome.** Filtro `cliente` é parcial (não desambigua homônimos); `cpf_cnpj` é blocking-key (`modelos/pesquisar-pedidos.md:Parâmetros`). Ordem: resolve candidato → puxa histórico **dele** pelo documento.

---

## 8. Lacunas do N1 que travam o N2 (triagem das 73 para o backlog)

Regra do projeto (`metodologia/nucleo-1/proximas-etapas.md:Regra de ouro`): gap que impede o próximo núcleo de funcionar vira bloqueio e se resolve na hora; os demais entram no backlog. Triagem:

### 8.1 Bloqueios de fato para executar o piloto real (resolver/validar antes do N3)

1. **L-VAL-1 + L-VAL-2 (validação dinâmica)** — as 61 arestas nunca foram confirmadas por tráfego e a idempotência das 5 escritas é `unknown` (`LACUNAS.md:Validação dinâmica pendente`). Todo o desenho acima funciona no papel; nenhuma linha foi executada. **A fase 2 (credencial Tiny + probes) é pré-requisito do piloto N2/N3**, não otimização. Em particular:
   - **L-PSP-4** — formato de erro/zero-resultados de pesquisar-pedidos: a reconciliação do estado `incerto` (seção 5) depende de distinguir "ausente" de "erro". Contornável por R2, mas a primeira execução real deve observar e registrar.
   - **L-INC-5** — idempotência de incluir-pedido: contornada por R6 (chave de dedupe), mas o probe deve **confirmar** que duplicata de `numero_pedido_ecommerce` rejeita sempre (hoje é um exemplo de erro na doc).
   - **L-LES-3 / L-LCO-4** — dupla baixa / dupla geração de títulos: sem chave de dedupe análoga nesses endpoints, é a lacuna sem contorno do caso. Decide se B5 entra na automação.
2. **L-GLOBAL-1** — a tabela "Códigos de erro" completa nunca foi transcrita e o endpoint `/api-v2/tabelas/codigos-erros` existe na nav fora do escopo (`LACUNAS.md:Globais`; stub em `GRAFO.md:Stubs externos`). R5 precisa do catálogo para mapear códigos polissêmicos. **Modelar esse endpoint é a adição de maior alavancagem ao escopo dos 16.**

### 8.2 Deformam o desenho mas têm contorno documentado nesta pesquisa (backlog pós-E2E)

- **L-INC-1** (efeito de id_ecommerce/ecommerce combinados) — contorno: enviar só `numero_pedido_ecommerce` (seção 1, B3).
- **L-INC-2 / L-PSC-1** (cpf_cnpj como chave de busca, no incluir e sozinho na pesquisa) — afeta se o workflow pode pular `cliente.codigo`; contorno: sempre resolver via pesquisa primeiro.
- **L-INC-4** (default_source de valor_unitario) — contornado por R7 (o CLI calcula). Mesmo assim, confirmar na fase 2 se o servidor recalcula total/preço (seção 4, lacuna do total).
- **L-INC-6 / L-INC-7** (lote, status parcial) — contornado por R9 + R3.
- **L-TFP-1/3, L-TPD-1/3** (vocabs de pagamento/situação) — contornados por R8/R11; a fase 2 deve chamar os endpoints de tabela e congelar os schemas reais.
- **L-OBP-2/3, L-PSP-6** (drift de schema e vocabs leitura×escrita) — contornados por R11 (mapa de equivalência); o mapa deve ser gerado **a partir das lacunas**, artefato novo do N1→N2.
- **L-CON-4** (3 vocabs de situacao de contato) — afeta filtro por situação no match (excluir "Excluido" das candidatas usa o vocab da pesquisa, que é o único conhecido para aquele endpoint).
- **L-LES-1 / L-OBE-1** (depósito sem id) — contorno: default "principal" documentado (`modelos/lancar-estoque.md:Parâmetros`); bloqueia só quem precisa de depósito específico.
- **L-PSC-3 / L-PSPR-1** (semântica da busca parcial) — afeta a calibração do ER (normalização, precedência nome/código); resolve-se na bancada de ER com tráfego real, não na doc.
- **L-ALT-1/3/4/6** (alterar: formato, erros, side effects) — afeta a compensação (R10); até lá, compensação é manual.

### 8.3 Não afetam este workflow (ficam no backlog geral)

L-OBP-1, L-OBP-4, L-PSP-1/2/3/5, L-ALT-2/5, L-LES-4/5, L-LCO-1/2/3/5, L-PSC-2, L-OBC-1/2/3, L-INC-C-2, L-PSPR-2 (contornada por R7), L-OBPR-1/2/3, L-OBE-2/3, L-PLP-1/2/3 (contornada por R2), L-PVE-1..5 (vendedor é opcional no workflow), L-TFP-2, L-TPD-2, L-GLOBAL-2/3/4.

**Resumo para o backlog do N1** (candidatas a entrada em `metodologia/nucleo-1/proximas-etapas.md` — **não modifiquei o arquivo**, fica a cargo do orquestrador): (a) promover validação dinâmica de "otimização" para **pré-requisito do piloto N2**, com probes específicos: duplicata numero_pedido_ecommerce, zero-resultados de pesquisar-pedidos, double-launch de estoque/contas, schemas reais das 3 tabelas de domínio; (b) **modelar `/api-v2/tabelas/codigos-erros`** (16+1 endpoints); (c) gerar **mapa de equivalência leitura×escrita** a partir de L-OBP-2/L-TPD-3/L-OBP-3 como artefato de entrega do N1 para o N2.

---

## 9. Confronto com o esboço artesanal (`casos/tiny/pedido.criar.md`)

**O que o esboço acertou** (confirmado pelos modelos): a sequência match→histórico→lista de preço→prévia→confirmação→read-after-write; o HITL de match com candidatos + histórico + lista de preço (agora fundamentado: `id_lista_preco` vem na pesquisa, e o histórico se puxa por `cpf_cnpj` — seções 1 e 3.2); o JSON final com divergências (= R11).

**O que o esboço não podia ver** (só os modelos revelam): zero-resultados-é-erro (o branch "nenhum → HITL" chega como erro 20); erro por registro com status OK; o side effect `atualizar_cliente="S"` (o passo 5 do esboço reescreveria o cadastro do cliente sem avisar); que a "chave de idempotência" que ele postula **não existe na API** — mas `numero_pedido_ecommerce` cumpre o papel (R6); o nível variação no match de produto (R13); estoque como pré-checagem documentada (A6); que o read-after-write precisa de mapa de equivalência (R11); os pivots secundários de estoque/contas (B5).

**As 3 decisões abertas do esboço, respondidas pelos modelos:**
1. *"Gravado como rascunho antes?"* — os modelos sustentam a hipótese parcialmente: `situacao` é campo do payload com vocab externo (`modelos/incluir-pedido.md:Campos (request)`), "Em aberto" existe no vocab de leitura (`modelos/obter-pedido.md:Campos (response)`) e alterar só funciona em "aberto"/"aprovado" (`modelos/alterar-pedido.md:semantics.side_effects`) → incluir já em "Em aberto" **manteria a janela de correção aberta**. Mas L-TPD-3 impede confirmar o vocab aceito na escrita → `[E]` bancada; o desenho seguro continua sendo confirmar antes, gravar uma vez.
2. *"Match de produto fuzzy ou SKU?"* — os modelos respondem: não há filtro de código exato (L-PSPR-3), então **sempre** é busca parcial + score, com concordância exata de `codigo`/`gtin` como evidência de peso alto e paginação (R12). A regra "descrição → candidatos → SKU" do esboço se inverte: SKU/gtin quando disponível é blocking-key, descrição é o fallback.
3. *"Reusar app sde/tiny ou CLI novo?"* — fora do escopo desta frente (decisão de arquitetura do N3); os modelos não informam. Permanece Pendência técnica.

---

## 10. Implicações para o N2 (candidatas a instrução normativa)

`[N]` = normativa já (lastro validado nas ondas 1/2 + caso concreto); `[E]` = validar em bancada.

1. **Classificador de erro sobre o corpo, não sobre HTTP** `[N]` — em API legada estilo Tiny, a tabela de decisão de erro (frente B §6.2) opera sobre `retorno.status`/`codigo_erro`; o canal de transporte só informa timeout/5xx. (R1; base: todos os 16 modelos)
2. **Outcome "não-encontrado" como terceira categoria de retorno de busca** `[N]` — distinto de sucesso-com-dados e de erro; aceita erro cod 20 e lista vazia; dispara branches de workflow (cadastrar, afrouxar query), nunca retry/abort. (R2, §6.1)
3. **Parser de escrita em duas camadas + lote de 1** `[N]` — `retorno.status` e `registro.status`; workflow envia 1 registro por chamada. (R3, R9, §6.2)
4. **Prévia de confirmação com origem por valor + seção de efeitos colaterais + flag de vocab não confiável** `[N]` — formato da seção 4 como referência; side effects documentados do modelo N1 (`semantics.side_effects`) viram linhas obrigatórias da prévia; defaults perigosos (atualizar_cliente="S") são neutralizados pelo CLI e a neutralização é declarada. (R4, R7, R8; base: frente E §5 + `modelos/incluir-pedido.md:semantics.side_effects`)
5. **Idempotência emulada por chave de negócio com unicidade documentada** `[N]` — o N1 deve marcar campos com rejeição-de-duplicata (`match_role: blocking-key` + erro de duplicata modelado) como candidatos a chave; o N2 gera e persiste a chave antes do pivot e reconcilia por blocking-key antes de reenviar. (R6; base: frente B §4 + `modelos/incluir-pedido.md:errors` duplicata)
6. **Estado `incerto` com reconciliação por busca de conteúdo é concretizável nesta API** `[N]` — receita da seção 5 (chave → conteúdo → HITL) entra na spec como procedimento parametrizado por (endpoint de busca, blocking-keys, comparador). O fallback degrada para erro terminal informativo, não para duplicata, desde que a chave exista.
7. **Mapeador de erro polissêmico** `[N]` — (endpoint, codigo_erro, padrão de mensagem) → código interno namespaced; interpolados da mensagem → metadados (AIP-193). O catálogo de códigos de erro da API é insumo obrigatório do modelo N1 (lacuna L-GLOBAL-1). (R5, §6.4)
8. **Correção pós-pivot como passo modelado: read-before-write + pré-condição de estado + full-replace** `[N]` — compensação não é "chamar o endpoint inverso"; é obter → checar situação (vocab normalizado) → reenviar tudo. Generaliza o que alterar-pedido documenta. (R10, R11)
9. **Mapa de equivalência leitura×escrita como artefato obrigatório do workflow** `[N]` — gerado das divergências de schema/vocab registradas pelo N1 (L-OBP-2, L-TPD-3, L-OBP-3); sem ele, read-after-write compara errado. (R11)
10. **ER do workflow com paginação, query progressiva e gap top1−top2** `[N para paginação/gap; E para a política de queries]` — resolvedor pagina até esgotar ou até `numero_paginas`; política de afrouxamento de query (com normalização de acentos) medir em bancada; gap top1−top2 como critério independente de revisão (frente E, implicação 5 `[E]`). (R12, §3.2)
11. **Resolução de produto em dois níveis (pai → variação)** `[N]` — quando o modelo N1 marca estruturas pai/variação/kit (`tipoVariacao`, `kit[]` em obter-produto), o contrato do workflow modela o item resolvido como (id, id_variacao?). (R13)
12. **Pivots secundários pós-pivot exigem gate próprio ou evidência de idempotência** `[N]` — lançamentos (estoque/contas) não herdam a confirmação do pivot principal; sem chave de dedupe análoga, ficam fora da automação até a validação dinâmica (L-LES-3, L-LCO-4). (R15, §2 achado 4)
13. **FSM concreta do piloto** `[E]` — o enum da seção 5 (`coletando/resolvendo/aguardando_hitl/executando_pivot/verificando/incerto/reconciliando/concluido/rejeitado/compensando`) como instância da implicação 1 da frente B; validar cobertura em bancada com os cenários de falha reais (timeout pós-POST, erro 20, duplicata, registro-com-erro).
14. **Forma e tamanho do payload de confirmação para a 0.8B** `[E]` — o JSON da seção 4 (~230 tokens estimados) cabe no orçamento da frente C, mas a apresentação ao humano via SLM (JSON cru vs. prosa renderizada, posição no turno) é a bancada da frente E implicação 9, agora com um artefato concreto para testar.
15. **Situação inicial "Em aberto" para preservar a janela de correção** `[E]` — hipótese derivada dos modelos (§9, decisão aberta 1): incluir já com situacao de rascunho manteria alterar disponível pós-pivot. Depende de L-TPD-3 (vocab de escrita) — validar na fase 2 antes de normatizar.

---

## Lacunas desta pesquisa

- Nenhuma linha do workflow foi executada contra a API real — tudo deriva de modelos estáticos com 61 arestas não validadas (L-VAL-1). A pesquisa é de **engenharia reversa documental**, não de tráfego.
- O HTTP status real dos erros de negócio não está transcrito nos modelos (R1 registra o que é fato: contrato de erro no corpo; o "HTTP 200" exato é `[inferência do pesquisador]`).
- A fórmula do `total_estimado` (Σ qtd×valor) e a não-recalculação de totais pelo servidor são `[inferência do pesquisador]` — incluir-pedido não documenta cálculo de totais.
- A classificação OWASP dos stubs de reversão (estornos, atualizar-situacao, alterar-contato) é por existência na nav, não por comportamento — pode estar otimista ou pessimista.
- A contagem de tokens do payload de confirmação (~230) é estimativa manual `[inferência do pesquisador]`, não medida com tokenizer.
- Não tratei frete como cálculo (só como default do histórico) porque não há endpoint de cotação de frete no escopo dos 16 — se existir na nav completa (129 links, `GRAFO.md` escopo), é trabalho de outra frente.

## Apêndice — material local consultado

- `tests/tiny/GRAFO.md` — nós, stubs externos, 61 arestas por confidence
- `tests/tiny/LACUNAS.md` — as 73 lacunas consolidadas
- `tests/tiny/modelos/` — os 16 modelos: incluir-pedido, obter-pedido, pesquisar-pedidos, alterar-pedido, lancar-estoque, lancar-contas, pesquisar-contatos, obter-contato, incluir-contato, pesquisar-produtos, obter-produto, obter-estoque, pesquisar-listas-precos, pesquisar-vendedores, tabelas-formas-pagamento, tabelas-pedido
- `casos/tiny/pedido.criar.md` — esboço artesanal anterior (comparação, seção 9)
- Pesquisas normativas: `pesquisa-B-metodologias-workflow.md` (Helland, FSM, idempotência, read-after-write, tabela de erro), `pesquisa-C-llm-pequeno-consumidor.md` (orçamento de tokens, schema), `pesquisa-D-envelope-erro-recuperacao.md` (2 canais, envelope, retentar_com, polissemia→namespacing), `pesquisa-E-calibracao-er-hitl.md` (3 bandas, gap top1−top2, OWASP 4 níveis, confirmação única validada, disposições de rejeição)
- `metodologia/nucleo-1/proximas-etapas.md` — regra de ouro do backlog (triagem da seção 8)
