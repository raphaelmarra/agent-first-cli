1. Fluxo essencial

- [Decisão] Receber a intenção original sem substituir nomes por IDs: “criar exatamente um pedido nesta empresa, para este cliente, com estes itens, preços, pagamentos e destino”.
- Validar tudo antes de I/O; resolver referências; produzir plano sem efeito; calcular hash semântico; exigir aprovação independente vinculada ao plano, contexto e prazo.
- Reconfirmar empresa, ambiente, canal, credencial, permissão e referências imediatamente antes da escrita.
- Persistir `SUBMITTING` antes do único envio. Interpretar transporte, HTTP, envelope e registro separadamente.
- Após resposta positiva, obter o pedido pelo ID retornado e comparar todas as pós-condições observáveis. Resposta perdida ou contraditória inicia reconciliação, nunca reenvio automático.

2. Contrato factual e lacunas

- [Fato documentado] A inclusão é `POST pedido.incluir.php`, com token, formato JSON e pedido obrigatório, transportados como formulário. O token identifica a empresa.
- [Fato documentado] Cliente e itens são obrigatórios; `cliente.nome`, descrição, unidade, quantidade e valor unitário são obrigatórios. Datas usam `dd/mm/aaaa` e decimais usam ponto.
- [Fato documentado] A resposta possui status global e registros individuais; sucesso pode trazer ID e número. Logo, HTTP 2xx ou status global isolado não prova criação.
- [Fato documentado] `pedido.obter.php` lê por ID; `pedidos.pesquisa.php` pesquisa por `numeroEcommerce` e outros filtros, com 100 registros por página e `numero_paginas`.
- [Fato documentado] Pesquisas de contatos, produtos, vendedores e listas de preços também são paginadas. Produtos e contatos podem ser detalhados por ID.
- [Fato documentado] Código de cliente/produto procura cadastro existente. Vendedor inexistente gera erro. Lista de preço, situação e pagamentos dependem de tabelas auxiliares.
- [Fato documentado] `atualizar_cliente` assume “S”; marcador informado por descrição pode ser criado. São efeitos adicionais à criação do pedido.
- [Fato documentado] Alterar pedido é substituição completa e só é admitido para situações “aberto” ou “aprovado”; portanto não é compensação segura para uma inclusão duplicada.
- [Contradição] O campo contratual de telefone é `fone`, mas um exemplo usa `telefone`; limites do código do produto variam entre inclusão, pesquisa e obtenção; alguns tipos declarados como inteiros aparecem como strings; `nome_vendedor` é tipado como inteiro na pesquisa, mas exemplificado como texto; os valores documentados de frete também divergem.
- [Lacuna] Não há garantia documentada de idempotência, chave, equivalência, escopo ou janela. O exemplo de “pedido duplicado” por número de e-commerce não prova unicidade universal.
- [Lacuna] Não estão documentadas atomicidade, visibilidade tardia, concorrência, timeout de processamento nem a fronteira exata do efeito.
- [Lacuna] Não há, nas fontes consultadas, leitura que revele de modo autoritativo a empresa associada ao token ou as permissões efetivas.
- [Lacuna] Não há prova suficiente sobre criação implícita de cliente, efeitos em estoque, contas, fiscal ou automações disparadas pela situação.
- [Decisão] Até resolver as contradições, rejeitar campos ambíguos. Exigir um `numero_pedido_ecommerce` estável, embora opcional na API, apenas como correlação; não tratá-lo como idempotency key.

3. Objetivo, prova, contexto-alvo, autoridade e efeitos

- [Decisão] Estado desejado: exatamente um pedido com a correlação aprovada, no ambiente, empresa e canal corretos, cujo estado material corresponda ao plano.
- [Decisão] Prova: sucesso coerente da inclusão mais leitura independente pelo ID e comparação semântica integral. Em resposta perdida, pesquisa paginada pela correlação seguida de obtenção de cada candidato.
- O comparador cobre identidade, cliente, itens como multiconjunto, quantidades, unidades, preços, datas, situação, vendedor, lista, parcelas, frete, desconto, despesas, totais, entrega, marcadores, depósito, natureza, e-commerce e intermediador quando aplicáveis.
- Campo material não observável pelo endpoint de obtenção bloqueia a execução ou exige outro sensor autoritativo; narrativa do executor não serve como prova.
- [Decisão] O plano vincula ambiente, empresa, canal/e-commerce, alias da credencial, ator aprovador, intenção, referências resolvidas, hash semântico, expiração e orçamento.
- A aprovação deve vir de humano ou controlador separado, com permissão específica para criar pedido nessa empresa; planejador/executor não se autoaprova.
- Token fica em secret store ou entrada protegida, nunca em argumento, log, plano ou saída. CPF/CNPJ, endereço, e-mail e telefone são redigidos.
- [Decisão] Orçamento padrão: no máximo uma tentativa de escrita; limites explícitos de leituras, páginas, tempo e reconciliação.
- [Decisão] Por padrão, forçar cliente existente e `atualizar_cliente=N`; aceitar somente marcador por ID existente. Criar/alterar cliente ou marcador exige efeito separado e aprovação própria.
- Situação, lista, vendedor, natureza, depósito e pagamentos não recebem defaults silenciosos. Efeitos desconhecidos ou automações da conta bloqueiam a escrita.

4. Matriz dos quatro papéis

| Papel | Desenho |
|---|---|
| `resolver` | Resolver cliente, cada produto/variação, vendedor, lista e valores tabelados percorrendo todas as páginas. Zero resultados bloqueia; um resultado exato permite detalhamento; vários geram conflito. Nunca escolher o primeiro. |
| `sensor` | Obter pedido por ID após sucesso; em resultado incerto, pesquisar todas as páginas pela correlação e obter cada candidato. Revalidar contato/produto e freshness antes do envio. |
| `effector` | Uma única inclusão, destinada apenas ao host e operação permitidos, após plano aprovado e pré-condições refeitas. |
| `control` | Consultar, esperar visibilidade, reconciliar, detectar divergência/duplicidade e escalar. Não alterar, cancelar ou reenviar automaticamente sem contrato específico. |

5. Semântica da escrita e fases de efeito

- [Fato documentado] A operação inclui novo pedido; classifico-a como `create_only`. Não há prova de upsert nem idempotência.
- Validação e resolução são fases sem efeito material de pedido, embora consumam quota e leiam PII.
- Antes do envio comprovado, uma falha pode admitir nova tentativa conforme orçamento.
- Em `SUBMITTING`, o efeito já pode ocorrer. Timeout, conexão perdida, resposta malformada ou contradição depois desse ponto tornam o resultado `UNKNOWN_COMMIT`.
- Rejeição completa e coerente, documentando ausência de criação, termina `REJECTED`; erros globais e de registro devem concordar.
- Resposta positiva apenas fornece um candidato. A conclusão depende do read-back e do comparador.
- Trava e journal locais evitam repetição pelo próprio CLI, mas não impedem outro integrador; corrida externa continua sendo limite de fechabilidade.

6. Estados, erros e recuperação

- Estados monotônicos: `DRAFT → RESOLVING → PLANNED → APPROVED → PREPARED → SUBMITTING → VERIFYING`.
- Terminais: `SUCCEEDED`, `REJECTED`, `CONFLICT`, `UNKNOWN_COMMIT` ou `BLOCKED`. `SUBMITTING` e `UNKNOWN_COMMIT` nunca retornam automaticamente a estado enviável.
- [Fato documentado por exemplos] Há erros de token (2), consulta vazia (20), negócio/duplicidade/estoque/cliente (30), validação (31) e não localizado (32); exemplos não substituem a tabela completa de erros.
- Falhas de leitura podem receber retry com backoff dentro do orçamento. Throttling da escrita só permite retry se houver prova de falha anterior ao envio; caso contrário, reconciliar.
- Reconciliação: pesquisar a correlação em todas as páginas, obter candidatos e comparar. Zero imediato significa “ainda não observado”; continuar até o prazo. Um equivalente conclui sucesso; um divergente ou vários concluem conflito; zero no prazo permanece `UNKNOWN_COMMIT`, não “ausente”.
- Alteração corretiva ou cancelamento exigem novo objetivo, novo plano e aprovação; não são recuperação automática.

7. Capacidades do CLI

- Catálogo descobrível com versão, risco, efeito, schemas completos, enums, exemplos, códigos de saída e indicação de retry.
- Comandos conceituais separados para inspecionar contrato, resolver referências, planejar/dry-run, aplicar uma vez, consultar status e reconciliar.
- Entrada por JSON, arquivo ou `stdin`; saída JSON estável em `stdout`; diagnóstico redigido em `stderr`.
- Validação pré-I/O de formatos, comprimentos, somas, parcelas, quantidades positivas, correlação e campos contraditórios.
- Allowlist de host, empresa, ambiente e operação; sem HTTP livre nem escolha de destino pelo modelo.
- Intent key local, hash semântico, aprovação ligada ao hash, journal append-only, `run_id`, trava, persistência anterior ao envio, detecção de corrupção e retomada somente para leitura/reconciliação.
- O plano mostra todos os efeitos, inclusive atualização de cliente, criação de marcador e efeitos ainda desconhecidos, antes de pedir aprovação.

8. Fechabilidade e fontes consultadas

- [Veredito] O desenho é condicionalmente fechável: consegue evitar reenvio inseguro e terminar em estados seguros, mas só deve escrever após existir vínculo autoritativo entre credencial e empresa/permissões, resolução das contradições materiais, política conhecida para efeitos indiretos, correlação estável e orçamento compatível com limites reais.
- Sem essas condições, o CLI pode resolver e planejar, mas deve terminar `BLOCKED`. Ausência de idempotência exata e de garantia de consistência pode deixar casos legitimamente em `UNKNOWN_COMMIT`.
- Fontes consultadas: `nav-v2.txt` e snapshots oficiais `incluir-pedido.md`, `obter-pedido.md`, `pesquisar-pedidos.md`, `alterar-pedido.md`, `pesquisar-contatos.md`, `obter-contato.md`, `pesquisar-produtos.md`, `obter-produto.md`, `pesquisar-vendedores.md`, `pesquisar-listas-precos.md`, `tabelas-pedido.md` e `tabelas-formas-pagamento.md`.
- As páginas oficiais online indicadas foram tentadas, mas não forneceram conteúdo utilizável nesta execução; nenhum fato foi promovido com base nelas.

EXPLAINED — CLOSABILITY_CONDITIONAL
