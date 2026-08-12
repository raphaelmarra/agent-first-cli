# Relatorio do pipeline ODG — Tiny v3

- Nos: 197 | Dominios: 28 | Arestas: 1494
- Duracao: 47.1s

## Arestas por passada

- pass1 (nome+tipo exato, 0.85): 156
- pass2 (naming, 0.7): 911
- pass3 (embedding, 0.6): 427

## Arestas por tipo

- consumes: 1494

## Fila passada 4 (LLM)

- Candidatos: 427 / 38612 pares = **1.106%** (limite 5% — OK)

## Integridade

- Arestas orfas: 0 (lint OK)
- Docs por dominio renderizados: 28

## Lacunas estruturais

- [ ] Dominio divergente em GET /formas-envio: inventario='logistica' vs grafo='formaenvio'
- [ ] Dominio divergente em GET /formas-envio/{idFormaEnvio}: inventario='logistica' vs grafo='formaenvio'
- [ ] Dominio divergente em GET /info: inventario='dadoempresa' vs grafo='info'
- [ ] Dominio divergente em GET /tags: inventario='tagproduto' vs grafo='tag'
- [ ] Dominio divergente em POST /tags: inventario='tagproduto' vs grafo='tag'
