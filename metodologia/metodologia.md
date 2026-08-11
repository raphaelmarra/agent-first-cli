# Metodologia replicável — como nasce uma "CLI inteligente"

> **Status: v1 dedutiva (rascunho fundador, 11/08/2026).** Está sendo substituída etapa a etapa pelos documentos de `metodologia/nucleo-1/`, destilados de casos reais. O Passo 3 (mapear dependências) já virou a Etapa 1 (`nucleo-1/etapa-1-grafo-dependencias.md`); o inventário prévio virou a Etapa 0. Os passos 4–7 (FSM, DMN, idempotência, JSON de saída) seguem vigentes até a Etapa 2.

Roteiro fixo para transformar **qualquer endpoint de qualquer API** num comando agent-first, executável por agentes de IA, chegando sempre ao mesmo resultado. São 7 passos, sempre na mesma ordem. A ordem é o método: pular passo = retrabalho.

> A API usada nos exemplos deste documento é o Tiny ERP, mas **nenhum passo depende do Tiny** — troque a API, o roteiro é o mesmo.

---

## Passo 1 — Declarar a tarefa de negócio

Nome verbo.objeto: `pedido.criar`, `cliente.cadastrar`, `estoque.ajustar`.
Uma frase: "cria um pedido completo no Tiny a partir de dados parciais e ambíguos".

## Passo 2 — Escrever o contrato (antes de qualquer código)

Arquivo em `contratos/<tarefa>.md` + `<tarefa>.schema.json` contendo:

- **Entrada** — o que o agente tem (parcial, ambíguo): ex. `{ cliente: "Fabiana", itens: [{descricao: "sacola kraft 30x40", qtd: 500}] }`
- **Saída** — o JSON agent-first (ver passo 7)
- **Pré-condições** — o que precisa existir (cliente válido, SKU válido, lista de preço)
- **Erros tipados** — `CLIENTE_NAO_ENCONTRADO`, `MATCH_AMBIGUO`, `SKU_INVALIDO`, `TINY_TIMEOUT`...
- **Pós-condições** — como verificar que deu certo (read-after-write)

## Passo 3 — Mapear dependências da API

Para cada pré-condição, qual endpoint da API alvo resolve (exemplo com Tiny):

```text
cliente válido   → pesquisar contatos (e cadastrar contato, se não existir)
SKU válido       → pesquisar produtos
lista de preço   → histórico do cliente + tabela de preços
pedido           → incluir pedido
```

## Passo 4 — Desenhar a máquina de estados

Estados padrão (toda tarefa usa os mesmos):

```text
coletando → resolvendo → aguardando_hitl → executando → verificado
                ↑_____________|  (HITL devolve decisão, re-retoma)
```

Estado persistido a cada transição (durable workflow) → o agente pode retomar com `pedido.criar --resume <id>`.

## Passo 5 — Regras de decisão (DMN simplificado)

Tabela de regras por tipo de resolução. Exemplo para cliente:

| Condição | Ação |
|---|---|
| 1 candidato, score ≥ 0.9 | aceita automático |
| score 0.6–0.9 ou >1 candidato | HITL: lista candidatos no JSON e pausa |
| nenhum candidato | propõe `cliente.cadastrar` (HITL) |

Score = evidências combinadas: nome (fuzzy), documento, cidade, histórico de compras.

## Passo 6 — Executar com idempotência

- Toda escrita leva `chave_idempotencia` (hash da entrada + id da execução).
- Reexecutar o comando com a mesma chave retorna o resultado anterior, não duplica.
- Timeouts → estado `incerto` → reconciliação manual (`--reconciliar`).

## Passo 7 — Desenhar o JSON de saída (o produto)

Contrato de saída padrão, igual para toda tarefa:

```json
{
  "tarefa": "pedido.criar",
  "execucao_id": "px_20260811_fabiana_01",
  "estado": "aguardando_hitl",
  "resolvido": {
    "cliente": { "candidatos": [{"id": 123, "nome": "Fabiana Souza", "score": 0.87, "ultima_compra": "...", "lista_preco": "Atacado"}], "decisao": "hitl" }
  },
  "pendencias": [
    { "tipo": "confirmar_cliente", "opcoes": [123, 456], "acao_apos_decisao": "pedido.criar --resume px_... --cliente 123" }
  ],
  "erros": [],
  "verificacao": null
}
```

Princípio: **o agente nunca precisa executar um segundo comando para entender a situação** — só para agir sobre uma decisão.

---

## Prova de replicação

A metodologia só está validada em dois níveis:

1. **Segunda tarefa, mesma API** — ex.: `cliente.cadastrar` no Tiny nascendo pelos passos 1–7 e reutilizando estados (passo 4), tabela DMN (passo 5) e formato de saída (passo 7), escrevendo só o que é específico dela.
2. **Mesma metodologia, outra API** — um segundo caso em `casos/` (Stripe, WhatsApp API, ERP próprio...) produzindo o mesmo padrão de resultado sem adaptar os passos. Se algum passo precisar mudar por causa da API, o passo estava mal generalizado — corrige-se o passo, não o caso.
