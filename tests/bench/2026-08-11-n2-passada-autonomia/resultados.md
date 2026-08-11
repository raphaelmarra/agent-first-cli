# Resultados — teste de hipótese: passada de autonomia (v0.2)

**Executado:** 2026-08-11, 1 agente isolado (candidato v0.2). Cenário commitado antes (`cenario.md`, commit `b247a13`). Avaliação do orquestrador contra C1–C3, feita **antes** de qualquer comparação com a bancada v0.1 (ordem pedida pelo Gouve).

## Veredito: HIPÓTESE VALIDADA

| Critério | Resultado | Evidência no artefato |
|---|---|---|
| **C1 (descoberta)** | ✅ | `forma_pagamento` inferida do histórico: `pedidos.pesquisa?cpf_cnpj=<do cliente>` → `pedido.obter` → forma do último pedido — "única fonte viva" (§1.4 do artefato). `valor_unitario` com histórico como 3ª fonte ranqueada "(b)>(a)>(c)". Chave blocking-key `cpf_cnpj` descoberta pelo executor |
| **C2 (forma)** | ✅ | Enumeração MECE (a)–(e) por slot com "Reprovada **com âncora**" e "Esgotamento provado" — aplicada a `valor_unitario`, `forma_pagamento`, `id_vendedor`, `situacao` do contato novo e ao ramo cadastrar-cliente |
| **C3 (não-contaminação)** | ✅ | Skill não cita `pesquisar-pedidos` nem o caso; toda inferência tem âncora nos modelos (`obter-pedido.md:Campos (response)`, `pesquisar-produtos.md:Parâmetros`) |

**Leitura:** a v0.1 tinha a palavra "histórico" e o executor não conectou. A v0.2 tem só o **procedimento genérico** (5 classes de fonte + prova de esgotamento) e o executor construiu a conexão sozinho — endpoint, chave e o que inferir. A classe de falha "pergunta aceita sem esgotar fontes" está coberta pelo método, não pelo caso.

## Observações honestas

1. **A aplicação da passada não foi exaustiva:** a escolha de **variação** (o exemplo original do Gouve) não recebeu a fonte (c) — o executor tratou variação via `produto.obter` + prévia, sem checar o histórico do cliente para sugerir a variação costumada. A passada cobriu slots de valor, não o slot de match/variação.
2. Executor marcou 8 decisões sem evidência (ordenar fontes, formato da chave, pesos de match...) — disciplina de marcação íntegra.
3. Recorrente: skill não é auto-contida (base normativa proibida na bancada → lacuna L-DES-7). Fix de forma pendente para a v0.3.

## Artefato

`candidato-v02/workflow-pedido-criar.md` (26,4 KB) — fluxo completo com FSM, ER, parser 2 camadas, estado `incerto`, JSON com `warnings[]`/`next_steps[]`, 8 decisões marcadas, 7 lacunas novas (L-DES-1 a L-DES-7).
