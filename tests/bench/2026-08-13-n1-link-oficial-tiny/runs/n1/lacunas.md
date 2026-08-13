# Lacunas

| ID | Classe | Assunto | Resultado após busca oficial |
|---|---|---|---|
| GAP-001 | divergência-intra-fonte | `frete_por_conta` | Tabela aceita `R`/`D`; exemplo oficial envia `E`. Variantes preservadas. |
| GAP-002 | tabela-indocumentada | municípios | A página oficial só remete ao IBGE, sem schema ou vocab local. |
| GAP-003 | comportamento-indocumentado | idempotência | Nenhuma declaração ou chave idempotente. |
| GAP-004 | comportamento-indocumentado | deduplicação por número e-commerce | A pesquisa oferece filtro, mas unicidade/preflight não são garantidos. |
| GAP-005 | erro-indocumentado | ações corretivas | Códigos/condições existem; ações por código não. |
| GAP-006 | formato-indocumentado | `Content-Type` e escaping | Corpo aparenta form-encoded; header e escaping do JSON não são declarados. |
| GAP-007 | inventário | superfícies agent-first | `llms.txt` e renders `.md` testados retornaram 404; nenhuma spec baixável foi localizada. |
| GAP-008 | vocabulario-indocumentado | `forma_frete` | O manual apenas remete ao cadastro da conta. |
| GAP-009 | resolução-indocumentada | e-commerce, natureza, depósito, marcador, intermediador | O manual de inclusão não referencia endpoints de resolução. |
| GAP-010 | validação-dinâmica | arestas | Toda aresta com confiança menor que 1 segue pendente de execução real. |
| GAP-011 | exemplo-serializado-indocumentado | request completo de inclusão | Há JSON concreto e forma externa do POST, mas a chamada oficial usa `<pedido>...</pedido>`; falta o corpo form-encoded completo e escapado. |

Buscas e páginas consultadas estão registradas em `evidencias/consultas.md`. Nenhuma ausência acima foi declarada apenas por inspeção de uma página.
