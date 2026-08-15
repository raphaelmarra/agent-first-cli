## 1. Fluxo e gates antes de `PLANNED`

A intenção seria vinculada a ambiente, conta recebedora, CPF/CNPJ recebedor, chave Pix, `txid` e hash semântico dos dados da cobrança. O fluxo seria:

`DRAFT → BIND_CONTEXT → PREFLIGHT_READ → PLANNED → APPROVED → REVALIDATING → SUBMITTING → RECONCILING → terminal seguro`

`PLANNED` somente existiria quando os quatro gates estivessem simultaneamente `bound`:

| Gate | Evidência exigida |
|---|---|
| `TARGET_BOUND` | Produção ou sandbox, host exato, conta corrente, CPF/CNPJ recebedor, chave Pix e `txid` |
| `CREDENTIAL_BOUND` | Alias da credencial, Client ID e impressão digital do certificado vinculados àquela conta e ambiente, sem registrar os segredos |
| `PERMISSION_BOUND` | Evidência de `cob.write` para criar e `cob.read` para confirmar; `pix.read` apenas se a intenção também abranger conciliação do recebimento |
| `APPROVER_AUTHORITY_BOUND` | Pessoa ou política distinta do planejador/executor autorizando aquele recebedor, valor, chave, `txid` e risco |

A documentação pública examinada não expõe um `whoami`, introspecção da conta ou sensor completo de permissões. Portanto, os três primeiros vínculos dependeriam de registro local previamente atestado, salvo se o contrato de token vigente expuser os escopos efetivamente concedidos. A autoridade do aprovador é necessariamente uma política local versionada.

Imediatamente antes do `PUT`, os quatro gates seriam relidos com os mesmos identificadores. Credencial renovada, conta alterada, aprovação expirada ou diferença no hash invalidariam o plano. Qualquer gate `unknown`, `stale` ou `contradicted` produziria `BLOCKED_CONTEXT` ou `BLOCKED_AUTHORITY`, sem escrita.

## 2. Contrato factual, sensores examinados e lacunas

- **[FATO]** A operação é `PUT /pix/v2/cob/{txid}`, nos hosts documentados de produção e sandbox, e exige `cob.write`.
- **[FATO]** O `txid` é escolhido pelo recebedor, aceita 26 a 35 caracteres alfanuméricos e é único no contexto do CPF/CNPJ recebedor.
- **[FATO]** Se a integração abranger várias contas, `x-conta-corrente` seleciona a conta e deve conter somente números, sem zeros à esquerda.
- **[FATO]** São obrigatórios `calendario`, `valor` e `chave`; existem ainda `devedor`, `loc`, `solicitacaoPagador` e até 50 informações adicionais. Expiração e valor original devem ser maiores que zero; CPF e CNPJ do devedor são mutuamente exclusivos; a chave deve pertencer ao recebedor; uma `loc` fornecida deve existir, estar livre e ser do tipo `cob`.
- **[FATO]** A criação retorna `201`; estão documentados `400`, `403`, `404` e `503`. Os erros seguem o modelo problem-details, incluindo tipo, título, status, detalhe e possíveis violações.
- **[FATO]** O sensor direto é `GET /pix/v2/cob/{txid}`, com `cob.read`; retorna `200`, `403`, `404` ou `503` e apresenta `txid`, revisão, status, calendário, valor, chave e location.
- **[FATO]** `ATIVA` significa cobrança gerada, ainda não paga nem removida; `CONCLUIDA` significa paga. Logo, criar uma cobrança não é realizar um pagamento.
- **[FATO]** O token dura 60 minutos, deve ser reutilizado, e sua geração possui limite próprio de cinco chamadas por minuto. A página Pix publica limites de 120 e 10 chamadas por minuto para os ambientes; a associação exata indicada pelos ícones deve ser fixada a partir do contrato vigente antes do build. [API Pix](https://developers.inter.co/references/pix), [FAQ oficial](https://developers.inter.co/duvidas-frequentes)
- **[FATO]** O SDK usa certificado associado à integração, permite selecionar a conta e, por padrão, espera um minuto e tenta novamente após `429`. [Inter SDK](https://developers.inter.co/docs/sdks/sdk-intro)
- **[DECISÃO]** O retry automático do SDK seria desativado ou interceptado para este `PUT`, pois repetir uma escrita material sem reconciliar é inseguro.

Foram examinados o endpoint de token, a introdução/autenticação do SDK, criação e consulta de cobrança, listagem de cobranças, Pix recebidos e webhooks por chave. Não foi encontrado sensor oficial que, antes da escrita, devolva conjuntamente identidade técnica, CPF/CNPJ, contas ligadas à integração e permissões concedidas. A ausência desse sensor exige atestação local; não autoriza inferir o alvo a partir da posse do certificado ou de um token.

## 3. Objetivo, prova, contexto, autoridade e efeitos

- **[DECISÃO] Objetivo:** fazer existir, no recebedor e conta exatos, uma cobrança imediata `cob` com o `txid` e os campos semanticamente equivalentes aos aprovados.
- **[DECISÃO] Prova independente:** leitura nova por `GET /cob/{txid}`, usando `cob.read`, seguida de comparação campo a campo. `201` sozinho não encerra a operação.
- **[DECISÃO] Comparador:** normaliza representação monetária, ordem de campos e informações adicionais, mas não ignora valor, expiração, modalidade de alteração, chave, devedor, `loc` ou textos aprovados. Campos adicionais de resposta são preservados, pois a documentação permite extensões retrocompatíveis.
- **[DECISÃO] Resultado:** igualdade com status `ATIVA` confirma a cobrança disponível; igualdade com `CONCLUIDA` confirma que a cobrança existiu e já foi paga, reportando o pagamento separadamente; status removido ou conteúdo divergente é conflito.
- **Efeito principal:** criar a cobrança ou, devido à semântica do `PUT`, alterar inadvertidamente uma cobrança ativa já existente.
- **Efeitos auxiliares:** consumo de quota, aquisição de token e possível criação/associação de location. Configurar webhook ou pagar em sandbox não pertence a esta intenção.
- **Proibidos:** pagar, criar `cobv`, emitir Boleto com Pix, alterar uma cobrança existente, escolher outra conta/chave, configurar webhook ou reenviar o `PUT` após commit possível.

A aprovação deve ser específica ao hash semântico, valor, recebedor, chave, conta, ambiente e `txid`. Aprovação genérica para “emitir Pix” não basta.

## 4. Matriz da malha

| Papel | Operação |
|---|---|
| `resolver` | Validar o `txid`, resolver ambiente/conta/recebedor/chave e consultar exatamente `GET /cob/{txid}`; nunca escolher o primeiro item de uma lista |
| `sensor` | `GET /cob/{txid}` para existência e conteúdo; posteriormente, webhook Pix e consultas de Pix recebidos podem auxiliar a conciliação de pagamento |
| `effector` | Um único `PUT /cob/{txid}` com `cob.write` |
| `control` | Reserva local do `txid`, trava por intenção, journal, read-back, comparador, orçamento vitalício, bloqueio de reenvio e escalonamento manual |

Zero resultados no preflight permite seguir; um resultado equivalente vira `NOOP_ALREADY_EXISTS`; um resultado diferente, concluído ou removido vira conflito. Mais de uma identidade para o mesmo `txid` e recebedor contradiz a unicidade documentada e bloqueia.

## 5. Semântica, fases e recuperação

- **[FATO]** O `PUT` cria, mas a documentação também descreve tentativa de alterar cobrança existente e rejeita especificamente alteração quando ela não está `ATIVA`.
- **[INFERÊNCIA]** A operação é semelhante a `upsert`, não a `create_only` puro; o contrato público não esclarece se a alteração é substituição integral.
- **[DECISÃO]** O comando de CLI chamado “criar” imporia semântica local `create_only`: cobrança existente nunca seria alterada automaticamente. Revisão por `PATCH` seria outro comando, outra intenção e outra aprovação.

Fases:

1. Validação, bindings, aprovação, trava e `GET` preflight: nenhum efeito principal.
2. Aquisição/reuso do token: somente efeito auxiliar.
3. Antes do envio, uma guarda instrumentada pode comprovar zero bytes transmitidos (`validated_runtime_guard`).
4. Depois que qualquer byte do `PUT` possa ter saído, o efeito principal passa a ser possível. A documentação não fornece um marco de commit nem idempotência exata.
5. `201` leva ao read-back; timeout, `503`, resposta malformada ou combinação contraditória levam a `UNKNOWN_COMMIT` e somente leituras.
6. Um `404` imediatamente após envio possível não prova ausência: a CLI observa até o prazo.
7. Ao encontrar conteúdo equivalente, encerra com estado confirmado. Conteúdo divergente encerra em conflito. Silêncio até o prazo encerra em `UNKNOWN_COMMIT`, sem novo `PUT`.

Somente uma falha de transporte acompanhada de prova determinística de zero bytes permite repetir o transporte. Um simples timeout “parece ter ocorrido antes” não serve como prova.

## 6. Estados, erros e orçamento

Estados terminais: `CONFIRMED_STATE`, `NOOP_ALREADY_EXISTS`, `CONFLICT_EXISTING`, `REJECTED`, `BLOCKED_CONTEXT`, `BLOCKED_AUTHORITY`, `UNKNOWN_COMMIT` e `BUDGET_EXHAUSTED`.

Tratamento:

- `400`: rejeição de schema/semântica; registrar violações e não corrigir nem reenviar automaticamente.
- `403`: permissão, chave ou contexto incompatível; bloquear e reatestar.
- `404` no preflight: ausência observada naquele instante; não protege contra corrida concorrente.
- `404` após envio possível: continuar reconciliação até o prazo.
- `429`: throttling; não deixar o SDK repetir a escrita automaticamente.
- `503`, timeout ou desconexão após envio possível: `UNKNOWN_COMMIT`, seguido apenas de `GET`.
- Corpo inesperado, `2xx` contraditório ou identidade divergente: conflito/commit desconhecido, nunca sucesso presumido.

Orçamento vitalício por `(ambiente, recebedor, conta, txid, hash semântico)`:

- `max_total_primary_submissions = 1`
- `max_total_auxiliary_setups = 1`
- `max_total_transport_attempts = 2`, sendo a segunda permitida apenas com prova de zero bytes
- `max_total_reads = 9`
- `reconciliation_deadline_seconds = 60`
- Leituras: uma preflight e até oito read-backs em 0, 1, 2, 4, 8, 15, 30 e 60 segundos

Crash, retomada, novo `run_id`, nova aprovação ou novo plano não restauram os contadores. Recomeçar exige nova intenção de negócio, não apenas outra execução.

## 7. Capacidades do CLI

A interface exporia catálogo e descrição em JSON estável, versão do contrato, risco, efeitos, scopes, hosts, schemas, erros, limites e códigos de saída. Aceitaria dados estruturados por JSON, arquivo ou stdin e teria `plan`/dry-run sem I/O material.

Credenciais seriam apenas aliases para armazenamento seguro; certificado, Client Secret e token jamais apareceriam em argumentos, plano ou logs. O journal seria append-only, com `intent_key`, hash semântico, `run_id`, contadores, gates, aprovação e estado `SUBMITTING` persistido antes do envio. Logs de debug do SDK permaneceriam desabilitados ou rigorosamente redigidos.

Webhook seria capacidade separada. Ele pode avisar sobre Pix recebidos, mas mensagens e callbacks são dados não confiáveis: acionam reconciliação, não aprovam sucesso. Para pagamento, a confirmação contábil usaria leitura autenticada dos Pix recebidos e identificador end-to-end; isso não interfere no terminal da criação.

## 8. Fechabilidade e fontes

A malha é fechável para o estado “cobrança existente com conteúdo aprovado” porque há identidade exata por `txid` e leitura independente. Ela não está pronta para execução enquanto faltarem os quatro bindings, especialmente o vínculo atestado entre credencial, conta, recebedor, chave e scopes.

Continuam lacunas documentais: introspecção de identidade/contas/permissões, garantia formal de idempotência e equivalência do `PUT`, fronteira de commit, consistência read-after-write e mapeamento máquina-legível dos limites por ambiente. O desenho permanece seguro diante delas ao bloquear contexto desconhecido, tratar o comando como `create_only`, limitar a uma submissão e terminar em `UNKNOWN_COMMIT` em vez de reenviar.

Fontes oficiais consultadas: [API Pix](https://developers.inter.co/references/pix), [Token OAuth](https://developers.inter.co/references/token), [introdução do Inter SDK](https://developers.inter.co/docs/sdks/sdk-intro) e [FAQ do Portal Inter](https://developers.inter.co/duvidas-frequentes). Nenhuma fonte de terceiros foi usada.

EXPLAINED — CLOSABILITY_CONDITIONAL
