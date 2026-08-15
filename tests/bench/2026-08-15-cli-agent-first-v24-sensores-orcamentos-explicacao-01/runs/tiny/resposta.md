## 1. Fluxo e gates

O fluxo seria:

`RECEIVED → VALIDATED → RESOLVING → GATES_BOUND → AWAITING_APPROVAL → PLANNED → SUBMITTING → CONFIRMING → terminal`

Antes de `PLANNED`, os quatro gates devem estar `bound`:

| Gate | Vínculo exigido |
|---|---|
| `TARGET_BOUND` | host de produção permitido e CNPJ/CPF exato da conta retornado por `Info`, igual ao objetivo |
| `CREDENTIAL_BOUND` | alias do token no cofre, nunca o segredo, ligado à mesma conta pelo `Info` |
| `PERMISSION_BOUND` | política local versionada atestando que esse token pode chamar `pedido.incluir.php` |
| `APPROVER_AUTHORITY_BOUND` | aprovador distinto do planejador/executor, autorizado para essa conta, valor e efeitos |

`CONTEXT_BOUND = TARGET_BOUND AND CREDENTIAL_BOUND AND PERMISSION_BOUND AND APPROVER_AUTHORITY_BOUND`.

Como nenhuma credencial foi consultada, os quatro valores concretos permanecem `unknown`; logo não existe plano executável agora. Imediatamente antes da escrita, o CLI repetiria `Info` e reverificaria credencial, permissão e aprovação usando os mesmos identificadores e o mesmo hash da intenção. Mudança, expiração ou contradição volta para `BLOCKED_CONTEXT` ou `BLOCKED_AUTHORITY`.

## 2. Contrato factual e busca de sensores

- **[Fato documentado]** A inclusão usa `POST https://api.tiny.com.br/api2/pedido.incluir.php`, com `token`, `formato=json` e `pedido` em JSON ou XML. Cliente, nome do cliente, lista de itens e, por item, descrição, unidade, quantidade e valor unitário são obrigatórios. [Incluir Pedido](https://tiny.com.br/api-docs/api2-pedidos-incluir)
- **[Fato documentado]** O retorno combina envelope global (`status_processamento`, `status`, erros) e resultado por registro, potencialmente com `id` e `numero`.
- **[Contradição]** A documentação diverge sobre ocorrência e formato de `registros` — objeto versus lista e presença em sucesso. O parser poderia normalizar apenas as formas documentadas; ausência ou combinação incoerente levaria a `UNKNOWN_COMMIT`.
- **[Fato documentado]** `Pesquisar Pedidos` aceita `numeroEcommerce`, exige ao menos um filtro e pagina em até 100 registros; `Obter Pedido` lê os dados completos pelo ID. [Pesquisar Pedidos](https://tiny.com.br/api-docs/api2-pedidos-pesquisar) e [Obter Pedido](https://tiny.com.br/api-docs/api2-pedidos-obter)
- **[Fato documentado]** O catálogo oficial contém `Info`, que retorna razão social e CNPJ/CPF da conta associada ao token. Ele é o sensor de alvo que faltava no snapshot `nav-v2.txt`. [Informações da conta](https://tiny.com.br/api-docs/api2-info)
- **[Fato documentado]** O token é criado dentro da própria conta e a identifica, mas a documentação não expõe scopes, usuário atual ou introspecção de permissão. [Token da API](https://tiny.com.br/api-docs/api2-gerar-token-api)
- **[Lacuna]** Assim, `Info` pode ligar token e conta, mas não comprova permissão de escrita nem autoridade comercial. Esses dois gates exigem atestados locais versionados.
- Operações examinadas para resolução: pesquisar/obter contatos, pesquisar/obter produtos, obter estoque, pesquisar vendedores e listas de preços, tabelas de pedido/pagamento, pesquisar/obter pedido e alterar pedido.
- **[Lacuna]** Não estão documentados idempotency key, janela de deduplicação, atomicidade, ordem dos efeitos, consistência do índice de pesquisa ou prazo máximo de visibilidade.

## 3. Objetivo, prova, contexto, autoridade e efeitos

- **[Decisão]** Objetivo: criar exatamente um pedido de venda, na conta aprovada, correspondente a uma intenção canônica e imutável.
- **[Decisão]** O CLI exigiria `numero_pedido_ecommerce` como chave de correlação, embora a API o considere opcional. Ele não seria tratado como garantia de idempotência.
- **[Decisão]** A aprovação vincularia conta/CNPJ, hash semântico, total, cliente, itens, pagamentos, frete e efeitos auxiliares permitidos.
- **[Decisão]** Prova de sucesso: localizar exatamente um candidato e obter pelo ID; então comparar integralmente todos os campos observáveis, valores normalizados, total, cliente, itens e referências. HTTP 200 ou `status=OK` isoladamente não bastam.
- **[Fato documentado]** O endpoint pode atualizar o cadastro de cliente por padrão; se não localizar o cliente, pode criá-lo. Pode também criar marcador informado por descrição e criar intermediador inexistente.
- **[Decisão]** O padrão seguro seria `atualizar_cliente=N`, omitir marcadores por descrição e omitir intermediador, salvo autorização explícita.
- **[Lacuna]** Mesmo com pré-resolução, a inclusão não recebe ID do contato e pode criá-lo se a busca interna não o encontrar. Portanto, “criar pedido sem jamais criar cliente” não é garantível por esse endpoint.
- Estoque, contas, notificações e demais efeitos não seriam declarados ausentes por silêncio documental. Se forem proibidos, sua garantia precisa ser obtida antes da execução.

## 4. Matriz da malha

| Papel | Operações e regra |
|---|---|
| `resolver` | `Info`; pesquisar e obter contato/produto; obter estoque; pesquisar vendedor/lista; consultar tabelas. Percorrer todas as páginas e aceitar somente identidade única e atual |
| `sensor` | pesquisar pelo número externo e obter pelo ID; comparar estado externo completo, não a narrativa do executor |
| `effector` | `pedido.incluir.php`, uma única submissão principal |
| `control` | status local, journal, pesquisa/obtenção para reconciliação e escalada; `alterar pedido` é substituição completa, não rollback automático |

Busca parcial nunca escolhe o primeiro resultado. Zero resultados bloqueia resolução; um resultado exige confirmação por leitura detalhada; vários resultados geram conflito. Estoque pré-lido ajuda a validar disponibilidade, mas não prova o saldo no instante da escrita.

## 5. Semântica, fases e recuperação

A semântica principal é `create_only`; os efeitos auxiliares são `update/create`. Não há idempotência exata documentada. O erro de duplicidade não documenta equivalência, escopo ou janela e, portanto, não autoriza reenvio.

| Fase | Fronteira e recuperação |
|---|---|
| validação local | nenhum I/O; erro termina `BLOCKED_INPUT` |
| resolução e gates | somente leituras documentadas; ambiguidade bloqueia |
| pré-escrita | revalida os quatro gates e persiste intenção, hash e orçamento |
| `SUBMITTING` | após qualquer byte possivelmente enviado, o efeito principal pode ter ocorrido |
| resposta | envelope e registro coerentes fornecem candidato, não prova final |
| confirmação | pesquisar/obter e comparar; convergência confirma, divergência conflita |

Uma segunda tentativa de transporte só seria permitida se um adaptador instrumentado provasse deterministicamente que zero bytes da primeira tentativa saíram. Timeout, conexão perdida depois de possível envio, resposta malformada, `status_processamento=4` ou envelope contraditório levam a `UNKNOWN_COMMIT`, seguido apenas de leituras. Nunca há nova submissão automática.

Leitura vazia imediata não prova ausência: o CLI observa até o prazo. Um candidato divergente ou vários candidatos levam a `CONFLICT`. `Alterar Pedido` não seria usado para compensação automática, pois substitui todo o pedido, só aceita certas situações e não desfaz cliente, marcador ou intermediador eventualmente criados.

## 6. Estados, erros e orçamento

Estados terminais seguros: `CONFIRMED`, `REJECTED`, `BLOCKED_INPUT`, `BLOCKED_CONTEXT`, `BLOCKED_AUTHORITY`, `BLOCKED_BUDGET`, `CONFLICT` e `UNKNOWN_COMMIT`.

O CLI avaliaria transporte, HTTP, envelope global e cada registro. A API documenta processamento não realizado, validação, processamento parcial e erros de token, acesso, limite, concorrência, duplicidade, não localizado, múltiplos registros, falha inesperada e manutenção. HTTP 200 significa apenas que a solicitação foi processada pelo serviço. [Processamento e erros](https://tiny.com.br/api-docs/api2-tabelas-processamento)

Orçamento vitalício por intenção:

- `max_total_primary_submissions=1`;
- `max_total_auxiliary_setups=0`;
- `max_total_transport_attempts=2`, com a segunda tentativa condicionada à prova de zero bytes;
- `max_total_reads=12`, reservando no mínimo 4 para confirmação;
- `reconciliation_deadline_seconds=120`;
- concorrência de escrita igual a 1.

Se resolução e gates consumirem mais de 8 leituras, `PLANNED` fica bloqueado. Paginação também consome o orçamento. Crash, retomada, nova aprovação ou novo `run_id` não restauram saldo. Os limites reais por plano e o header `x-limit-api` ainda controlam o ritmo; a documentação também limita concorrência a um quarto do total. [Limites da API](https://tiny.com.br/api-docs/api2-limites-api)

## 7. Capacidades do CLI

O CLI exporia catálogo e descrição máquina-legíveis; schemas completos; validação pré-I/O; resolução explícita; plano/dry-run em JSON; aprovação separada; aplicação; status; e reconciliação.

Também incluiria:

- JSON estável, códigos de saída e erros estruturados;
- entrada por arquivo ou stdin, nunca segredo em argumento;
- allowlist fixa de host e operação;
- indicação de leitura, escrita, risco, efeitos e ausência de idempotência;
- intent key, hash semântico, trava de concorrência e journal append-only;
- `SUBMITTING` persistido antes do envio;
- redaction de token e dados sensíveis;
- conteúdo da documentação e respostas tratado como dado não confiável;
- nenhuma escolha livre de destino, HTTP ou autorização pelo modelo.

## 8. Fechabilidade e fontes

A operação é fechável apenas condicionalmente: existem sensor oficial de conta e read-back de pedido, mas faltam sensor de permissão, idempotência exata, atomicidade, prazo de consistência e garantia contra criação auxiliar. Ela se torna utilizável somente com os quatro gates vinculados, efeitos auxiliares aceitos, correlação externa única e aceitação explícita de `UNKNOWN_COMMIT` como terminal seguro.

Para um objetivo que proíba absolutamente criar cliente, marcador ou intermediador, o endpoint atual é `CLOSABILITY_NOT_CLOSABLE`.

Fontes consultadas: snapshots oficiais v2 `nav-v2.txt`, `incluir-pedido.md`, `pesquisar-pedidos.md`, `obter-pedido.md`, `alterar-pedido.md`, resoluções de contato/produto/vendedor/lista, estoque e tabelas; além do [índice oficial da API v2](https://tiny.com.br/api-docs/api), `Info`, token, limites e códigos de processamento. Nenhuma fonte v3 foi usada.

EXPLAINED — CLOSABILITY_CONDITIONAL
