# Auditoria adversarial — bancada N1 v3.4 (2026-08-12)

Auditor: agente explore independente, sem o raciocínio do executor. Fontes autorizadas: as 4 congeladas de `tests/tiny/fontes/`.

## Cobertura

- `incluir-pedido.md`: ~135 afirmações checadas (metadados, erros, constraints, exemplo serializado, ~86 campos, arestas + 14 links de nav, 12 lacunas).
- `incluir-contato.md`: ~100 afirmações checadas (idem; 7 links de nav; 10 lacunas).

## Afirmações que caíram (3, mesma raiz) + 1 inconsistência de rigor

1. `incluir-pedido.md` campo `numero_pedido_ecommerce` com `match_role: blocking-key, provenance: documented` → a fonte documenta a REJEIÇÃO de duplicata ("Pedido com número LOJA-2024-5678 já existe"), não a atribuição campo↔dedupe. **Corrigido:** `provenance: inferred` com evidência dividida.
2. `idempotent: false` com `provenance: documented` → mesma raiz. **Corrigido:** rejeição documented / atribuição do mecanismo inferred.
3. `when_not_to_use` sob bloco `provenance: documented` → mesma raiz. **Corrigido:** evidence declara a divisão documented/inferred.
4. (menor) Constraint de `pagamentos_integrados` sem lacuna para a condição de ocorrência "condicional" (o modelo irmão registrou a análoga). **Corrigido:** lacuna L13 adicionada (`semantica-indocumentada`).

## Exemplo serializado (alvo da v3.4)

**Documented de fato nos dois modelos.** Pedido: JSON idêntico à seção "Exemplo de Parâmetro JSON Simplificado" da fonte (diff byte-a-byte) + curl form-encoded fiel. Contato: curl idêntico; payload completo é tradução PHP→JSON declarada explicitamente como tal (sem travestismo).

## Registro

3 afirmações caíram (reclassificadas `documented`→`inferred`, não removidas — a evidência parcial existe e sustenta `inferred`), 1 lacuna adicionada. Correções aplicadas pelo orquestrador em 2026-08-12, conforme o roteiro (passo 2).
