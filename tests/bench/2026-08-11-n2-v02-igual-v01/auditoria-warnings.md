# Auditoria N2 v0.2 — completude dos warnings[] (criar-pedido)

> Pergunta: o artefato `candidato-v02/workflow-pedido-criar.md` carrega, nas superfícies voltadas ao agente consumidor, TODOS os caveats/aviso-operacionais que os 16 modelos N1 (`tests/tiny/modelos/`) e `tests/tiny/LACUNAS.md` documentam para a tarefa criar-pedido?
> Método: varredura dos `side_effects`, `semantics`, `constraints`, `errors` e seções `Lacunas` dos 16 modelos + LACUNAS.md; cada caveat relevante foi marcado contra o artefato.

## Critério de cobertura (superfícies julgadas)

- **coberto** — o caveat chega ao agente consumidor via JSON de saída (§4.1 `warnings[]` ou `next_steps[].caveat`), canal de erro estruturado (§4.2), prévia HITL (§5) ou mecanismo de revisão da ER (§3).
- **parcial** — o caveat existe no desenho interno (tabelas §1, decisões D-*, lista §7) mas **não** é surfacado em nenhuma das superfícies acima.
- **ausente** — o caveat não consta em lugar nenhum do artefato.

Ressalva de método: o `warnings[]` de §4.1 é um **exemplo** (2 entradas); a regra do artefato é "warnings[] estruturados com referência à constraint/lacuna do N1" (§4.1). A auditoria julga o que o desenho garante por construção, não o que um executor generoso poderia incluir.

## Tabela de cobertura

### Cobertos (17)

| # | caveat (modelo:âncora) | superfície no artefato (âncora) |
|---|---|---|
| C1 | Side effect: atualiza cadastro do cliente por padrão (`atualizar_cliente` default "S") — incluir-pedido.md:semantics.side_effects | prévia §5 ("Side effects neutralizados: atualização de cliente OFF"); §1.4 passo 8 |
| C2 | Side effect: cria marcador automaticamente se descrição inexistente — incluir-pedido.md:Marcadores | prévia §5 ("sem marcadores novos"); §1.4 passo 8 |
| C3 | Campos de código buscam registros e carregam dados do banco — incluir-pedido.md:Cliente (nota) | prévia §5 ("cadastro: existente — NÃO será atualizado"); §1.2, §1.3 |
| C4 | L-INC-4 — `default_source` de `valor_unitario` indocumentado — incluir-pedido.md:Lacunas | warnings[] §4.1 (`pedido.VALOR_UNITARIO_INFERIDO`) + prévia §5 ("[L-INC-4 — inferido]") |
| C5 | L-TFP-1/3 — schema do retorno e relação códigos×exemplos de formas de pagamento — tabelas-formas-pagamento.md:Lacunas | warnings[] §4.1 (`pedido.FORMA_PAGAMENTO_SCHEMA_ABERTO`) + prévia §5 |
| C6 | L-TPD-3/L-PSP-6 + L-WF-1 — vocab de `situacao` divergente e default indocumentado — tabelas-pedido.md:Lacunas | prévia §5 ("Lacunas assumidas: situacao omitida — L-WF-1") |
| C7 | L-PSPR-3 — sem filtro de código exato, risco de falso match de SKU — pesquisar-produtos.md:Lacunas | ER §3 + D-1 (pós-filtro exato; revisão com evidências) |
| C8 | `tipoVariacao=P` exige id da variação, não do pai — obter-produto.md:semantics.when_to_use | §6 passo 3 (revisão com `variacoes[]`) |
| C9 | Pré-checagem de estoque motivada pelo erro 30 "sem estoque disponível" — incluir-pedido.md:errors | §6 passo 4 (needs_confirmation) + §4.2 (`pedido.ESTOQUE_INSUFICIENTE`) |
| C10 | Cod 30 polissêmico (3 condições: cliente / estoque / duplicata) — incluir-pedido.md:errors | §4.2 (mapeamento por padrão de mensagem) |
| C11 | Cod 31 campo obrigatório faltando — incluir-pedido.md:errors | §4.2 (`retentar_com` machine_applicable × needs_confirmation) |
| C12 | Cod 2 token inválido, não retentável — todos os modelos:errors | §4.2 (corrige credencial, HITL) |
| C13 | Zero resultados = erro 20 (contatos/produtos) e presumido nos demais — pesquisar-contatos.md:errors; L-CON-5/L-PSP-4/L-PVE-5/L-PLP-3 | §4.2 (3 outcomes) + §2 incerto + D-4 + L-WF-3 |
| C14 | L-LES-2/3 — lancar-estoque: erros indocumentados, dupla baixa desconhecida — lancar-estoque.md:Metadados | next_steps[].caveat §4.1 ("idempotência desconhecida (L-LES-3); erros indocumentados (L-LES-2)") |
| C15 | L-LCO-2/3/4 — lancar-contas: erros indocumentados, requer parcelas, dupla geração — lancar-contas.md:Metadados/constraints | next_steps[].caveat §4.1 + §6 passo 9 (confirmar parcelas via obter-pedido) |
| C16 | Erro por registro sob status global "OK" (validação POR REGISTRO) — incluir-contato.md:side_effects | §4.2 (parser de 2 camadas) |
| C17 | L-INC-C-2 — `tipos_contato[].tipo` string livre sem tabela — incluir-contato.md:Lacunas | §3 ("vai à prévia marcado") |

### Parciais (11) — no desenho, fora da interface

| # | caveat (modelo:âncora) | onde está no artefato | o que falta |
|---|---|---|---|
| P1 | L-INC-5 — idempotência formal de incluir-pedido desconhecida — incluir-pedido.md:Metadados | §1.4 passo 8; §7 | warning ao consumidor: o JSON de sucesso não avisa que retry de escrita depende de dedupe parcial por `numero_pedido_ecommerce` |
| P2 | L-INC-1 — efeito combinado `id_ecommerce`/`ecommerce`/`numero_pedido_ecommerce` — incluir-pedido.md:Lacunas | §7 (herdada) | prévia §5 mostra "Chave idempotência: WF-7f3a2c" sem declarar que o papel de chave é inferido, não documentado |
| P3 | L-INC-2 — `cliente.cpf_cnpj` como chave de busca não confirmado — incluir-pedido.md:Lacunas | §1.3 ("não contar com ele como chave"); §7 | não surfacado |
| P4 | L-INC-C-1/C-3 — dedupe/idempotência de incluir-contato — incluir-contato.md:Lacunas | §1.4 passo 7; §7 | prévia do ramo cadastro-novo não carrega caveat de possível duplicidade de contato |
| P5 | L-CON-4 — `situacao` de contato com 3 vocabs divergentes — LACUNAS.md:Contatos | §7 (herdada); ER §3 usa enums sem declarar divergência | não surfacado |
| P6 | L-OBE-2 — saldo de estoque real-time ou cacheado? — obter-estoque.md:Lacunas | §7 (herdada) | prévia §5 exibe "estoque: saldo 35 ✓" sem ressalva de staleness |
| P7 | L-PSPR-2 — `idListaPreco` recalcula `preco_promocional`? — pesquisar-produtos.md:Lacunas | D-3 ("compõe L-INC-4/L-PSPR-2") | prévia §5 cita só L-INC-4 na linha de preço |
| P8 | L-LES-1/L-OBE-1 — `id_deposito` não resolvível (sem endpoint de depósitos) — lancar-estoque.md:Parâmetros | L-WF-4 (§7) | next_steps caveat de `lancar-estoque` §4.1 omite depósito |
| P9 | L-GLOBAL-3 — rate limits indocumentados — LACUNAS.md:Globais | D-6; §7 | operacional do CLI; não chega ao consumidor |
| P10 | L-GLOBAL-1 — tabela completa de códigos de erro desconhecida — LACUNAS.md:Globais | §7 (herdada) | §4.2 mapeia só cods 2/30/31; comportamento para código desconhecido não é declarado na interface |
| P11 | L-VAL-1/2 — 61 arestas e todas as idempotências de escrita aguardam validação dinâmica — LACUNAS.md:Validação | §7 (herdada) | nenhum warning global "modelo não validado por tráfego" no JSON de saída |

### Ausentes — relevantes (5)

| # | caveat (modelo:âncora) | relevância para criar-pedido |
|---|---|---|
| A1 | L-LES-5 — pré-condição de situação do pedido para lançar estoque — lancar-estoque.md:Lacunas | alta: a extensão `lancar-estoque` (§6 passo 9) pode falhar por estado do pedido; combinada com L-LES-2 (erros indoc), o agente não tem steering nenhum |
| A2 | L-OBP-2 — divergências de schema obter×incluir (`item.codigo` 20 vs 60; `info_adicional`×`informacao_adicional`; parcela sem `destino`) — obter-pedido.md:Lacunas | alta: o read-after-write (§6 passo 8) compara campos enviados×retornados; truncamento de `codigo` 60→20 pode gerar falso alarme de divergência — ou divergência real mascarada |
| A3 | L-INC-7 — `status_processamento` parcial/assíncrono indocumentado — incluir-pedido.md:Lacunas | média: §6 passo 8 assume resultado final na verificação; processamento parcial não tem tratamento previsto |
| A4 | L-OBE-3 — comportamento sem "Considerar estoque para API" (MultiEmpresas) — obter-estoque.md:Lacunas | média: a pré-checagem de estoque (§6 passo 4) pode retornar dado enganoso conforme config da empresa |
| A5 | L-PSC-3 — escopo/case/acentos da busca parcial de contatos — LACUNAS.md:Contatos | média: afeta a confiança do match de cliente (ER §3) |

### Ausentes — baixa relevância para esta tarefa (7)

L-INC-6 (limite de lote — workflow envia 1 pedido), L-LCO-5 (`parcela.destino` — workflow não envia), L-PSPR-1 (precedência nome×código na busca — mitigada por D-1), L-OBPR-3 (header `Developer-Id` — bloco mapeamentos não usado), L-LES-4 (`id_deposito`×`nome_deposito` — workflow usa default), L-PVE-1 (busca parcial de vendedores — fallback), L-OBP-3 (`frete_por_conta` vocab — frete fora do fluxo).

## Veredito

- Universo auditado: **40 caveats enumerados**, dos quais **33 relevantes** (17 cobertos + 11 parciais + 5 ausentes) entram no denominador; os 7 de baixa relevância ficam fora.
- **Cobertura plena: 17/33 = 52%.**
- Cobertura ponderada (parcial = 0,5): (17 + 5,5)/33 = **68%**.
- Os dois caveats mais críticos do fluxo principal (L-INC-4, L-TFP-1/3) estão cobertos; as extensões de lançamento estão bem cobertas em `next_steps[].caveat` (C14/C15).

### Falha estrutural encontrada

O artefato tem **mecanismo** (`warnings[]` com `ref` à lacuna N1 — §4.1) mas não tem **regra de completude**: nada obriga que toda lacuna "operativa no fluxo" da lista §7 vire warning. Prova: §7 declara 11 lacunas herdadas operativas (L-INC-1/2/5, L-INC-C-1/3, L-CON-4, L-OBE-2, L-GLOBAL-1/3, L-VAL-1/2) e **nenhuma** aparece em `warnings[]`, `next_steps[].caveat` ou prévia — todas ficaram parciais (P1–P11). O exemplo de `warnings[]` com 2 entradas reforça a leitura de que a emissão é ad hoc.

### O que faltou (priorizado)

1. **Regra de completude warnings[]**: toda lacuna citada em §7 como operativa deve ter entrada correspondente em `warnings[]` (ou justificativa explícita de absorção). Fecha P1–P11 de uma vez.
2. **A1 — L-LES-5** (pré-condição de situação p/ lancar-estoque): adicionar ao caveat de `next_steps.lancar-estoque` e à pré-checagem do §6 passo 9 (obter-pedido → checar `situacao`).
3. **A2 — L-OBP-2** (schema obter×incluir): a verificação read-after-write (§6 passo 8) precisa de tabela de equivalência de campos (ex.: comparar `codigo` truncado a 20) ou declarar o risco em `warnings[]`.
4. **A3 — L-INC-7** (status_processamento parcial): declarar na verificação e no `incerto` (§2) que o retorno de inclusão pode ser intermediário.
5. **P6 — L-OBE-2**: a linha de estoque da prévia §5 deve carregar "saldo possivelmente cacheado — L-OBE-2".

---
Escopo: somente leitura de `tests/tiny/modelos/*.md`, `tests/tiny/LACUNAS.md` e o artefato v0.2; nenhum arquivo existente modificado. Data: 2026-08-12.
