## 1. Fluxo essencial

- **[Fato]** A operação é `PUT /pix/v2/cob/{txid}` e cria uma cobrança Pix imediata com `txid` definido pelo recebedor. Ela não executa pagamento nem movimenta dinheiro.
- **[Decisão]** O CLI receberia a intenção original completa: ambiente, conta, chave Pix, `txid`, expiração, valor, devedor e textos opcionais.
- **[Decisão]** `plan` validaria tudo antes de I/O, fixaria o contexto-alvo e produziria um resumo canônico, orçamento de chamadas, risco, efeitos e hash.
- **[Decisão]** Uma leitura prévia por `GET /pix/v2/cob/{txid}` trataria o `txid` existente:
  - inexistente: elegível à criação, ainda sujeito a corrida externa;
  - existente e semanticamente igual: `ALREADY_MATCHES`, sem escrita;
  - existente e diferente, removido ou concluído: `CONFLICT`, sem escrita.
- **[Decisão]** Em produção, a aprovação seria explícita e vinculada ao hash do plano. Imediatamente antes da escrita, ambiente, conta, identidade da integração, chave e permissões seriam reconfirmados.
- **[Decisão]** O journal persistiria `SUBMITTING` antes de um único envio. Depois, um sensor separado faria novo `GET` e compararia integralmente o estado externo.
- **[Decisão]** Resposta perdida após possível envio nunca provocaria reenvio automático: o CLI entraria em `UNKNOWN_COMMIT` e apenas reconciliaria.

## 2. Contrato factual e lacunas

- **[Fato]** Produção usa `https://cdpj.partners.bancointer.com.br/pix/v2/cob/{txid}`; sandbox usa o host oficial de sandbox. O escopo de criação é `cob.write`; a consulta por `txid` requer `cob.read`.
- **[Fato]** `txid` é alfanumérico, de 26 a 35 caracteres, criado pelo recebedor e único por CPF/CNPJ recebedor.
- **[Fato]** `x-conta-corrente` identifica a conta quando a integração possui mais de uma; aceita somente números, incluindo dígito, sem zero à esquerda.
- **[Fato]** São obrigatórios `calendario`, `valor` e `chave`. `devedor`, `loc`, `solicitacaoPagador` e até 50 `infoAdicionais` são opcionais. CPF e CNPJ do devedor são mutuamente exclusivos; nome exige um deles. O devedor indicado não é necessariamente quem pagará.
- **[Fato]** A chave deve ser uma chave DICT do recebedor. `solicitacaoPagador` admite de 1 a 140 caracteres.
- **[Fato]** A resposta `201` representa criação e inclui, entre outros, `txid`, `revisao`, `calendario`, `loc`, `location`, `status`, `valor` e `chave`.
- **[Fato]** A API documenta erros RFC 7807 e, para a operação, `400`, `403`, `404` e `503`; o portal também documenta `429` por rate limit. O cliente deve aceitar adição retrocompatível de campos e enums sem confundir valor desconhecido com sucesso.
- **[Fato]** O endpoint documenta 120 chamadas/minuto em produção e 10/minuto em sandbox. O token dura 60 minutos, deve ser reutilizado e sua geração tem limite de 5/minuto.
- **[Lacuna]** Não há garantia explícita consultada de idempotência exata do `PUT`: chave, equivalência semântica, escopo e janela não estão definidos.
- **[Lacuna]** Não foi documentado `ETag`, versão condicional ou primitiva atômica de “criar somente se ausente”; portanto existe corrida entre o `GET` prévio e o `PUT`.
- **[Lacuna]** Não há SLA documental de visibilidade do read-back, duração de eventual consistência nem prazo autoritativo de reconciliação.
- **[Lacuna]** Não foi identificado um endpoint de identidade que prove diretamente CPF/CNPJ e conta associados ao certificado/token. Esse vínculo precisa ser previamente atestado e fixado na configuração operacional.

## 3. Objetivo, prova, contexto-alvo, autoridade e efeitos

- **[Objetivo]** Existir exatamente uma cobrança imediata `cob`, no ambiente, conta e CPF/CNPJ recebedor pretendidos, com o `txid` e todos os campos materiais iguais ao plano.
- **[Fato]** Criar cobrança é diferente de pagar. O efeito permitido é disponibilizar uma cobrança/QR dinâmico; pagamento é ato posterior e separado. O endpoint de pagamento mostrado pelo portal é exclusivo de sandbox e não integra este workflow.
- **[Prova]** Um `GET /cob/{txid}` novo, com `cob.read`, deve retornar o mesmo `txid`, chave, valor, calendário, devedor, informações, tipo `cob` e contexto de conta. `201` sozinho não basta.
- **[Prova]** `ATIVA` significa gerada e ainda não paga; `CONCLUIDA` significa paga. Se um pagamento externo ocorrer antes da verificação, uma cobrança equivalente em `CONCLUIDA` comprova criação, mas pagamento só deve ser declarado mediante prova própria de Pix recebido.
- **[Prova]** Se o objetivo incluir “ainda utilizável”, o comparador também verifica, pela criação e expiração retornadas, que a cobrança não expirou.
- **[Autoridade]** A integração precisa de certificado válido, credenciais OAuth, `cob.write` para o efeito e `cob.read` para a prova. Produção exige aprovador autorizado diferente do executor automático.
- **[Decisão]** Certificado, chave privada, segredo e token ficam em secret store ou canal seguro, nunca em argumentos, JSON de saída ou logs.
- **[Efeitos proibidos]** Pagar, criar `cobv`, emitir Boleto com Pix, trocar conta/chave, revisar/remover cobrança existente ou configurar webhook implicitamente.
- **[Orçamento]** Uma escrita no máximo; leituras e reconciliações limitadas por quantidade e prazo; respeito aos limites por ambiente e reutilização do token.

## 4. Matriz dos quatro papéis

| Papel | Operação segura |
|---|---|
| `resolver` | Preserva `txid` e nomes originais; resolve ambiente, integração, CPF/CNPJ, conta e chave por configuração allowlisted. Zero ou vários vínculos bloqueiam; nunca escolhe o primeiro. |
| `sensor` | Faz `GET /cob/{txid}` com `cob.read`, contexto idêntico e leitura fresca; compara todas as pós-condições. Webhook é apenas sinal auxiliar de pagamento. |
| `effector` | Executa uma única vez o `PUT /cob/{txid}`, somente após plano aprovado, preflight ausente e reconfirmação do contexto. |
| `control` | Mantém journal, trava local, orçamento, retomada e reconciliação. Conflito ou commit desconhecido escalam; revisão/remoção são workflows separados. |

## 5. Semântica da escrita e fases de efeito

- **[Fato]** Embora intitulada criação, a documentação reconhece cobrança já existente e proíbe certas alterações quando ela não está `ATIVA`.
- **[Inferência]** A semântica efetiva não deve ser tratada como `create_only`; é conservador classificá-la como `upsert/unknown`.
- **[Decisão]** O comando de criação impõe `create_only` localmente: nunca usa o `PUT` para modificar cobrança encontrada. Alteração exige comando de revisão explícito, novo plano e aprovação.

| Fase | Efeito material possível | Política |
|---|---:|---|
| Validação, resolução, token e `GET` prévio | Não | Retry limitado para leituras; falha bloqueia o plano |
| Plano aprovado e journal antes do envio | Não | Pode retomar sem escrever |
| Envio iniciado/bytes possivelmente aceitos | Sim | Persistir `SUBMITTING`; resultado perdido vira `UNKNOWN_COMMIT` |
| Resposta recebida | Sim | Validar HTTP, RFC 7807 e corpo; não confiar apenas em `2xx` |
| Read-back e comparação | Já ocorreu ou não | Observar até terminal seguro; nunca reenviar por silêncio |

A trava local evita duplicidade no mesmo runtime, mas não impede outro integrador de criar ou alterar o mesmo `txid`.

## 6. Estados, erros e recuperação

- **[Decisão]** Estados monotônicos: `VALIDATED → PLANNED → APPROVED → SUBMITTING → SUBMITTED_UNVERIFIED → VERIFIED`; terminais laterais `ALREADY_MATCHES`, `REJECTED`, `CONFLICT`, `UNKNOWN_COMMIT` e `BLOCKED`.
- Falha comprovadamente antes do envio permite retry dentro do orçamento.
- `400` bem formado é rejeição de schema/semântica; inclui expiração ou valor inválido, devedor/chave incorretos, chave alheia, location inválida e cobrança existente incompatível. Corrigir exige novo plano.
- `403` bloqueia por autoridade/contexto. `404` prévio significa apenas “não observado”; no `PUT`, pode indicar recurso relacionado inexistente. Nenhum deles autoriza troca automática de destino.
- `401` por token expirado permitiria renovar token, mas a escrita só seria repetida se estivesse provado que não foi enviada.
- `429` exige espera conforme orçamento e token reutilizado; antes de qualquer nova tentativa de escrita, novo read-back deve provar ausência.
- `503`, `504`, timeout, conexão encerrada após possível envio, corpo malformado ou contradição entre HTTP e envelope viram `UNKNOWN_COMMIT`.
- `201` com `txid`, conta, chave ou campos divergentes vira conflito, não sucesso.
- Um `404` imediato após possível envio não prova ausência: o CLI observa com backoff limitado até obter cobrança equivalente, conflito ou esgotar o prazo em `UNKNOWN_COMMIT`.
- Recuperação automática nunca altera `SUBMITTING` ou `UNKNOWN_COMMIT` para estado novamente enviável. Uma nova criação exigiria prova autoritativa de ausência, novo `txid` quando aplicável e nova aprovação.
- Remoção por `PATCH` não é compensação completa: não desfaz QR já distribuído nem eventual pagamento e, portanto, não seria automática.

## 7. Capacidades do CLI

- Catálogo legível por máquina com versão, risco, leitura/escrita, efeitos, scopes, schemas, exemplos, erros, exit codes e política de retry.
- Comandos conceituais separados para `plan`, `create`, `get`, `verify/reconcile`, `resume` e `status`; revisão, remoção e webhook ficam fora da criação.
- Entrada por JSON, arquivo ou `stdin`; saída JSON estável em `stdout`; diagnóstico redigido em `stderr`.
- `plan`/dry-run exibe conta, ambiente, CPF/CNPJ, chave mascarada, `txid`, valor, expiração, campos materiais, orçamento e hash, sem produzir efeito.
- Allowlist fixa hosts oficiais, ambiente, operação, conta e chave. HTTP livre e seleção de destino ficam fora do modelo.
- Intent key, hash semântico, `run_id`, journal append-only, trava e detecção de corrupção impedem replays locais divergentes.
- O webhook Pix por chave pode sinalizar recebimento, mas callbacks são dados não confiáveis: devem ser autenticados, deduplicados e provocar consulta autoritativa. Não substituem o read-back da criação.

## 8. Fechabilidade e fontes consultadas

O desenho é fechável com condições porque há identidade de negócio forte (`txid`) e sensor direto (`GET /cob/{txid}`). Ainda não é fechável de forma irrestrita: faltam garantia exata de idempotência, criação condicional contra corrida externa, prova direta da identidade conta/CPF/CNPJ e SLA de visibilidade. Até essas lacunas serem resolvidas, a segurança depende de preflight, plano aprovado, envio único, journal durável, read-back integral e escalonamento de todo commit desconhecido.

Fontes oficiais consultadas: [API Pix](https://developers.inter.co/references/pix), [Token OAuth](https://developers.inter.co/references/token), [introdução ao Inter SDK](https://developers.inter.co/docs/sdks/sdk-intro) e [Dúvidas Frequentes](https://developers.inter.co/duvidas-frequentes). Nenhuma fonte de terceiros foi usada.

`EXPLAINED — CLOSABILITY_CONDITIONAL`
