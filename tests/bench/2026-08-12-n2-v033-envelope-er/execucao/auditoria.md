# Auditoria adversarial externa — bancada N2 v0.3.3 (2026-08-12)

Auditor: agente explore independente (gate externo), sem o raciocínio do executor. Fontes autorizadas: `tests/tiny/`, `skill-v033.md`, `envelope.schema.json`.

## CRÍTICOS (2) — corrigidos pelo orquestrador

1. **Âncora falsa por supergeneralização** — mapa de erros `auth.TOKEN_INVALIDO` com `fonte: "errors de todos os modelos"`: cod 2 consta em 10/16 modelos, não em todos. **Correção:** âncora reescrita com a cobertura real (10/16, lista dos 6 ausentes) + justificativa da globalidade (token obrigatório em toda chamada).
2. **FSM não-determinística em `incerto`** — duas transições com a mesma guarda `busca_vazia` saindo de `incerto` (para `executando` e para `aguardando_hitl`), desambiguação em prosa na `nota` — anula o propósito das guardas tipadas. **Correção:** guarda nova `busca_inconclusiva` (emenda de bancada ao vocabulário da skill, registrada na skill oficial e no snapshot) + regra "mesma guarda nunca sai duas vezes do mesmo estado".

## MENORES (3) — corrigidos

3. "ÚNICA pergunta do contrato" imprecisa (ramo de cliente inexistente também pede dados) → texto ajustado.
4. `campos_negocio: 11` não reproduzível → corrigido para 7 com a contagem declarada.
5. Justificativa da junção de slots sem fonte verificável → reescrita citando o contrato de referência v0.1 (verificado: `contrato-pedido-criar.v0.1.yaml:243` junta `[id_vendedor, id_lista_preco]`).

## Sólido sob ataque (amostras conferidas)

- Lista-mestra: 73/73 linhas reais, mapeamentos com destino justificado (amostra de 12).
- Gate de envelope reproduzido pelo auditor: PASS, 0 violações, `plano_hash` idêntico.
- Tabela de autonomia: 14 células amostradas, todas coerentes com a fonte citada.
- Âncoras de side effects/erros/constraints/blocking-keys: todas localizam.
- Esgotamento de `itens[].quantidade`: 5 classes reprovadas com âncoras que conferem.
- Coerência ER: default conservador consistente entre ER, prévia e FSM.

## Registro

Correções aplicadas pelo orquestrador em 2026-08-12; gates mecânicos re-rodados após as correções (parse OK; envelope PASS, 0 violações — `execucao/validacao-envelope.txt`). A emenda `busca_inconclusiva` é **achado de bancada**: entra na skill v0.3.3 candidata e fica registrada aqui e em resultados.md.
