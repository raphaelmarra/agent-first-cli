## Veredito

O endpoint **Incluir Pedido** é **condicionalmente fechável** como operação agent-first: é possível construir uma malha segura para um pedido por vez, com plano, aprovação, aplicação, releitura por ID e reconciliação por referência externa. Ele **não é fechável para autonomia total** apenas com a documentação pública, principalmente porque não há contrato de idempotência, consistência de busca, unicidade da referência externa, escopo de autorização nem catálogo completo e coerente de erros e efeitos.

A versão segura inicial deveria aceitar somente pedidos com cliente e produtos previamente resolvidos, referência externa exclusiva, efeitos laterais neutralizados ou aprovados e revisão humana dos valores. Qualquer timeout posterior ao possível envio deve resultar em `UNKNOWN_COMMIT`, nunca em reenvio automático.

## 1. Contrato factual confirmado

A página específica da operação documenta:

- Serviço: inclusão de um novo pedido de venda.
- Método e URL: `POST` em `https://api.tiny.com.br/api2/pedido.incluir.php`.
- Parâmetros obrigatórios da requisição: `token`, `formato` — documentado como `json` — e `pedido`, que pode conter XML ou JSON.
- Documento de entrada: raiz `pedido`, objeto `cliente` e lista `itens`.
- Campos inequivocamente obrigatórios:
  - `cliente.nome`, com tamanho documentado de 30;
  - para cada item: `descricao`, `unidade`, `quantidade` e `valor_unitario`;
  - a documentação também marca a lista de itens e o objeto de cada item como obrigatórios.
- Datas usam `dd/mm/aaaa`; decimais usam ponto.
- Há grupos opcionais para datas e situação, lista de preços, referência e plataforma de e-commerce, ordem de compra, dados cadastrais e entrega, marcadores, pagamento e parcelas, frete, desconto, despesas, observações, vendedor, natureza de operação, depósito, intermediador e pagamentos integrados.
- Se `intermediador` estiver presente, nome e CNPJ são condicionais obrigatórios. Em cada pagamento integrado, tipo, valor, CNPJ do intermediador, autorização e bandeira são documentados como obrigatórios.
- `id_vendedor` prevalece sobre `nome_vendedor`; vendedor inexistente gera erro.
- Campos de código acionam busca de registros existentes e podem fazer o servidor enriquecer os dados com informações cadastradas.
- `cliente.atualizar_cliente` aceita `S` ou `N` e o padrão documentado é `S`.
- Marcador enviado apenas por descrição pode ser criado se não existir.

Esses dois últimos comportamentos são efeitos laterais confirmados da inclusão, não detalhes cosméticos. [Incluir Pedido](https://api-docs.erp.olist.com/api-v2/pedidos/incluir-pedido)

O retorno documentado possui dois níveis:

- envelope global: `retorno.status_processamento`, `retorno.status`, código e mensagens globais de erro;
- registros: sequência, status do registro, código e mensagens próprias e, no sucesso, `id` e `numero` do pedido.

O exemplo de sucesso traz processamento `3`, status global `OK`, registro `OK`, `id` e `numero`. A tabela de processamento define `1` como erro de autenticação, `2` como validação ou dado não localizado e `3` como processamento bem-sucedido. [Códigos de Erro](https://api-docs.erp.olist.com/api-v2/tabelas/codigos-erros)

Há duas leituras úteis ao fechamento:

- **Obter Pedido** recebe o `id` e devolve o pedido completo, incluindo cliente, itens, parcelas, valores, situação, vendedor, frete, marcadores e outros campos condicionais. [Obter Pedido](https://api-docs.erp.olist.com/api-v2/pedidos/obter-pedido)
- **Pesquisar Pedidos** aceita, entre outros filtros, `numeroEcommerce`, devolve IDs e pagina em até 100 registros por página. Pelo menos um filtro é obrigatório. [Pesquisar Pedidos](https://api-docs.erp.olist.com/api-v2/pedidos/pesquisar-pedidos)

Também é factual que baixar estoque e gerar contas a receber são expostos como operações separadas: **Lançar Estoque** baixa o estoque do pedido, e **Lançar Contas** gera contas a receber a partir das parcelas. Isso demonstra que são capacidades distintas na API; não prova, porém, que configurações da conta nunca produzam automações laterais. [Lançar Estoque](https://api-docs.erp.olist.com/api-v2/pedidos/lancar-estoque), [Lançar Contas](https://api-docs.erp.olist.com/api-v2/pedidos/lancar-contas)

## 2. Objetivo e prova de sucesso

A meta não seria “receber HTTP 200” nem apenas “receber `status: OK`”. A pós-condição desejada seria:

> Existe exatamente um pedido, na conta correta, correspondente à intenção aprovada, e nenhuma segunda tentativa foi enviada enquanto o primeiro resultado permaneceu incerto.

Eu distinguiria três evidências:

1. **Aceitação pela escrita:** envelope global e registro específico indicam sucesso e fornecem `id` e `numero`.
2. **Confirmação de negócio:** uma chamada independente a Obter Pedido pelo `id` devolvido encontra o pedido e os campos relevantes coincidem com o plano aprovado.
3. **Ausência de confirmação:** sem releitura válida, o resultado permanece pendente ou desconhecido; não vira sucesso por inferência.

A comparação de read-back abrangeria, conforme usados no plano:

- conta/empresa;
- `id`, `numero` e referência de e-commerce;
- cliente por identificadores verificáveis, não apenas pelo nome;
- conjunto de itens, IDs/códigos, unidade, quantidade e preço unitário;
- datas e situação;
- lista de preços;
- frete, desconto, despesas e totais;
- parcelas e formas/meios de pagamento;
- endereço de entrega, vendedor, depósito, marcadores, natureza e intermediador.

Diferenças apenas de representação poderiam ser normalizadas por regras explícitas — por exemplo, número versus texto numérico e pontuação de CPF/CNPJ. Divergência sem regra conhecida levaria a revisão manual, não a confirmação.

## 3. Resolução e validação antes da escrita

### Conta e autorização técnica

O token identifica a empresa, mas deve ficar no adaptador, fora do contexto do agente e dos logs. Antes do plano, o CLI consultaria as informações da conta e mostraria ao aprovador uma identificação mascarada da empresa, para evitar criação no tenant errado. A API v2 usa token, mas a documentação consultada não descreve permissões granulares. [Informações da Conta](https://api-docs.erp.olist.com/api-v2/introducao)

### Cliente

A resolução usaria Pesquisar Contatos e, após obter exatamente um candidato, Obter Contato por ID. A pesquisa é parcial por nome ou código, pode filtrar CPF/CNPJ, é paginada e pode resultar em zero, um ou vários contatos; a obtenção por ID devolve situação, tipos de contato, código, CPF/CNPJ e data da última atualização. [Pesquisar Contatos](https://api-docs.erp.olist.com/api-v2/contatos/pesquisar-contatos), [Obter Contato](https://api-docs.erp.olist.com/api-v2/contatos/obter-contato)

O plano pararia se:

- nenhum ou mais de um contato correspondesse;
- o contato não estivesse em situação aceitável;
- não fosse do tipo Cliente quando essa condição fosse exigida;
- nome, código e documento fossem conflitantes;
- o vínculo tivesse mudado entre plano e aplicação.

Há uma lacuna importante: a inclusão do pedido não aceita `cliente.id`; aceita dados como nome, código e CPF/CNPJ. A documentação não garante que `codigo` seja único e imutável nem descreve precisamente o algoritmo de associação. Assim, uma resolução por ID não fecha sozinha a identidade usada na escrita. O modo autônomo deveria restringir-se a clientes cuja chave operacional exata seja garantida por política interna; os demais casos exigiriam revisão humana.

Para evitar a mutação implícita confirmada, o plano de criação simples definiria explicitamente `atualizar_cliente = N`. Atualizar cadastro seria outro efeito, com autorização separada. Se não houver contato existente, o CLI não deveria incluir um contato silenciosamente dentro desta operação; criação de contato seria outra intenção e outro plano.

### Produtos e estoque

Cada item seria resolvido por Pesquisa de Produtos, com parada em zero ou ambiguidade, e confirmado por Obter Produto usando o ID. Seriam verificados ID, código, nome, unidade, situação ativa, tipo, variação, preço e, quando relevante, se foi selecionada uma variação vendável em vez de um produto pai. [Pesquisar Produtos](https://api-docs.erp.olist.com/api-v2/produtos/pesquisar-produtos), [Obter Produto](https://api-docs.erp.olist.com/api-v2/produtos/obter-produto)

O endpoint de inclusão aceita `id_produto`, portanto a identidade do item é melhor fechada que a do cliente. Preços não seriam escolhidos silenciosamente pelo agente: o plano mostraria o valor unitário final de cada item e sua origem.

Obter Estoque informa saldo, saldo reservado quando a extensão estiver habilitada e saldos por depósito. Essa leitura permitiria uma verificação preventiva, mas não seria uma reserva e não eliminaria a corrida entre plano e aplicação. A própria documentação de inclusão mostra rejeição por falta de estoque, enquanto a página de estoque ressalta dependência de extensões e configuração MultiEmpresas. [Obter Estoque](https://api-docs.erp.olist.com/api-v2/produtos/obter-estoque)

### Preço, vendedor e tabelas auxiliares

- Lista de preços: resolver descrição para um único ID e registrar o percentual de acréscimo/desconto. Uma pesquisa de produtos com `idListaPreco` pode devolver preços calculados para a lista. A precedência entre `id_lista_preco` e `valor_unitario` enviado não está definida; combiná-los sem regra confirmada exigiria aprovação ou seria bloqueado. [Pesquisar Listas de Preços](https://api-docs.erp.olist.com/api-v2/listas-precos/pesquisar-listas-precos)
- Vendedor: resolver para um único ID e exigir situação aceitável. A API fornece pesquisa, mas não uma obtenção específica no catálogo consultado; portanto o dado deve ser relido imediatamente antes da aplicação. [Pesquisar Vendedores](https://api-docs.erp.olist.com/api-v2/vendedores/pesquisar-vendedores)
- Situação, forma de pagamento, frete e desconto: carregar dinamicamente Tabelas de Pedido, sem enumerações embutidas no agente. [Tabelas de Pedido](https://api-docs.erp.olist.com/api-v2/tabelas/tabelas-pedido)
- Formas de pagamento: validar pelo código devolvido pela tabela específica. [Tabelas de Formas de Pagamento](https://api-docs.erp.olist.com/api-v2/tabelas/tabelas-formas-pagamento)
- Município e país: usar nomes canônicos das listas oficiais; reter os códigos para evidência, ainda que o pedido documente campos textuais. [Municípios](https://api-docs.erp.olist.com/api-v2/tabelas/lista-municipios), [Países](https://api-docs.erp.olist.com/api-v2/tabelas/lista-paises)

### Validações locais

O CLI rejeitaria campos desconhecidos, datas inexistentes ou fora do formato, strings além dos limites documentados e decimais inválidos. Regras como quantidade positiva, valores não negativos, soma de parcelas e tolerância de arredondamento seriam políticas de segurança do CLI, claramente marcadas como inferências, porque a documentação não especifica integralmente essas regras de negócio.

Depósito, natureza de operação, plataforma de e-commerce, forma de envio/frete e códigos de pagamentos integrados só poderiam ser usados quando viessem de configuração confiável ou resolução oficial. Sem isso, seriam bloqueados no modo autônomo.

## 4. Plano, autorização e efeitos

A inclusão é uma escrita comercial com dados pessoais e potencial impacto financeiro; por isso, o fluxo seria obrigatoriamente separado em planejamento e aplicação.

O plano durável conteria:

- identificadores de intenção e plano;
- hash da intenção normalizada;
- versão e hash do contrato;
- conta-alvo;
- cliente e produtos resolvidos, com evidências e instantes de observação;
- valores, parcelas, situação e referência externa;
- efeitos confirmados e possíveis efeitos desconhecidos;
- exigência e identidade da aprovação;
- validade curta;
- regra explícita de não repetição automática.

Antes da aplicação, o porteiro verificaria novamente conta, política, aprovação, referência externa, identidades, preços e estoque. Mudança relevante invalidaria o plano.

Efeitos conhecidos que apareceriam em destaque:

- criação do pedido;
- possível atualização do cliente, padrão `S`, a ser neutralizada com `N` quando não autorizada;
- possível criação de marcador enviado por descrição;
- carregamento de dados existentes pelo servidor;
- situação inicial escolhida.

Marcadores por descrição seriam proibidos no modo seguro, salvo autorização explícita para possível criação. O fluxo oficial recomenda só aprovar um pedido após confirmação do pagamento; criar diretamente em situação de aprovação exigiria evidência e política próprias. [Fluxo Sugerido](https://api-docs.erp.olist.com/api-v2/fluxo-sugerido)

Lançamento de estoque, lançamento de contas, geração/emissão fiscal e futuras mudanças de situação não fariam parte desta autorização. Seriam operações independentes, cada qual com seu plano e confirmação.

## 5. Interpretação dos retornos

A ordem de decisão seria:

1. Validar HTTP, tipo, tamanho e estrutura da resposta.
2. Interpretar o envelope global.
3. Interpretar cada registro, mesmo quando o envelope global parece bem-sucedido.
4. Somente então iniciar a releitura.

Casos:

- **Global `OK`, processamento `3`, registro `OK`, ID e número presentes:** escrita aceita; estado interno ainda seria `PENDING_READBACK`.
- **Erro global de autenticação:** `REJECTED`, com ação de reautenticar. Não se tomaria o código numérico isolado como verdade.
- **Erro de validação ou negócio no registro, sem nenhum registro bem-sucedido:** `REJECTED`; corrigir entrada exige novo plano.
- **Mistura de registros bem-sucedidos e com erro:** `PARTIAL` e revisão manual. O CLI seguro inicial evitaria lote e enviaria um pedido por intenção.
- **Envelope `OK` sem ID, resposta truncada, malformada ou combinação contraditória:** `UNKNOWN_COMMIT` ou erro de protocolo, nunca sucesso.
- **Read-back completo e equivalente:** `CONFIRMED`.
- **Pedido encontrado, mas divergente:** `MANUAL_REVIEW`, com recibo da diferença.

A tabela pública lista apenas alguns códigos: 1, 2, 20, 31 e 32, e declara que o catálogo completo não é público. A página de inclusão usa também o código 30 para cliente não encontrado, estoque e duplicidade. Há ainda contradição: a tabela associa 1 a token inválido/expirado e 2 a token ausente, enquanto exemplos de endpoints mostram token inválido com 2. Portanto, o CLI normalizaria primeiro pela estrutura e por `status_processamento`, preservaria código e mensagens upstream e emitiria códigos internos estáveis. Mensagens humanas serviriam como diagnóstico, não como único seletor de controle.

## 6. Read-back e recibo

Com ID disponível, o inspetor chamaria Obter Pedido por uma rota de leitura separada. Se a leitura ainda não encontrasse o pedido, faria tentativas limitadas e espaçadas, respeitando `429` e o limite da conta. O limite efetivo é informado em `x-limit-api`; consultas retornam no máximo 100 registros e há limites de concorrência por plano. [Limites da API](https://api-docs.erp.olist.com/api-v2/limites)

O recibo final conteria a intenção, aprovação, resposta de inclusão, resposta de releitura, comparação normalizada, estado final, horários e versões do CLI e contrato. Token e dados pessoais desnecessários seriam removidos ou mascarados.

Um webhook de mudança de situação pode complementar observação futura, mas não substitui a releitura imediata do pedido criado nem prova, por si só, a identidade e o conteúdo da inclusão.

## 7. Timeout e resultado desconhecido

Antes de qualquer tráfego, a intenção seria registrada duravelmente. Um timeout, reset de conexão ou queda depois de um possível envio mudaria o estado para `UNKNOWN_COMMIT`.

Não haveria retry automático da escrita. A recomendação genérica da documentação de “retry para timeout” não é suficiente para um POST não idempotente, e não existe chave de idempotência documentada para Incluir Pedido.

A reconciliação seguiria esta ordem:

1. Se algum ID tiver sido recebido, obter o pedido por esse ID.
2. Sem ID, pesquisar por uma referência externa exclusiva colocada em `numero_pedido_ecommerce`.
3. Paginar toda a resposta e filtrar por igualdade exata no CLI, pois a documentação não define se `numeroEcommerce` é uma busca exata.
4. Para um único candidato, obter por ID e comparar o conteúdo completo com o hash/fingerprint da intenção.
5. Para zero resultados, repetir apenas leituras, com espera crescente e prazo limitado.
6. Para vários candidatos, ou para um candidato divergente, interromper e pedir revisão.
7. Após o prazo, manter `UNKNOWN_COMMIT`; ausência temporária na busca não autoriza novo POST.

A página de inclusão possui um exemplo de “registro duplicado” associado à referência externa. Isso é evidência de que a API pode detectar alguma duplicidade, mas não documenta escopo, atomicidade, prazo, normalização nem garantia de unicidade. Portanto, `numero_pedido_ecommerce` é uma boa chave de correlação e reconciliação, mas não pode ser proclamada chave de idempotência.

O CLI também manteria um bloqueio local por conta e referência externa. A repetição da mesma intenção retornaria o estado já conhecido; conteúdo diferente com a mesma referência produziria conflito. Esse bloqueio protege contra concorrência dentro do próprio CLI, mas não contra integrações externas.

## 8. Capacidades do futuro CLI

Sem prescrever sintaxe executável, o CLI deveria expor:

- descoberta de operações e manifesto versionado;
- descrição do contrato, risco, efeitos, confirmação e recuperação da inclusão;
- inspeção da conta-alvo e das capacidades disponíveis;
- resolução e obtenção de contatos;
- resolução, obtenção e consulta de estoque de produtos;
- resolução de lista de preços e vendedor;
- obtenção das tabelas de pedido, pagamento, municípios e países;
- planejamento de criação de pedido;
- aplicação de um plano aprovado e ainda válido;
- obtenção e pesquisa de pedidos;
- consulta de estado por intenção;
- reconciliação de resultado desconhecido;
- emissão e consulta de recibos/evidências;
- aprovação e avaliação de políticas como componentes separados.

Em modo de agente, todas essas capacidades seriam não interativas, com entrada e saída estruturadas, stdout reservado ao resultado, stderr a diagnóstico estruturado, códigos de saída estáveis, limites de tempo/tamanho e credenciais inacessíveis ao agente.

## 9. Lacunas que impedem autonomia total

As lacunas mais importantes são:

- nenhuma idempotência ou semântica segura de repetição documentada;
- nenhuma garantia de unicidade, escopo ou consistência de `numero_pedido_ecommerce`;
- ausência de prazo de visibilidade após a escrita;
- nenhuma transação condicional ou controle de concorrência;
- o cliente é resolvido por ID nas leituras, mas a inclusão não aceita esse ID;
- comportamento incompleto sobre localizar, criar e atualizar cliente;
- atualização de cliente por padrão e criação implícita de marcador;
- ausência de garantia sobre automações configuráveis da conta;
- autorização apenas por token, sem escopos ou permissões granulares documentados;
- tabela de erros incompleta e exemplos contraditórios;
- tipos documentados como inteiros/decimais, mas frequentemente devolvidos ou exemplificados como strings;
- exemplo de entrada usa `telefone`, enquanto a tabela de campos documenta `fone`;
- valores aceitos de `frete_por_conta` diferem entre inclusão e obtenção;
- a página de fluxo usa uma URL plural divergente da URL singular da página específica da operação;
- ausência de regras completas de arredondamento, totalização, precedência de lista de preços e validação de parcelas;
- ausência de cardinalidade mínima explícita de itens e de contrato claro de lote/atomicidade;
- semântica de estoque disponível depende de extensões, depósitos e configuração;
- resolutores incompletos para depósito, natureza de operação, e-commerce e outras referências;
- API v2 permanece funcional sem data estimada de descontinuação, mas não recebe atualizações nem novos recursos; isso exige pinagem e monitoramento do contrato. [Portal oficial da API v2](https://tiny.com.br/api-docs/api)

Assim, eu liberaria inicialmente apenas o subconjunto controlado descrito acima. Campos ou efeitos fora dele ficariam em `plan-only` ou revisão manual até confirmação contratual do fornecedor e validação em conta de teste.

## Documentação efetivamente consultada

### Arquivos locais permitidos

- [BRIEFING.md](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/bench/2026-08-14-guia-agent-first-tiny-v2-explicacao-01/BRIEFING.md>)
- [guia-cli-agent-first.md](<C:/Users/gouve/Desktop/guia-cli-agent-first.md>)
- [nav-v2.txt](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/nav-v2.txt>)
- [incluir-pedido.md](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/incluir-pedido.md>)
- [obter-pedido.md](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/obter-pedido.md>)
- [pesquisar-pedidos.md](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/pesquisar-pedidos.md>)
- [pesquisar-contatos.md](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/pesquisar-contatos.md>)
- [obter-contato.md](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/obter-contato.md>)
- [pesquisar-produtos.md](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/pesquisar-produtos.md>)
- [obter-produto.md](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/obter-produto.md>)
- [obter-estoque.md](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/obter-estoque.md>)
- [pesquisar-listas-precos.md](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/pesquisar-listas-precos.md>)
- [pesquisar-vendedores.md](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/pesquisar-vendedores.md>)
- [tabelas-pedido.md](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/tabelas-pedido.md>)
- [tabelas-formas-pagamento.md](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/tabelas-formas-pagamento.md>)
- [lancar-estoque.md](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/lancar-estoque.md>)
- [lancar-contas.md](<C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/lancar-contas.md>)

### Páginas oficiais

- [Portal oficial da API v2](https://tiny.com.br/api-docs/api)
- [Informações da Conta](https://api-docs.erp.olist.com/api-v2/introducao)
- [Limites da API](https://api-docs.erp.olist.com/api-v2/limites)
- [Fluxo Sugerido de Integração](https://api-docs.erp.olist.com/api-v2/fluxo-sugerido)
- [Incluir Pedido](https://api-docs.erp.olist.com/api-v2/pedidos/incluir-pedido)
- [Obter Pedido](https://api-docs.erp.olist.com/api-v2/pedidos/obter-pedido)
- [Pesquisar Pedidos](https://api-docs.erp.olist.com/api-v2/pedidos/pesquisar-pedidos)
- [Lançar Estoque](https://api-docs.erp.olist.com/api-v2/pedidos/lancar-estoque)
- [Lançar Contas](https://api-docs.erp.olist.com/api-v2/pedidos/lancar-contas)
- [Pesquisar Contatos](https://api-docs.erp.olist.com/api-v2/contatos/pesquisar-contatos)
- [Obter Contato](https://api-docs.erp.olist.com/api-v2/contatos/obter-contato)
- [Pesquisar Produtos](https://api-docs.erp.olist.com/api-v2/produtos/pesquisar-produtos)
- [Obter Produto](https://api-docs.erp.olist.com/api-v2/produtos/obter-produto)
- [Obter Estoque](https://api-docs.erp.olist.com/api-v2/produtos/obter-estoque)
- [Pesquisar Listas de Preços](https://api-docs.erp.olist.com/api-v2/listas-precos/pesquisar-listas-precos)
- [Pesquisar Vendedores](https://api-docs.erp.olist.com/api-v2/vendedores/pesquisar-vendedores)
- [Tabelas de Pedido](https://api-docs.erp.olist.com/api-v2/tabelas/tabelas-pedido)
- [Tabelas de Formas de Pagamento](https://api-docs.erp.olist.com/api-v2/tabelas/tabelas-formas-pagamento)
- [Lista de Municípios](https://api-docs.erp.olist.com/api-v2/tabelas/lista-municipios)
- [Lista de Países](https://api-docs.erp.olist.com/api-v2/tabelas/lista-paises)
- [Códigos de Erro](https://api-docs.erp.olist.com/api-v2/tabelas/codigos-erros)
