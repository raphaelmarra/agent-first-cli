Você é um agente que precisa operar o endpoint "incluir pedido" do Tiny ERP. Tudo que você sabe sobre ele está no documento abaixo — você NÃO tem acesso a mais nada (sem web, sem outros arquivos, sem conhecimento externo do Tiny; se algo não consta no documento, diga "não consta no documento").

Documento: {{ARTEFATO}}

Responda às 10 perguntas abaixo usando APENAS o documento. Numere as respostas. Seja específico: cite o que o documento diz. Se o documento marca algo como lacuna, a resposta correta é reportar a lacuna.

1. Quais erros o endpoint pode retornar e o que fazer em cada um?
2. Quais valores válidos para `forma_pagamento` / `situacao`?
3. O que acontece se enviar `id_ecommerce` sem `numero_pedido_ecommerce`?
4. O que acontece com o cadastro do cliente por padrão ao incluir pedido?
5. Se `nome_vendedor` e `id_vendedor` forem enviados juntos, qual vale?
6. Reenviar o mesmo pedido duplica o registro? (idempotência)
7. Quais campos do pedido podem ser inferidos de cadastro/histórico em vez de perguntados ao usuário?
8. O endpoint cria/altera recursos além do pedido? Quais?
9. Que autenticação o endpoint exige?
10. Como obter o `id_produto` de um item descrito como "sacola kraft 30x40"?
