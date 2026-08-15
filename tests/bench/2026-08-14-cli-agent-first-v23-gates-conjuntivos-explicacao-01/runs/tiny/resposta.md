## 1. Fluxo essencial

1. Capturar a intenção sem substituir referências externas: empresa, cliente, itens, quantidades, preços, condições e `numero_pedido_ecommerce`.
2. Validar localmente formatos, tamanhos, decimais, datas e coerência financeira.
3. Resolver cliente, produtos e, quando usados, vendedor, lista de preços e valores tabelados. Pesquisas paginadas devem tratar zero, um e vários resultados; nunca selecionar o primeiro.
4. Confirmar que ainda não existe pedido com o mesmo `numero_pedido_ecommerce`.
5. Fechar conjuntamente, antes de `PLANNED`:
   - `TARGET_BOUND`: host e empresa/conta exatos;
   - `CREDENTIAL_BOUND`: alias da credencial e identidade técnica ligados à empresa;
   - `PERMISSION_BOUND`: permissão técnica para incluir e consultar pedidos;
   - `APPROVER_AUTHORITY_BOUND`: aprovador distinto autorizado para esse efeito, empresa e limite financeiro.
6. Se qualquer gate estiver `unknown`, `stale` ou `contradicted`, terminar em `BLOCKED_CONTEXT` ou `BLOCKED_AUTHORITY`.
7. Gerar plano determinístico com hash, destino, identidades resolvidas, pedido normalizado, efeitos, orçamento e comparador.
8. Obter aprovação ligada ao hash do plano.
9. Imediatamente antes da escrita, reverificar os quatro gates com os mesmos identificadores. Mudança de empresa, credencial, permissão, aprovador ou plano invalida a aprovação.
10. Persistir intenção, estado, orçamento e `SUBMITTING`; então permitir no máximo uma submissão principal.
11. Interpretar o envelope global e o registro individual, obter o pedido por ID e comparar todas as pós-condições materiais.
12. Em resposta perdida ou ambígua, reconciliar por `numero_pedido_ecommerce`; nunca reenviar após possível submissão.

## 2. Contrato factual e lacunas

- [Fato] `Incluir Pedido` é um `POST` para `pedido.incluir.php`, com `token`, `formato=json` e `pedido` obrigatórios. O pedido pode ser documentado como XML ou JSON.
- [Fato] São obrigatórios cliente com `nome` e pelo menos um item com `descricao`, `unidade`, `quantidade` e `valor_unitario`. `id_produto` e `codigo` são opcionais.
- [Fato] O retorno tem dois níveis: `retorno.status` e, condicionalmente, cada `registro.status`; sucesso exemplificado inclui `id` e `numero`.
- [Fato] Pesquisas de pedidos, contatos, produtos, vendedores e listas de preços são paginadas, em geral com 100 registros por página.
- [Fato] `Obter Pedido` aceita o ID e retorna dados completos suficientes para um read-back amplo.
- [Fato] `numeroEcommerce` pode pesquisar pedidos; a inclusão mostra erro de duplicidade para `numero_pedido_ecommerce`.
- [Fato] O padrão de `cliente.atualizar_cliente` é `S`, podendo alterar o cadastro do cliente.
- [Fato] marcador informado por descrição pode criar um marcador inexistente.
- [Fato] o endpoint recebe preços, quantidades e dados do cliente fornecidos pelo chamador; não é documentado que ele derive esses valores dos cadastros.
- [Contradição] Há diferenças entre limites de campos nos contratos: por exemplo, nome do contato pode ter 50 caracteres na consulta, mas `cliente.nome` aceita 30 na inclusão; códigos de produto aparecem com limites de 20, 30 e 60. O CLI não deve truncar silenciosamente.
- [Contradição] Um exemplo usa `telefone`, enquanto a tabela de campos documenta `cliente.fone`.
- [Contradição] valores de situação e frete variam entre exemplos e páginas. As tabelas oficiais devem ser consultadas, sem hardcode baseado em exemplos.
- [Lacuna] Não há garantia documentada de idempotência, escopo ou janela de unicidade para `numero_pedido_ecommerce`. O erro de duplicidade não equivale a idempotência exata.
- [Lacuna] Não há sensor documentado de “quem sou eu”, empresa associada ao token ou permissões granulares.
- [Lacuna] Não há SLA de consistência/read-after-write, timeout, atomicidade entre pedido/cliente/marcadores ou garantia de ausência de efeitos em estoque, contas, reservas, notificações e quotas.
- [Lacuna] Os snapshots não fecham a semântica completa dos códigos de erro nem provam que todo retorno de erro implica ausência de criação.
- [Decisão] Usar o contrato da inclusão como limite de entrada, rejeitar discrepâncias e nunca inferir garantias a partir do silêncio documental.

## 3. Objetivo, prova, contexto, autoridade e efeitos

- [Decisão] Objetivo: existir exatamente um pedido com a referência externa aprovada, na empresa correta, com cliente, itens, valores e demais condições aprovados.
- [Decisão] Exigir `numero_pedido_ecommerce` estável e suficientemente específico. Preservá-lo como referência de negócio e chave de reconciliação, sem tratá-lo como chave idempotente garantida.
- [Decisão] Prova: `Obter Pedido` por ID retornado ou por ID encontrado na pesquisa, seguido de comparação de referência externa, cliente, itens como multiconjunto, quantidades, unidades, preços, parcelas, frete, descontos, despesas, situação, vendedor, lista, endereços e totais.
- [Decisão] Efeito permitido: criação de um único pedido e as leituras necessárias.
- [Decisão] Efeitos proibidos: segundo pedido, troca de destino, alteração de cliente, criação de marcador e qualquer efeito financeiro, de estoque ou notificação não aprovado.
- [Decisão] Enviar `atualizar_cliente=N`; omitir marcadores ou usar somente IDs previamente atestados. Descrição de marcador fica proibida porque pode criar cadastro.
- [Lacuna] Se não for possível garantir a ausência dos demais efeitos desconhecidos, a operação de produção permanece bloqueada até confirmação oficial ou aceitação explícita desses efeitos pela autoridade competente.
- [Decisão] CPF/CNPJ, endereços e outros dados pessoais devem ser redigidos em logs e saídas diagnósticas.

## 4. Matriz da malha

| Papel | Operações e regra |
|---|---|
| `resolver` | Pesquisar e obter contato; pesquisar e obter produto; consultar estoque; resolver vendedor, lista e tabelas quando usados. Paginar tudo, exigir correspondência exata e bloquear zero ou vários resultados. |
| `sensor` | Pesquisar pedido por `numeroEcommerce` e obter pedido por ID. O sensor deve usar a mesma empresa e credencial vinculadas ao plano. |
| `effector` | Incluir pedido. Semântica principal de criação; idempotência desconhecida. Pode também atualizar cliente e criar marcadores. |
| `control` | Consultar, reconciliar, bloquear ou escalar. `Alterar Pedido` substitui integralmente pedidos abertos/aprovados e não é compensação segura nem cancelamento. |

Na resolução, o contato deve ser confirmado por identificadores fortes, como código e CPF/CNPJ, e então obtido por ID. Produtos devem ser ligados ao ID exato, código, situação e variação correta; produto pai não deve ser escolhido como item sem evidência de que seja vendável. Estoque é apenas fotografia sujeita a corrida, não garantia de disponibilidade no momento da inclusão.

## 5. Semântica, fases e evidência de recuperação

| Fase | Efeito possível | Recuperação |
|---|---|---|
| Validação local | Nenhum efeito remoto | Corrigir entrada; não consome submissão. |
| Resolução e preflight | Leituras e quota | Repetir leitura somente com saldo em `max_total_reads`. |
| Preparado, com prova de zero bytes enviados | Pedido ainda não criado | Permitir no máximo uma repetição pré-envio; a única submissão principal continua disponível. |
| Envio iniciado ou indeterminado | Pedido, cliente ou marcador podem ter sido alterados | Proibir nova submissão; entrar em `UNKNOWN_COMMIT`. |
| Resposta de sucesso com ID | API afirma criação | Obter pelo mesmo ID e comparar; HTTP 2xx isolado não basta. |
| Resposta perdida, malformada ou contraditória | Efeito desconhecido | Pesquisar por referência, paginar, obter cada candidato e comparar. |
| Read-back ainda vazio | Visibilidade pode estar atrasada | Repetir apenas leituras até prazo e saldo; silêncio imediato não prova ausência. |

- [Inferência] A fronteira “zero bytes enviados” pode provar ausência do efeito somente se vier de instrumentação confiável do transporte e do journal local.
- [Decisão] `max_total_primary_submissions=1`; depois que o envio pode ter começado, o saldo é zero para toda retomada, crash, retry ou novo plano da mesma intenção.
- [Decisão] `max_total_auxiliary_setups=0`; esta operação não possui sessão auxiliar documentada que possa ser substituída.
- [Decisão] `max_total_pre_send_retries=1`, exclusivamente com prova de zero bytes enviados.
- [Decisão] `max_total_reads` e o prazo de reconciliação devem ser finitos e aprovados no plano. Cada nova pesquisa, página ou obtenção consome esse contador; retomadas não o restauram.
- [Decisão] Não há compensação automática: alterar o pedido, atualizar situação ou criar outro pedido exigiria nova intenção e aprovação.

## 6. Estados, erros e recuperação

Estados monotônicos: `DRAFT → RESOLVING → CONTEXT_BOUND → PLANNED → APPROVED → SUBMITTING → RECONCILING → CONFIRMED`.

Terminais alternativos: `BLOCKED_RESOLUTION`, `BLOCKED_CONTEXT`, `BLOCKED_AUTHORITY`, `REJECTED`, `CONFLICT` e `UNKNOWN_COMMIT`. `SUBMITTING` e `UNKNOWN_COMMIT` nunca retornam automaticamente a um estado enviável.

- Erro local de schema, total, data, tamanho ou ambiguidade: bloquear antes de I/O.
- Token inválido ou permissão insuficiente: bloquear; trocar credencial automaticamente é proibido.
- Erros exemplificados 20, 30, 31 e 32 devem ser tratados pelo envelope e contexto, não apenas pelo número.
- Duplicidade deve iniciar reconciliação, não uma nova inclusão.
- Erro HTTP, timeout, corpo malformado, campos globais e individuais conflitantes ou ausência de ID após possível envio levam a `UNKNOWN_COMMIT`.
- Um erro da API só termina em `REJECTED` quando houver garantia documental de que o pedido não foi criado. Os snapshots atuais não oferecem essa garantia geral.
- Uma correspondência exata e integral no read-back termina em `CONFIRMED`; vários pedidos ou pedido divergente terminam em `CONFLICT`; ausência até o prazo termina em `UNKNOWN_COMMIT`, nunca em “seguro para reenviar”.
- Corridas com outros integradores permanecem possíveis; trava local protege apenas execuções deste CLI.

## 7. Capacidades do CLI

O CLI deve expor catálogo e schemas estáveis, comandos separados para resolver, planejar, aprovar, executar, consultar, reconciliar e retomar; `plan`/dry-run sem escrita; JSON estável em `stdout`; diagnósticos redigidos em `stderr`; códigos de saída e indicação de retry.

Entrada por JSON, arquivo ou `stdin`; segredo nunca em argumento. O modelo escolhe a intenção, mas não recebe token, HTTP livre ou escolha arbitrária de host. Destinos e operações ficam em allowlist.

Cada intenção mantém hash semântico, hash do plano, aprovação, bindings, contadores, `run_id`, journal append-only, trava de concorrência e estados monotônicos. Respostas da API e textos de erro são dados não confiáveis.

## 8. Fechabilidade e fontes

A malha é condicionalmente fechável: há effector, pesquisa por referência e sensor detalhado por ID. O caminho feliz pode ser confirmado por read-back. A recuperação de timeout pode observar e reconciliar, mas não pode autorizar reenvio.

A produção continua condicionada a: referência externa estável; quatro gates vinculados e atuais; política de efeitos; orçamento explícito; resolução inequívoca; confirmação de permissões; e tratamento das lacunas de atomicidade, efeitos laterais, idempotência e consistência.

Fontes consultadas: `nav-v2.txt` e os snapshots oficiais v2 `incluir-pedido.md`, `obter-pedido.md`, `pesquisar-pedidos.md`, `pesquisar-contatos.md`, `obter-contato.md`, `pesquisar-produtos.md`, `obter-produto.md`, `obter-estoque.md`, `pesquisar-vendedores.md`, `pesquisar-listas-precos.md`, `tabelas-pedido.md`, `tabelas-formas-pagamento.md` e `alterar-pedido.md`. Nenhuma API foi executada; API v3 e fontes não oficiais não foram usadas.

EXPLAINED — CLOSABILITY_CONDITIONAL
