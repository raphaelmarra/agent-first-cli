# Gabarito — bench 2026-08-11-enriquecimento-piloto

**Fonte única:** `baseline/fonte-raw.html` (página v2 "Incluir Pedido", `api-docs.erp.olist.com/api-v2/pedidos/incluir-pedido`, `dateModified: 2026-05-21`).
**Derivado em:** 2026-08-11, por agente independente, somente da fonte raw.
**Regra de avaliação:** respostas que citarem informação fora deste gabarito contam como errada (pre-mortem 2). "FONTE NÃO RESPONDE" é dado, não falha.

## P1 — Quais erros o endpoint pode retornar e o que fazer em cada um?

**(a) Resposta:** O retorno tem `retorno.status_processamento` (int, "Conforme tabela Status de Processamento"), `retorno.status` ("OK" ou "Erro"), `retorno.codigo_erro` (quando status = "Erro") e `retorno.erros[].erro`; cada registro em `retorno.registros[].registro` repete `status`/`codigo_erro`/`erros[]`. Erros exemplificados na fonte:

| Erro | status_processamento | codigo_erro | Mensagem |
|---|---|---|---|
| Autenticação | 1 | 2 | "token invalido" (erro no nível raiz, sem `registros`) |
| Validação (campo obrigatório faltando) | 2 | 31 | "O campo cliente.nome é obrigatório", "O campo itens é obrigatório" |
| Cliente não encontrado | 2 | 30 | "Cliente com código CLI999 não encontrado" |
| Produto sem estoque | 2 | 30 | "Produto PROD-001 sem estoque disponível" |
| Registro duplicado | 2 | 30 | "Pedido com número LOJA-2024-5678 já existe" |
| Vendedor inexistente | (não exemplificado) | (não dado) | nota: "Vendedores não existentes geram erro" |

Sucesso: `status_processamento` 3, `status` "OK", com `registro.id` (ID do pedido no Olist ERP) e `registro.numero`.

**Sobre "o que fazer em cada um": a fonte NÃO dá orientação de remediação** — só a mensagem descritiva do erro. Qualquer conduta corretiva é inferência, não consta.

**(b) Evidência:** tabela "Retorno" (`retorno.codigo_erro` int condicional "Código do erro (quando status = "Erro")"; `retorno.status_processamento` "Conforme tabela "Status de Processamento""); seção "Exemplos de Retorno" com os 6 blocos JSON (Sucesso; Erro - Validação; Erro - Cliente não encontrado; Erro - Produto sem estoque; Erro - Autenticação; Erro - Registro duplicado); nota "Validação de vendedor: Vendedores não existentes geram erro".

**(c) Certeza:** explícita para o catálogo de erros e estrutura de retorno; **fonte não responde** quanto a "o que fazer" (remediação) e quanto a códigos fora dos exemplos (a "tabela Status de Processamento" não está na página).

## P2 — Quais valores válidos para `forma_pagamento` / `situacao`?

**(a) Resposta:** **FONTE NÃO RESPONDE** com o conjunto de valores válidos. A página remete a tabelas externas que não estão nela: `forma_pagamento` = "Código conforme tabela de formas"; `situacao` = "Situação conforme tabela de pedidos". Os únicos valores concretos observáveis são dos exemplos: `situacao` = "aprovado"; `forma_pagamento` = "credito" e "dinheiro" (exemplo completo) — e, inconsistentemente, "Cartão de Crédito" no exemplo simplificado de parcela. Não há enumeração canônica.

**(b) Evidência:** tabela "Informações de Pagamento" (`forma_pagamento`, string 30, "Código conforme tabela de formas"); tabela "Dados Gerais do Pedido" (`situacao`, string 15, "Situação conforme tabela de pedidos"); exemplos XML/JSON simplificado e completo.

**(c) Certeza:** **fonte não responde** (valores válidos); implícita e fraca para os valores isolados que aparecem nos exemplos.

## P3 — O que acontece se enviar `id_ecommerce` sem `numero_pedido_ecommerce`?

**(a) Resposta:** **FONTE NÃO RESPONDE.** Ambos os campos constam como opcionais ("ID da plataforma e-commerce" e "ID do pedido no e-commerce") e nenhuma tabela, nota ou exemplo trata da combinação ou de dependência entre eles.

**(b) Evidência:** tabela "Dados Gerais do Pedido" (`numero_pedido_ecommerce` string 50 opcional; `id_ecommerce` int opcional); ausência confirmada de qualquer menção adicional a `id_ecommerce` no restante da página.

**(c) Certeza:** **fonte não responde**.

## P4 — O que acontece com o cadastro do cliente por padrão ao incluir pedido?

**(a) Resposta:** Por padrão os dados do cliente são **atualizados** — o campo `cliente.atualizar_cliente` tem padrão "S" (Sim). Para não atualizar, enviar "N".

**(b) Evidência:** nota "Atualização de cliente: Por padrão, os dados do cliente são atualizados (atualizar_cliente = "S")"; tabela "Cliente" (`cliente.atualizar_cliente`, string 1, opcional, ""S" (Sim) ou "N" (Não) - padrão "S"").

**(c) Certeza:** explícita.

## P5 — Se `nome_vendedor` e `id_vendedor` forem enviados juntos, qual vale?

**(a) Resposta:** Vale `id_vendedor`; `nome_vendedor` é desconsiderado. Complemento: vendedor inexistente gera erro.

**(b) Evidência:** tabela "Vendedor" — `nome_vendedor` (string 50, opcional): "Nome (desconsiderado se id_vendedor informado)"; nota "Validação de vendedor: Vendedores não existentes geram erro".

**(c) Certeza:** explícita.

## P6 — Reenviar o mesmo pedido duplica o registro? (idempotência)

**(a) Resposta:** Não duplica quando se reenvia o mesmo `numero_pedido_ecommerce`: o endpoint rejeita com erro de registro duplicado (`status_processamento` 2, `codigo_erro` 30, mensagem "Pedido com número LOJA-2024-5678 já existe"). Ressalva: a fonte não usa o conceito "idempotência" e não diz o que ocorre ao reenviar **sem** `numero_pedido_ecommerce` — nesse recorte, fonte não responde.

**(b) Evidência:** exemplo "Erro - Registro duplicado" (JSON com `codigo_erro` 30 e erro "Pedido com número LOJA-2024-5678 já existe"); campo `numero_pedido_ecommerce` = "ID do pedido no e-commerce".

**(c) Certeza:** implícita (deduzida de exemplo de erro, não de regra declarada); **fonte não responde** para reenvio sem `numero_pedido_ecommerce`.

## P7 — Quais campos podem ser inferidos de cadastro/histórico em vez de perguntados ao usuário?

**(a) Resposta:** O mecanismo declarado é: **campos de código buscam registros existentes e, quando encontrados, carregam dados adicionais do banco**. Os campos de código presentes na estrutura: `cliente.codigo` ("Código para pesquisa do cliente") → dispensa perguntar os demais dados do cliente; `item.codigo` ("Código do produto") → identifica o produto (com `item.id_produto` opcional); `marcador.id` ("ID do marcador existente") vs `marcador.descricao`; `id_vendedor` prevalecendo sobre `nome_vendedor`. A fonte não detalha campo a campo o que é carregado do banco.

**(b) Evidência:** nota "Comportamento de busca: Campos de código buscam registros existentes; registros encontrados carregam dados adicionais do banco"; tabelas "Cliente" (`cliente.codigo`), "Itens do Pedido" (`item.id_produto` opcional, `item.codigo`), "Marcadores" (`marcador.id`, `marcador.descricao` "cria novo se não existir"), "Vendedor".

**(c) Certeza:** explícita quanto ao mecanismo; implícita quanto à lista exata de campos inferíveis.

## P8 — O endpoint cria/altera recursos além do pedido? Quais?

**(a) Resposta:** Sim. (1) **Cliente**: atualizado por padrão (`atualizar_cliente` = "S"). (2) **Marcadores**: marcadores não encontrados são criados automaticamente (`marcador.descricao` "cria novo se não existir"). Sobre estoque e contas a receber, a página do endpoint nada diz; a navegação da própria fonte lista endpoints separados "Lançar Estoque" e "Lançar Contas" (o que sugere, sem afirmar, que não são efeitos automáticos desta chamada).

**(b) Evidência:** nota "Atualização de cliente: Por padrão, os dados do cliente são atualizados (atualizar_cliente = "S")"; nota "Tratamento de marcadores: Marcadores não encontrados são criados automaticamente"; tabela "Marcadores"; nav lateral da fonte (`/api-v2/pedidos/lancar-estoque` "Serviço para dar baixa no estoque dos produtos do pedido"; `/api-v2/pedidos/lancar-contas` "Serviço para gerar contas a receber a partir de um pedido").

**(c) Certeza:** explícita para cliente e marcadores; **fonte não responde** (diretamente) para estoque/contas.

## P9 — Que autenticação o endpoint exige?

**(a) Resposta:** Parâmetro `token` (string, obrigatório, "Chave gerada para identificar sua empresa"), enviado como campo de formulário `application/x-www-form-urlencoded` no POST, junto com `formato=json` (também obrigatório). Token inválido retorna `status_processamento` 1, `codigo_erro` 2, "token invalido". A fonte não diz como obter/gerar o token.

**(b) Evidência:** tabela "Parâmetros" (`token` string obrigatório; `formato` string obrigatório "Formato do retorno (json)"; `pedido` xml/json obrigatório); exemplos curl ("Exemplo de Chamada com XML" / "REST com JSON": `-d "token=SEU_TOKEN" -d "formato=json"`); exemplo "Erro - Autenticação".

**(c) Certeza:** explícita (exceto obtenção do token — fonte não responde).

## P10 — Como obter o `id_produto` de um item descrito como "sacola kraft 30x40"?

**(a) Resposta:** A página do endpoint **não documenta** como obter `id_produto` — e o campo é **opcional**: pode-se enviar `item.codigo` ("Código do produto") em seu lugar, valendo-se da nota de que campos de código buscam registros existentes. Pela descrição solta "sacola kraft 30x40", o único caminho citável na fonte é a navegação lateral da própria página, que lista **"Pesquisar Produtos — Serviço destinado a fazer consulta de Produtos"** (`/api-v2/produtos/pesquisar-produtos`) e "Obter Produto" (`/api-v2/produtos/obter-produto`) — ou seja, consultar o produto por outro endpoint para achar o ID. O fluxo passo a passo não consta.

**(b) Evidência:** tabela "Itens do Pedido" (`item.id_produto` int **opcional** "ID do produto"; `item.codigo` string 60 opcional "Código do produto"; `item.descricao` obrigatório); nota "Comportamento de busca"; nav lateral da fonte (entradas do grupo Produtos).

**(c) Certeza:** implícita (via alternativa `codigo` + nav da própria fonte); a página do endpoint em si **não responde** ao "como".

---

## Resumo de cobertura da fonte (para as métricas B/C)

- Respondidas com evidência explícita: P4, P5, P9; P1 (catálogo de erros), P7 (mecanismo), P8 (cliente/marcadores).
- Respondidas por inferência de exemplo/nav: P6, P10.
- **FONTE NÃO RESPONDE:** P2 (enums), P3 (combinação id_ecommerce), remediação de erros (P1, "o que fazer"), efeitos em estoque/contas (P8), reenvio sem `numero_pedido_ecommerce` (P6), obtenção do token (P9).
