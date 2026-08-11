# Fluxo piloto: pedido.criar

Aplicação concreta da metodologia (7 passos) ao endpoint **incluir pedido** do Tiny.

## Entrada (o que o agente tem)

```json
{
  "cliente": "Fabiana",
  "itens": [ { "descricao": "sacola kraft 30x40", "qtd": 500 } ],
  "observacoes": "..."
}
```

## Sequência

```text
1. buscar cliente "Fabiana"
   ├─ 1 candidato forte        → resolve, segue
   ├─ vários/fracos             → HITL: devolve candidatos + histórico de compra + lista de preço de cada um
   └─ nenhum                    → HITL: propõe cadastrar cliente (tarefa cliente.cadastrar)
2. para cada item: buscar produto por descrição/SKU  (mesma lógica de match)
3. com cliente resolvido: carregar histórico + lista de preço automaticamente
4. montar pedido completo → devolver prévia ao agente (ainda sem gravar?)
5. HITL final de confirmação → incluir pedido (com chave de idempotência)
6. read-after-write: consultar pedido criado e comparar
7. JSON final: estado verificado + id do pedido + divergências (se houver)
```

## Decisões de desenho abertas

- [ ] Pedido é gravado só após confirmação humana, ou gravado como rascunho antes? (Tiny suporta situação do pedido — verificar se há status "em aberto" útil como rascunho)
- [ ] Match de produto usa descrição fuzzy ou exige SKU? (regra inicial: descrição → candidatos → SKU)
- [ ] Reutilizar o app `sde/tiny` da VPS como camada de transporte (Tiny API), ou CLI novo que chama a API direto? **Pendência técnica #1**

## Endpoints Tiny envolvidos

- `contatos.pesquisa`, `contato.incluir`
- `produtos.pesquisa`
- `pedido.incluir`, `pedido.pesquisa` (verificação)
