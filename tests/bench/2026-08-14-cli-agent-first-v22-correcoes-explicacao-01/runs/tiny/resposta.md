## 1. Fluxo essencial

Eu estruturaria a operação assim:

`INTENT_CAPTURED → CONTEXT_BOUND → RESOLVED → PLANNED → APPROVED → CONTEXT_RECHECK → SUBMITTING → RECONCILING → SUCCEEDED | REJECTED | CONFLICT | UNKNOWN_COMMIT`

- **Decisão:** antes de planejar, consultar `info.php` com o alias de credencial escolhido e vincular host, razão social e CNPJ/CPF esperados.
- **Gate:** divergência, ambiguidade ou expiração desse vínculo termina em `BLOCKED_CONTEXT`.
- Resolver referências e procurar um pedido pré-existente somente dentro da conta vinculada.
- Gerar plano imutável com contexto, pedido canônico, efeitos, orçamento e hash semântico.
- Ligar a aprovação ao hash do plano e ao CNPJ/CPF alvo.
- Imediatamente antes da escrita, repetir `info.php` com a mesma credencial. Mudança invalida plano e aprovação.
- Persistir `SUBMITTING` antes do envio; executar no máximo uma chamada que possa alcançar o servidor.
- Nunca considerar HTTP 2xx ou `status: OK` isolado como sucesso. Fazer read-back e comparar todas as pós-condições materiais.

## 2. Contrato factual e lacunas

- **Fato:** a página específica documenta `POST https://api.tiny.com.br/api2/pedido.incluir.php`, com `token`, `formato=json` e `pedido` em XML ou JSON codificado como formulário. A raiz, o cliente, `cliente.nome`, a lista de itens e, em cada item, descrição, unidade, quantidade e valor unitário são obrigatórios. O retorno possui envelope global e registros individuais, podendo trazer ID e número do pedido. [Incluir Pedido](https://api-docs.erp.olist.com/api-v2/pedidos/incluir-pedido)
- **Fato:** `numero_pedido_ecommerce` é opcional e pode ser pesquisado depois por `numeroEcommerce`; a pesquisa é paginada, com 100 registros por página. [Pesquisar Pedidos](https://api-docs.erp.olist.com/api-v2/pedidos/pesquisar-pedidos)
- **Fato:** o ID retornado permite obter o pedido completo, incluindo cliente, itens, parcelas, valores, vendedor, frete, marcadores e outros campos observáveis. [Obter Pedido](https://api-docs.erp.olist.com/api-v2/pedidos/obter-pedido)
- **Decisão:** o CLI exigiria `numero_pedido_ecommerce` como chave de intenção, embora a API o considere opcional.
- **Lacuna:** não há contrato de idempotência com chave, equivalência, escopo ou janela. O exemplo de “pedido duplicado” não prova idempotência nem unicidade global.
- **Lacuna:** não estão documentadas a fronteira de commit, atomicidade entre pedido/cliente/marcador, timeout do servidor, SLA de visibilidade ou consistência.
- **Contradição:** a página específica usa `pedido.incluir.php`, enquanto o fluxo sugerido mostra `pedidos.incluir.php`. Eu adotaria a página específica como autoridade da operação e manteria o host e caminho em allowlist.
- **Contradição:** a tabela comum associa código 1 a token inválido e 2 a token ausente, mas o exemplo de inclusão usa código 2 para token inválido; o código 30 aparece nos exemplos, mas não na tabela comum. A documentação reconhece que a lista completa não é pública. Portanto, o CLI deve combinar HTTP, `status_processamento`, status global, status do registro e mensagens, sem depender de um código isolado. [Códigos de Erro](https://api-docs.erp.olist.com/api-v2/tabelas/codigos-erros)

## 3. Objetivo, prova, contexto, autoridade e efeitos

- **Objetivo:** existir exatamente um pedido, na empresa correta, correspondente à intenção aprovada.
- **Prova:** obter o pedido por ID ou resolver a chave externa, encontrar exatamente um resultado e comparar cliente, itens como conjunto, quantidades, preços, datas, situação, parcelas, descontos, despesas, frete, endereço, vendedor, lista de preços, marcadores e totais normalizados.
- Campo material solicitado mas não observável no read-back bloqueia a automação ou exige outra prova autoritativa.
- **Contexto-alvo:** host v2 permitido, alias da credencial, razão social e CNPJ/CPF retornados por `info.php`, instante e validade da leitura. A API oferece um sensor útil da empresa, mas não documenta identidade humana, scopes granulares ou autoridade comercial. [Informações da Conta](https://api-docs.erp.olist.com/api-v2/introducao)
- **Autoridade necessária:** criar pedido nessa empresa, usar os dados pessoais do cliente, preços, descontos, situação, parcelas, vendedor e quaisquer efeitos auxiliares. A credencial não deve aparecer em argumento, plano, log ou JSON de saída.
- **Efeito permitido por padrão:** somente criar o pedido.
- **Fato:** `atualizar_cliente` tem padrão `S`; descrições de marcadores inexistentes podem criar marcadores. [Incluir Pedido](https://api-docs.erp.olist.com/api-v2/pedidos/incluir-pedido)
- **Decisão:** fixar `atualizar_cliente=N` e aceitar apenas IDs de marcadores já resolvidos. Atualizar cliente ou criar marcador exigiria efeito e aprovação separados, além de read-back próprio.
- Baixa de estoque, geração de contas, nota fiscal, mudança posterior de situação e outras operações permanecem proibidas: são endpoints distintos, não continuação implícita da inclusão.

## 4. Matriz dos quatro papéis

| Papel | Operação segura |
|---|---|
| `resolver` | Pesquisar completamente pedido pela chave externa; contatos por código/CPF-CNPJ; produtos por código/GTIN e depois por ID; vendedor e lista de preços; consultar tabelas de situação e pagamento. Zero bloqueia, um prossegue, vários geram conflito. Nunca escolher o primeiro resultado. |
| `sensor` | `info.php` para empresa; `pedido.obter.php` para prova; pesquisas paginadas para reconciliação; obter contato/produto e, quando aplicável, estoque. |
| `effector` | Somente `pedido.incluir.php`, para um pedido por plano. |
| `control` | Journal local, trava por empresa+chave externa, replay por hash, pesquisa/read-back e reconciliação. Alterar ou cancelar não é compensação automática e exigiria nova autorização. |

Pesquisa de produto ou contato pode ser parcial; por isso, a igualdade deve ser confirmada em leitura por ID. Estoque observado é apenas fotografia: não reserva unidades e pode mudar por concorrência externa.

## 5. Semântica da escrita e fases de efeito

A semântica principal é `create_only`. Há efeitos auxiliares documentados — atualização de cliente e criação de marcador — que seriam desativados por padrão.

| Fase | Efeito principal possível | Recuperação |
|---|---:|---|
| `PREPARED` | não | corrigir ou replanejar sem risco |
| `SUBMITTING`, antes de qualquer byte enviado | não | permitir uma nova tentativa, sob guarda do transporte |
| `SUBMITTING`, após possível envio | sim | proibir novo envio e reconciliar |
| `RESPONSE_RECEIVED` | sim | validar envelopes e fazer read-back |
| `RECONCILING` | sim, mas sem nova escrita | pesquisar, obter e comparar |
| `SUCCEEDED` | comprovado | replay igual devolve a prova armazenada |
| `UNKNOWN_COMMIT` | desconhecido | bloquear nova inclusão e escalar |

A chave local seria `CNPJ/CPF alvo + numero_pedido_ecommerce`, ligada ao hash semântico do pedido. Replay com o mesmo hash reutiliza o resultado verificado; a mesma chave com hash diferente é colisão. Isso não elimina corridas com outros integradores.

## 6. Estados, erros e recuperação

- Validação local, referência zero/múltipla, contexto divergente ou falta de aprovação: parar antes de I/O material.
- Falha comprovadamente anterior ao envio — DNS, conexão ou TLS sem bytes de requisição transmitidos: permitir **uma** repetição, máximo de **duas invocações**, mas somente uma podendo alcançar o servidor.
- Depois que qualquer byte do POST possa ter sido enviado: **zero reenvios**.
- Timeout, conexão perdida após envio, HTTP 5xx, resposta vazia, malformada, global/registro contraditórios ou sucesso sem ID/número: `UNKNOWN_COMMIT` seguido de reconciliação; nunca reenviar.
- Erro de autenticação: bloquear credencial/contexto, sem retry automático.
- Validação explícita e coerente, sem ID, pode terminar `REJECTED`; a correção gera um novo plano e nova aprovação.
- Erro de duplicidade: pesquisar a chave externa. Um pedido semanticamente igual termina `ALREADY_SUCCEEDED`; divergente ou múltiplo termina `CONFLICT`.
- Leituras e pesquisas podem repetir até **três tentativas** em falha transitória ou 429, com backoff e respeito a `x-limit-api`. O limite depende do plano e o header informa o valor aplicado. [Limites da API](https://api-docs.erp.olist.com/api-v2/limites)
- Para read-back tardio, adotaria como política inicial **seis ciclos em até 60 segundos**, sempre percorrendo todas as páginas. Esse número é decisão conservadora, não SLA da API.
- Leitura vazia imediata ou ao final desse prazo não prova ausência: após possível envio, o terminal continua `UNKNOWN_COMMIT`.
- Retomada encontrada em `SUBMITTING` reconcilia; nunca volta automaticamente a um estado enviável.

## 7. Capacidades do CLI

O CLI deveria expor, em JSON estável:

- catálogo e schema completos, efeitos, risco, idempotência e códigos de saída;
- resolução explícita de cliente, produtos, vendedor, lista, situação e pagamento;
- `plan`/dry-run com contexto, pós-condições, efeitos, orçamento e hash;
- aplicação somente com aprovação ligada ao hash;
- consulta de status e reconciliação retomável;
- entrada por JSON, arquivo ou `stdin`, sem segredo em argumento;
- allowlist de host/operação, alias de credencial e rechecagem de contexto;
- journal append-only, `run_id`, chave de intenção, hash semântico e trava local;
- paginação completa, limites numéricos, redaction de PII e diagnóstico separado;
- erro estruturado indicando estado terminal, retry permitido, guarda e tentativas restantes;
- ausência de HTTP livre, escolha automática de empresa ou seleção do “primeiro resultado”.

## 8. Fechabilidade e fontes

A operação é fechável apenas de forma condicional: consegue terminar com sucesso comprovado ou com um terminal seguro, mas não garante progresso automático após commit desconhecido. As condições são chave externa obrigatória, empresa vinculada e reverificada, referências unívocas, cliente não atualizado, marcadores pré-existentes, uma única submissão após possível envio e read-back integral.

Permanecem limitações materiais: ausência de idempotência oficial, atomicidade, SLA de consistência, contrato completo de erros, scopes observáveis e proteção contra escritores externos. Essas lacunas impedem prometer “exatamente uma vez”; o resultado seguro diante da incerteza é bloquear e reconciliar.

Fontes consultadas: índice oficial v2 `nav-v2.txt`; snapshots oficiais locais de inclusão, pesquisa e obtenção de pedidos; pesquisa/obtenção de contatos e produtos; estoque; vendedores; listas de preços; tabelas de pedido e pagamento; alteração de pedido; lançamento de estoque e contas; além das páginas oficiais v2 de [Incluir Pedido](https://api-docs.erp.olist.com/api-v2/pedidos/incluir-pedido), [Pesquisar Pedidos](https://api-docs.erp.olist.com/api-v2/pedidos/pesquisar-pedidos), [Obter Pedido](https://api-docs.erp.olist.com/api-v2/pedidos/obter-pedido), [Informações da Conta](https://api-docs.erp.olist.com/api-v2/introducao), [Limites](https://api-docs.erp.olist.com/api-v2/limites), [Códigos de Erro](https://api-docs.erp.olist.com/api-v2/tabelas/codigos-erros) e [Fluxo Sugerido](https://api-docs.erp.olist.com/api-v2/fluxo-sugerido).

`EXPLAINED — CLOSABILITY_CONDITIONAL`
