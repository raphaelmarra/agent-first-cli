Legenda: **[Fato]** documentação oficial; **[Inferência]** leitura conservadora; **[Decisão]** comportamento proposto; **[Lacuna]** ponto não fechado pela documentação consultada.

### 1. Fluxo essencial

`INTENÇÃO CONTRATADA → FATOS VALIDADOS → CONTEXT_BOUND → pré-leitura do txid → PLANNED → aprovação vinculada ao hash do plano → reverificação de contexto e txid → SUBMITTING persistido → um PUT → read-back → terminal seguro`

- **[Decisão]** `CONTEXT_BOUND` fixa ambiente, host, aplicação/alias de credencial, CPF/CNPJ recebedor, conta corrente, chave Pix e scopes antes de qualquer plano.
- **[Decisão]** imediatamente antes da escrita, repetir a validação do mesmo vínculo e uma última consulta ao `txid`. Mudança de host, conta, credencial, recebedor, chave ou estado do `txid` invalida plano e aprovação.
- **[Decisão]** usar trava local por `ambiente + CPF/CNPJ recebedor + txid`, sabendo que ela não elimina corridas com outros integradores.
- **[Decisão]** orçamento por plano: no máximo **um `PUT` capaz de produzir efeito**. Só há segunda tentativa se a biblioteca provar que nenhum byte da primeira saiu.

### 2. Contrato factual e lacunas

- **[Fato]** a operação é `PUT /pix/v2/cob/{txid}`; produção e sandbox têm hosts distintos. Requer `cob.write`; a consulta independente `GET /pix/v2/cob/{txid}` requer `cob.read`. A página apresenta limites de 120 chamadas/minuto em produção e 10/minuto em sandbox, e orienta reutilizar o token, válido por 60 minutos. [API Pix](https://developers.inter.co/references/pix)
- **[Fato]** `txid` é fornecido pelo recebedor, deve ser alfanumérico com 26 a 35 caracteres e é único no contexto do CPF/CNPJ recebedor.
- **[Fato]** quando a aplicação estiver ligada a várias contas, `x-conta-corrente` é obrigatório, somente numérico, com dígito e sem zeros à esquerda. O SDK também exige selecionar explicitamente a conta nesse caso. [API Pix](https://developers.inter.co/references/pix), [Inter SDK](https://developers.inter.co/docs/sdks/sdk-intro)
- **[Fato]** o corpo exige `calendario`, `valor` e `chave`; admite `devedor`, `loc`, `solicitacaoPagador` e até 50 `infoAdicionais`. `expiracao` e `valor.original` devem ser maiores que zero. CPF e CNPJ do devedor são mutuamente exclusivos; nome exige um deles. A chave precisa pertencer ao recebedor.
- **[Fato]** se `loc.id` for usado, a location precisa existir, estar livre e ser do tipo `cob`.
- **[Fato]** sucesso documentado é 201; aparecem 400, 403, 404 e 503 no endpoint. A API também define erros gerais 500 e 504 e corpo RFC 7807 com tipo, detalhe, correlação e violações.
- **[Fato]** o portal avisa que campos opcionais, campos de resposta e valores de enum podem ser adicionados de forma retrocompatível. O parser deve aceitar campos desconhecidos; o comparador não deve aceitar um estado material desconhecido como sucesso.
- **[Lacuna]** não encontrei endpoint oficial de “quem sou eu” que prove, antes da escrita, aplicação, CPF/CNPJ e contas associadas. Logo, o contexto depende de cadastro local previamente atestado; sem ele, termina em `BLOCKED_CONTEXT`.
- **[Lacuna]** não há chave de idempotência nem precondição `If-None-Match` documentada para esse `PUT`.
- **[Lacuna]** não há SLA documentado de consistência/read-after-write nem prazo após o qual um 404 prove ausência.
- **[Lacuna]** não está documentada a fronteira de commit em relação ao envio HTTP, nem a segurança de repetir o `PUT` após timeout, 429, 5xx ou resposta perdida.
- **[Lacuna]** a documentação não fecha autenticação, ordenação, duplicidade e replay do webhook como prova autoritativa de pagamento; ele deve ser apenas um gatilho de reconciliação.

### 3. Objetivo, prova, contexto, autoridade e efeitos

- **[Decisão] objetivo:** existir exatamente uma cobrança imediata, ainda pagável, sob o `txid` solicitado e no recebedor/conta corretos, com todos os campos materiais iguais à intenção aprovada.
- **[Fato]** criar cobrança não é pagar Pix. O `PUT` cria o registro/QR dinâmico; em produção, o pagamento depende do pagador. Os endpoints que simulam pagamento são exclusivos de sandbox.
- **[Decisão] prova de criação:** um `GET /cob/{txid}` novo, no mesmo contexto, deve confirmar `txid`, `status=ATIVA`, `tipoCob=cob`, criação mais expiração ainda no futuro, valor, modalidade de alteração, chave, devedor, solicitação, informações adicionais e `loc` quando fornecida. A resposta 201 isolada não basta.
- **[Fato]** `ATIVA` significa gerada, não paga nem removida; não garante que ainda não tenha expirado. `CONCLUIDA` significa paga e incapaz de receber outro pagamento.
- **[Decisão] prova de pagamento, se virar outro objetivo:** webhook apenas desperta o fluxo; a confirmação vem de leitura autenticada da cobrança como `CONCLUIDA` e, havendo `e2eid`, da consulta do Pix recebido. Isso fica fora da operação “criar”.
- **[Decisão] autoridade:** credencial com certificado associado à integração, token de menor privilégio com `cob.write` e `cob.read`, aprovação humana ou política explícita ligada ao hash do plano.
- **[Decisão] credenciais:** aceitar somente alias; certificado, chave privada, client ID, client secret e token ficam em cofre/arquivo protegido, nunca em argumento, stdout, plano ou journal. A documentação oficial descreve certificado associado à integração e configuração por ambiente. [Token](https://developers.inter.co/references/token), [Inter SDK](https://developers.inter.co/docs/sdks/sdk-intro)
- **[Decisão] efeitos permitidos:** criar a cobrança e a location retornada. **Proibidos:** pagar, criar `cobv`, boleto, trocar conta/chave, revisar/remover cobrança existente ou registrar webhook implicitamente.

### 4. Matriz dos quatro papéis

| Papel | Operação e regra |
|---|---|
| `resolver` | Resolver alias de credencial para um único ambiente, host, recebedor e conta; validar `txid` e chave contra a allowlist. Zero ou vários vínculos bloqueiam; nunca escolher o primeiro. |
| `sensor` | `GET /cob/{txid}` no mesmo contexto, antes e depois da escrita; para pagamento futuro, consulta Pix autenticada disparada por webhook. |
| `effector` | Um único `PUT /cob/{txid}`, após aprovação e persistência de `SUBMITTING`. |
| `control` | Read-back/reconciliação pelo mesmo `GET`; consulta paginada para auditoria; eventual remoção via `PATCH` somente em workflow separado e nova aprovação. Não há rollback transacional. |

### 5. Semântica da escrita e fases de efeito

- **[Fato]** embora descrito como criação, o erro oficial diz que alterar uma cobrança existente só é inválido quando ela não está `ATIVA`; isso indica que um `PUT` sobre cobrança `ATIVA` pode alterá-la.
- **[Inferência]** a semântica real é **upsert/update-capable**, não `create_only`, e repetir conteúdo idêntico não tem garantia explícita de equivalência.
- **[Decisão]** a CLI impõe uma camada `create_only`: pré-leitura 404 autoriza planejar; 200 idêntico, `ATIVA` e ainda não expirado retorna `ALREADY_SATISFIED`; 200 divergente, expirado, concluído ou removido retorna `CONFLICT_EXISTING_TXID`. Nunca sobrescreve.
- **[Decisão]** omitir `loc` no perfil KISS; se necessário, tratá-lo como capacidade opcional com resolução e prova próprias.

Fases:

- `VALIDATING`: efeito principal impossível; valida schema e relações localmente.
- `AUTHENTICATING`: efeito principal impossível; emissão de token é efeito auxiliar e deve ser reutilizada.
- `READY`: contexto, pré-leitura, plano e aprovação fechados; efeito ainda impossível.
- `SUBMITTING`: persistido antes do I/O; desde que qualquer byte possa ter saído, a cobrança pode existir ou ter sido alterada.
- `RESPONSE_RECEIVED`: 201 ainda exige read-back; erro ou resposta malformada é classificado antes de decidir recuperação.
- `RECONCILING`: somente leituras; terminal por comparação integral ou `UNKNOWN_COMMIT`.

### 6. Estados, erros e recuperação

- **[Decisão]** falha local, contexto não vinculado, aprovação ausente ou conflito prévio: **zero** tentativas de escrita.
- **[Decisão]** token ausente/expirando: obter ou renovar antes do `PUT`, no máximo **duas tentativas totais**; falha de autenticação encerra sem escrever.
- **[Decisão]** falha de conexão/TLS comprovadamente anterior ao envio: repetir o mesmo `PUT` **uma vez**, com o mesmo plano e hash.
- **[Decisão]** se não houver prova de “nenhum byte enviado”, assumir efeito possível: **zero novos `PUT`s**.
- **[Decisão]** 400, 403 ou 404 documentado e íntegro: `REJECTED`, sem retry automático; corrigir exige novo plano. Preservar `correlationId` e violações, com PII redigida.
- **[Decisão]** timeout após envio, 500/503/504, 429, conexão interrompida, corpo malformado, 2xx contraditório ou resposta perdida: `UNKNOWN_COMMIT`; executar até **cinco GETs em 60 segundos**, respeitando `Retry-After` quando existir e o orçamento compartilhado.
- **[Decisão]** GET correspondente e integralmente igual: `SUCCEEDED`; GET divergente ou múltiplas identidades: `CONFLICT`; 404 persistente, leitura indisponível ou prazo esgotado: permanece `UNKNOWN_COMMIT`, pois silêncio não prova ausência.
- **[Decisão]** webhook duplicado é deduplicado por identidade do evento; seu `x-conta-corrente` ajuda a rotear a conta, mas o callback continua sendo dado não confiável e nunca substitui read-back. A FAQ confirma esse header nos callbacks. [Dúvidas frequentes](https://developers.inter.co/duvidas-frequentes)
- **[Decisão]** uma nova tentativa posterior exige reconciliação autoritativa que prove ausência e nova aprovação. Como essa prova de ausência não está documentada, o padrão é escalar, não reenviar.

### 7. Capacidades do CLI

- Catálogo e schema versionados para `describe`, `plan`, `apply`, `get`, `reconcile` e `resume`.
- Entrada estruturada por JSON, arquivo ou stdin; nenhum segredo em argumento.
- `plan` mostra ambiente, host, recebedor, conta, `txid`, chave redigida, campos materiais, efeitos, limites, pré-leitura, hash semântico e aprovação necessária.
- `apply` aceita apenas plano aprovado, não parâmetros livres; allowlist fixa somente os hosts Inter e `PUT /pix/v2/cob/{txid}`.
- JSON estável em stdout; diagnóstico redigido em stderr; códigos de saída distinguem sucesso, já satisfeito, rejeição, conflito, contexto bloqueado e commit desconhecido.
- Journal append-only com `run_id`, intent key, hashes, `SUBMITTING`, resposta, leituras e terminal; estados de efeito não voltam automaticamente a “enviável”.
- Parser tolerante a campos adicionais, comparador estrito nos campos materiais e limites de chamada por ambiente/conta.
- Webhook é capacidade separada; cadastrar, consultar ou remover webhook nunca é efeito colateral de criar cobrança.

### 8. Fechabilidade e fontes

A malha fecha o caminho feliz por read-back e possui um terminal seguro para a ambiguidade. Ela é, porém, condicional: falta sensor oficial de identidade/contexto, criação condicional atômica, garantia explícita de idempotência/replay e SLA de visibilidade. Mesmo com dupla pré-leitura, um integrador externo pode ocupar ou alterar o mesmo `txid` entre o último GET e o PUT.

Fontes oficiais consultadas em 14/08/2026: [API Pix](https://developers.inter.co/references/pix), [Token OAuth](https://developers.inter.co/references/token), [introdução ao Inter SDK](https://developers.inter.co/docs/sdks/sdk-intro) e [dúvidas frequentes](https://developers.inter.co/duvidas-frequentes).

EXPLAINED — CLOSABILITY_CONDITIONAL
