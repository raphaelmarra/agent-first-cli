# Aplicação Núcleo 1 — `pedido.incluir` (Tiny API v2)

> Primeira aplicação indutiva da metodologia do Núcleo 1: inferência produtor–consumidor (RESTler) + fallback LLM (KAT) sobre uma fonte HTML sem spec.
> Fonte: [api2-pedidos-incluir](https://tiny.com.br/api-docs/api2-pedidos-incluir), raspada em 2026-08-11.
> Endpoint: `POST https://api.tiny.com.br/api2/pedido.incluir.php` — params form-encoded: `token`, `pedido` (JSON/XML serializado), `formato`.

## Passo 1 — Matéria-prima

HTML solto, sem spec máquina-legível. Tabela de request (~80 campos), tabela de response (envelope `retorno`), 15 notas de rodapé com regras de negócio, exemplos de chamada. **As notas de rodapé são onde mora o valor** — e nenhum parser de spec as leria.

## Passo 2 — Arestas por matching estático (campos `id_*` / `codigo`)

Cada campo de request que referencia outro recurso vira uma aresta **consumida**:

| Campo do request | Recurso referenciado | Produtor provável (v2) | Confiança |
|---|---|---|---|
| `id_produto` / `codigo` (item) | Produto | `produto.incluir` → `produto.pesquisa` / `produto.obter` | alta (nota 7 confirma: "pesquisar se o produto está cadastrado") |
| `id_lista_preco` | Lista de preços | `lista.preco.obter` (v2: endpoints de lista de preço) | média |
| `marcador.id` / `marcador.descricao` | Marcador | `marcador.pesquisa` (nota 13: descrição inexistente **cria** marcador novo) | alta |
| `id_vendedor` / `nome_vendedor` | Vendedor | endpoints de vendedor (nota 8: erro se não localizado) | alta |
| `id_ecommerce` (+ `numero_pedido_ecommerce`) | E-commerce cadastrado | configuração de e-commerces (nota 10: id só vale com numero_pedido_ecommerce) | alta |
| `cliente.cpf_cnpj` / `cliente.nome` | Contato | `contato.incluir` / `contato.pesquisa` | alta (comportamento implícito, ver passo 3) |
| `id_natureza_operacao` | Natureza de operação | endpoints de natureza de operação | média |
| `forma_pagamento`, `forma_envio`, `forma_frete`, `situacao` | Tabelas de domínio do Tiny | endpoints de tabelas auxiliares | baixa (sem id, match por código string) |

## Passo 3 — Arestas por inferência semântica (fallback LLM, estilo KAT)

O que o matching estático **não** pega e as notas de rodapé revelam:

- **Cliente é criado/atualizado implicitamente.** Nota 6: `atualizar_cliente` default `"S"` — incluir pedido **sobrescreve o cadastro do cliente** por padrão. Aresta escondida de escrita: `pedido.incluir → contato.alterar`. ⚠️ Armadilha grave para agentes.
- **`pedido.incluir` é produtor fantasma de 3 recursos**: marcador (nota 13), intermediador (nota 14: busca nome+cnpj, cria se não existir) e cliente (acima). Um endpoint de "inclusão" que escreve em 4 domínios.
- **Acoplamentos entre campos do próprio request**: `id_ecommerce` exige `numero_pedido_ecommerce` (nota 10); `nome_vendedor` é ignorado se `id_vendedor` presente (nota 9); `cpfConsumidorFinal` exige nome exato do consumidor final configurado (nota 15).
- **`id_produto`/`codigo` disparam lookup interno** (nota 7): se o produto existe, "os demais campos são carregados do cadastro" — o request é parcialmente sobrescrito pelo servidor.

## Passo 4 — Arestas produzidas (da tabela de response)

Response: envelope `retorno` com `registros[].registro` contendo:

- **`registro.id`** (int) — identificador do pedido na Olist → **consumido por**: `pedido.obter`, `pedido.alterar`, `pedido.alterar.situacao`, endpoints de estoque/faturamento do pedido.
- **`registro.numero`** (int) — número de exibição do pedido.
- `sequencia`, `status` por registro, `erros[]` por registro.

## Passo 5 — Lacunas registradas (não inventar)

- [ ] Nota (2) da tabela de response diz que `registros[]` aparece "somente caso o status seja **diferente** de OK" — contradição aparente (provável erro da doc; o sucesso também retorna o registro com id). **Validar com chamada real.**
- [ ] Rate limit do endpoint — não documentado.
- [ ] Idempotência: reenviar o mesmo pedido duplica? (relevante pro passo 5 do fluxo `pedido.criar`)
- [ ] Enum completo de `situacao`, `forma_pagamento` etc. — referenciados como "tabelas" mas sem valores na página.
- [ ] `status_processamento`: valores da "Tabela de Status de Processamento" não estão na página.

## O que este exercício validou na metodologia

1. **O grafo sai.** Mesmo de HTML puro, matching de `id_*` + leitura das notas produziu 8 arestas consumidas e 2 produzidas com confiança anotada.
2. **O fallback LLM não é opcional no caso BR** — as 3 descobertas mais importantes (escrita fantasma em cliente, criação de marcador/intermediador, acoplamento id_ecommerce) vieram das notas de rodapé, não dos campos.
3. **Confiança por aresta funciona** como mecanismo honesto: arestas de matching direto = alta; de prosa = anotar e mandar pra validação dinâmica (fase 2).
