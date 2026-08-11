# RELATORIO — e2e Tiny v2: dependências do workflow "criar pedido"

> Missão: modelar, um a um, os 16 endpoints de `LINKS.md` conforme a skill `modelar-api-agent-first` (spec v3.2), com fonte congelada, proveniência e âncoras textuais. Executor: 1 agente. Data: 2026-08-11.

## O que foi feito

1. **Etapa 0 — probes (antes de assumir qualquer coisa):**
   - Portal Mintlify **SSR** — conteúdo no HTML (scrapável), não shell SPA.
   - Sem spec OpenAPI v2: `/openapi.json`, `/openapi.yaml`, `/swagger.json` → 404.
   - `llms.txt` existe (superfície agent-first), **mas indexa apenas a API v3** (`/api-reference/...`) — a v2 está fora do índice.
   - **Descoberta-chave do probe:** cada página v2 serve um render Markdown oficial em `<url>.md` (ex.: `/api-v2/pedidos/incluir-pedido.md`, `text/markdown`). Usado como base de extração, com o HTML congelado como fonte de auditoria.
2. **Fontes congeladas** em `fontes/`: 16 × (`<nome>.html` + `<nome>.md`) + `llms.txt` + `nav-v2.txt` (129 links da navegação v2 extraídos — evidência de existência para stubs externos). Downloads **antes** de modelar, como mandado.
3. **16 modelos** em `modelos/<nome>.md`, um por endpoint, estrutura ODG embutida (nó + campos com slot/match_role/vocab + metadados de endpoint + arestas + lacunas + QA). Passada 4 (prosa) executada nos 5 endpoints de escrita e em todas as páginas com notas/observações.
4. **Consolidações:** `GRAFO.md` (16 nós + 13 stubs externos + 61 arestas), `LACUNAS.md` (consolidado deduplicado), este relatório.

## Descobertas mais relevantes (vêm todas da prosa — confirmam o achado do piloto)

- **Escrita fantasma em contato:** `pedido.incluir` atualiza o cadastro do cliente **por padrão** (`atualizar_cliente` padrão "S") — aresta `writes` 0.5.
- **Criação implícita de marcador:** descrição inexistente cria marcador novo — aresta `writes` 0.5.
- **"Campos de código buscam registros existentes"** e carregam dados do banco — `cliente.codigo`, `item.codigo` são chaves de resolução, não só dados.
- **Full-replace no alterar:** "A alteração substitui completamente os dados anteriores" + restrição de situação ("aberto"/"aprovado").
- **Zero resultados é ERRO** (codigo_erro 20) nas pesquisas de contatos/produtos — steering crítico para agente.
- **Erro por registro com status global "OK"** em incluir-contato — validação tem que checar `registros[].registro.status`.
- **`idListaPreco` recalcula preços** na pesquisa de produtos — candidato documentado a `default_source` de `item.valor_unitario`.

## Estatísticas

| métrica | valor |
|---|---|
| Endpoints modelados | 16/16 (5 escrita, 11 leitura; 0 destructive) |
| Nós no grafo | 16 modelados + 13 stubs externos |
| Arestas | **61**: 13 schema-match (0.85), 22 naming (0.7), 26 doc-note/prosa (0.5), 0 validated |
| Arestas por tipo | produces 47, consumes 1, writes 5, sequence 4, vocab incluso em produces, alternativa/reversão 4 |
| Entradas de erro modeladas | 23 documentadas com âncora + 6 registradas como inferred/unknown (lacuna) |
| Constraints IDL | 21 (Requires 8, relational 13) |
| Side effects documentados | 8 |
| Lacunas consolidadas | **73** (4 globais + 67 por endpoint/domínio + 2 de validação dinâmica) |
| Afirmações com proveniência | ~500 de campo (tabelas request/response; estimativa por contagem de linhas das tabelas) + 61 arestas + 23 erros + 21 constraints + 8 side_effects — todas `documented` com âncora ou `inferred` com evidência; nenhuma sem proveniência |
| Completude do checklist v3.2 | 100% dos endpoints de escrita com risk/semantics/errors/constraints (preenchido ou lacuna) |

## O que faltou (não feito / fora de alcance)

- **Passada 3 (embeddings)** não executada — ambiente sem sentence-transformers; os pares que ela resolveria foram para a passada 4 ou ficaram como naming 0.7.
- **Auditoria adversarial: pendente externa** — quem dispara é o orquestrador (spec v3.2). Cada modelo registra isso.
- **Validação dinâmica (fase 2):** nenhuma aresta `validated`; idempotência e erros indocumentados só se resolvem executando a API (L-VAL-1, L-VAL-2).
- **Inventário completo da v2:** missão limitada aos 16 endpoints do briefing; a nav completa (129 links) está congelada para uma Etapa 0 futura. Critérios de completude da Etapa 0 (≥95% de cobertura) não se aplicam a este escopo parcial.
- **Revisão amostral formal:** todos os 16 modelos foram extraídos diretamente da fonte congelada em contexto (cada página lida integralmente), o que cobre o espírito da amostragem; uma re-leitura independente por segundo agente continua pendente (auditoria externa).

## O que a skill/spec não cobriu (input para o ciclo de aperfeiçoamento)

1. **Render `.md` oficial por página (Mintlify)** — a spec prevê spec escondida e llms.txt, mas não o caso "sem spec, com render markdown por página". Vale entrar no Passo 0.1 como faceta: "tenta `<url>.md` antes de raspar HTML".
2. **llms.txt parcial** — índice agent-first que cobre só uma versão da API (v3) enquanto a alvo (v2) fica de fora. A regra "não raspar o que já está servido" precisa de complemento: "verificar cobertura do llms.txt contra o alvo antes de confiar".
3. **Taxonomia IDL sem "AtLeastOne"** — a constraint "ao menos um parâmetro de pesquisa deve ser informado" (pesquisar-pedidos) não encaixa em Requires/OnlyOne/AllOrNone/ZeroOrOne; foi registrada como `relational`. Candidato a extensão da taxonomia.
4. **Vocabs divergentes entre páginas da mesma API** (situacao: 3 formas; frete_por_conta: 2 formas; tamanhos de campo divergentes incluir vs obter) — a spec trata divergência entre FONTES, não dentro da mesma fonte; registrei como lacuna, mas não há mecanismo normativo para isso (zombie intra-fonte?).
5. **Endpoints de tabela de domínio sem schema de retorno** (tabelas-formas-pagamento, tabelas-pedido) — a spec assume que vocab se resolve na tabela; aqui a própria tabela é indocumentada. Lacuna registrada; skill poderia prever o caso.
6. **Estabilidade 3× executada por 1 agente no mesmo contexto** — o procedimento (re-escrever sem olhar) é parcialmente comprometido quando extrator e re-extrator são o mesmo agente na mesma janela; fiz re-leitura independente do trecho a cada passagem, mas a variante multiagente da spec é mais forte. Registrar como limitação metodológica da execução solo.
