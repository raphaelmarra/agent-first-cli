# Resultados — N2 em escala: 3 cadastros (pedido, cliente, produto)

**Executado:** 2026-08-11. Cenário commitado antes (`cenario.md`, `cbebb4f`). Auditoria leve do orquestrador (cadência de duas velocidades).

## Resposta às 2 perguntas do cenário

**Pergunta 1 — a skill generaliza para outras tarefas? SIM.** Os 3 contratos existem e passam nos gates:

| Tarefa | Contrato | Parse | Varredura lista-mestra | Notas |
|---|---|---|---|---|
| Cadastro de pedido | `contrato-criar-pedido.v031.yaml` (estresse) | OK | 73/73 | referência |
| Cadastro de cliente | `contrato-cadastro-cliente.v1.yaml` | OK (gate pegou ParserError linha 48 → corrigido) | 89/89 (73 + 16 L-INPR) | dedupe-first; ER só com CPF exato; `incerto` sem CPF → HITL |
| Cadastro de produto | `contrato-cadastro-produto.v1.yaml` | OK | 89/89 com disposição W19/A13/N57 | dedupe codigo→nome→gtin; **`origem` (obrigatório, vocab indocumentado) BLOQUEIA o pivot com prova de esgotamento** |

**Pergunta 2 — pipeline N1→N2 funciona para endpoint novo? SIM.** `incluir-produto` saiu de fonte raw congelada → modelo N1 (16 lacunas, 8 arestas, proveniência) → contrato N2 no mesmo dia, sem adaptação de processo. O N2 tratou as dependências fora dos 16 corretamente: fornecedor via sub-pivot de contato na mesma prévia, tags como stub declarado não-executado, categorias omitidas com warning. **Nada inventado.**

## Spot-checks de âncora (5, todos confirmados)

1. `cpf_cnpj` blocking-key em pesquisar-contatos (modelo linha 28) ✓
2. `origem` obrigatório com tabela indocumentada (L-INPR-3) → bloqueio do pivot com esgotamento ancorado ✓
3. Parse gates com saída colada nos 2 checklists ✓
4. Varredura 89/89 nas duas tarefas novas ✓
5. Stubs externos declarados sem comportamento inventado (tags, categorias) ✓

## Achados de escala (o que só aparece com >1 tarefa)

1. **Padrões se repetem entre tarefas:** dedupe-first, gate único, incerto, parser 2 camadas, warnings por lacuna — é a prova de que a skill transfere processo, não resposta (postmortem 0001 respondido: o valor está na consistência em escala).
2. **A varredura cresceu de 73 → 89 linhas** (lacunas do modelo novo entram na lista-mestra automaticamente). Lista-mestra precisa de manutenção incremental — candidata a ferramenta no N3.
3. **`origem` indocumentada como bloqueio fiscal:** o N2 recusou pivot sem vocab — comportamento ideal; sinaliza que validação dinâmica (credencial Tiny) destrava tarefas inteiras.
4. **Vocabulário de slots emergindo:** `situacao`, `codigo`, dedupe por blocking-key aparecem nos 3 contratos com o mesmo nome — o dicionário canônico de slots (backlog) está nascendo por indução.

## Veredito: N2 generaliza (3/3 tarefas, qualidade mantida, zero invenção)

## Artefatos

- `modelos-n1/incluir-produto.md` (N1 novo)
- `contratos/cadastro-cliente/` e `contratos/cadastro-produto/` (contrato + checklist + achados cada)
- `fontes/incluir-produto.md` (fonte congelada)
