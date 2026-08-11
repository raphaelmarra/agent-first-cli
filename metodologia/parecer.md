# Parecer técnico — a lista de 20 padrões está certa?

Resposta curta: **está correta como mapa conceitual, errada como checklist de implementação.**

Os padrões citados são todos reais e aplicáveis. Mas eles pertencem a três categorias bem diferentes, e tratar os 20 como coisas "para implementar" levaria a um orquestrador de 6 meses quando o objetivo é um CLI útil em dias.

## Categoria 1 — Núcleo (implementar desde o dia 1)

São 6 peças que, juntas, já entregam 90% do valor:

| Padrão | Implementação realista |
|---|---|
| Task-Based Tool | 1 comando por tarefa de negócio (`pedido.criar`), não por endpoint |
| Design by Contract + Contract-First | 1 arquivo de contrato por tarefa: entrada, saída, erros, pré/pós-condições (JSON Schema) |
| Entity Resolution | Busca + score de match por evidências (nome, doc, histórico) — função pura, testável |
| HITL | O JSON de saída declara `pendencias[]` com o que precisa de decisão humana; o CLI pausa e retoma |
| Idempotência | Chave de idempotência por operação; reexecutar o mesmo comando não duplica pedido |
| Read-after-write Verification | Depois de escrever, relê e compara — reporta divergência no JSON final |

## Categoria 2 — Nome bonito para coisa simples (implementar a versão simples)

| Padrão | Versão simples suficiente |
|---|---|
| Finite-State Machine | Um enum com ~5 estados (`coletando`, `resolvendo`, `aguardando_hitl`, `executando`, `verificado`) persistido em arquivo/banco |
| Durable Workflow | Salvar o estado a cada transição. É só isso. |
| DMN | Uma tabela de regras `se/então` em código ou YAML (ex.: "score ≥ 0.9 → auto-aceita; 0.6–0.9 → HITL; < 0.6 → rejeita") |
| Process Manager / Workflow Orchestration | Uma função `avançar(estado) → próximo estado` por tarefa |
| API Façade + Gateway Aggregation | O próprio CLI — ele já é a fachada que agrega chamadas do Tiny |
| Application Service (DDD) | O módulo da tarefa (`pedido.js`), que coordena cliente/produto/preço/pedido |
| Anti-Corruption Layer | Um módulo `tiny/` que traduz payloads do Tiny ↔ modelo interno |
| Knowledge Compilation / Partial Evaluation | A documentação do endpoint **destilada no contrato** — o agente não precisa raciocinar sobre a doc, só sobre o JSON |

## Categoria 3 — Só quando a dor aparecer (não implementar agora)

- **Saga Pattern** — só faz sentido quando uma tarefa fizer **múltiplas escritas** com necessidade de compensação (pedido + financeiro + estoque). Criar pedido sozinho não precisa.
- **HTN** — decomposição hierárquica já acontece naturalmente no desenho do fluxo; formalizar em planner HTN é peso morto.
- **BPMN** — útil como *diagrama de documentação* do fluxo (1 desenho por tarefa), não como engine executável.
- **Idempotência e reconciliação avançada** — reconciliação manual (listar operações incertas) basta até haver volume.

## A relação proposta está correta?

Sim, com um ajuste de ordem:

```text
Contrato da tarefa          <- primeiro, é a fonte da verdade
→ Application Service
→ FSM (estados + transições)
→ Entity Resolution (score)
→ DMN/HITL (regras de decisão)
→ APIs do Tiny (via façade/ACL)
→ Idempotência
→ Read-after-write → JSON final verificado
```

## Recomendação

1. **Começar pelo contrato, não pelo código.** Cada tarefa nasce como um `.md`/`.schema.json` em `contratos/`.
2. **Uma tarefa piloto completa** (`pedido.criar` no Tiny) antes de qualquer abstração. A metodologia "replicável" só se prova quando uma segunda tarefa reutilizar o esqueleto da primeira sem copiar lógica — e, em seguida, quando uma **segunda API** produzir o mesmo resultado pelos mesmos passos.
3. **A metodologia é o produto, o Tiny é o exemplo.** Nada no roteiro de 7 passos pode depender de detalhe do Tiny; dependência de API mora em `casos/`, nunca em `metodologia/`.
4. **O JSON de saída é o produto.** Ele é a interface com o agente — deve ser desenhado antes do fluxo interno: o que o agente precisa ver para dar match e validar sem executar comandos extras?
