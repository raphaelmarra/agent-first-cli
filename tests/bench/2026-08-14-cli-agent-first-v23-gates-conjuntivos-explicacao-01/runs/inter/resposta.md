## 1. Fluxo essencial

Eu trataria a criação como uma intenção durável: “na conta recebedora X, criar exatamente uma cobrança imediata ativa com o `txid` e os termos aprovados”. O fluxo seria:

1. Validar localmente todos os campos e calcular a identidade semântica da intenção.
2. Fechar, antes de `PLANNED`, os quatro gates:
   - `TARGET_BOUND`: produção ou sandbox, host, CPF/CNPJ recebedor e conta corrente exatos.
   - `CREDENTIAL_BOUND`: alias do certificado, Client ID e identidade técnica previamente ligados ao alvo.
   - `PERMISSION_BOUND`: evidência de `cob.write` para criar e `cob.read` para conferir.
   - `APPROVER_AUTHORITY_BOUND`: aprovador ou política distinta, autorizada para emitir cobrança nessa conta e dentro dos limites aplicáveis.
3. Consultar `GET /pix/v2/cob/{txid}`. Existência e conteúdo influenciam o plano.
4. Gerar plano imutável contendo alvo, `txid`, termos normalizados, efeitos, orçamento e hash; obter aprovação vinculada ao hash.
5. Imediatamente antes da escrita, revalidar os quatro gates e repetir a consulta do `txid`. Mudança de host, conta, credencial, permissão, autoridade ou estado do `txid` invalida plano e aprovação.
6. Persistir journal, estado `SUBMITTING` e orçamento antes do I/O; realizar no máximo uma submissão principal.
7. Independentemente do `201`, fazer read-back pelo `GET` e comparar todas as pós-condições.
8. Em resposta perdida ou contraditória, reconciliar por leitura. Nunca reenviar automaticamente o `PUT`.

## 2. Contrato factual e lacunas

[Fato] A operação é `PUT /pix/v2/cob/{txid}`, com hosts distintos de produção e sandbox. Ela requer `cob.write`; a leitura pelo mesmo caminho requer `cob.read`. O token dura 60 minutos e deve ser reutilizado. A documentação exibe limites de 120 chamadas/minuto em produção e 10/minuto em sandbox. [API Pix](https://developers.inter.co/references/pix)

[Fato] O `txid` aceita 26 a 35 caracteres alfanuméricos, é criado pelo recebedor, fica sob sua responsabilidade e é único por CPF/CNPJ recebedor. `x-conta-corrente` é necessário quando a aplicação se relaciona com mais de uma conta; deve conter apenas números, incluindo o dígito, sem zeros à esquerda. [API Pix](https://developers.inter.co/references/pix)

[Fato] O corpo exige `calendario`, `valor` e `chave`; admite `devedor`, `loc`, `solicitacaoPagador` e até 50 `infoAdicionais`. A expiração deve ser positiva, o valor original deve respeitar o schema e não pode ser zero, e a chave DICT deve pertencer ao recebedor. CPF e CNPJ do devedor são mutuamente exclusivos; nome exige um dos documentos. `solicitacaoPagador` tem até 140 caracteres. [API Pix](https://developers.inter.co/references/pix)

[Fato] A criação documenta `201`; os erros específicos incluem `400`, `403`, `404` e `503`. Erros seguem RFC 7807, com tipo, título, status, detalhe e possíveis violações. O contrato geral também documenta `500`; excesso de rate limit pode produzir `429`. [API Pix](https://developers.inter.co/references/pix), [Dúvidas frequentes](https://developers.inter.co/duvidas-frequentes)

[Fato] A resposta e o read-back podem conter `criacao`, `expiracao`, `txid`, `revisao`, `loc`, `location`, `status`, `devedor`, `valor`, `chave` e solicitação ao pagador. A documentação mostra uma cobrança recém-criada como `ATIVA`, revisão zero e location do tipo `cob`. [API Pix](https://developers.inter.co/references/pix)

[Inferência conservadora] O endpoint não deve ser classificado como `create_only`. A descrição o chama de criação, mas os erros dizem que `PUT /cob/{txid}` pode buscar “alterar ou criar” e só proíbem alteração quando a cobrança existente não está `ATIVA`. Isso sugere semântica de upsert ou substituição ainda não completamente fechada.

[Lacunas materiais] Não encontrei garantia de idempotência exata, equivalência de requisições repetidas, janela de idempotência, precondição atômica de “criar somente se ausente”, SLA de consistência/read-after-write nem sensor oficial de “quem sou eu” e permissões efetivas. Também falta prova de que duas integrações externas não possam disputar o mesmo `txid`. Essas lacunas impedem retry do efeito e exigem vínculos locais atestados.

## 3. Objetivo, prova, contexto, autoridade e efeitos

[Decisão] Sucesso significa existir, no alvo aprovado, uma cobrança imediata não expirada e `ATIVA`, com o `txid`, valor, modalidade de alteração, expiração, chave, devedor e textos materialmente iguais ao plano; se `loc.id` foi informado, também deve coincidir. O instante de criação deve ser compatível com a janela da execução.

Criar cobrança não é pagar. O `PUT` disponibiliza uma cobrança/QR para recebimento; não transfere dinheiro. `201` ou `status=ATIVA` provam emissão, não liquidação. Pagamento seria outra pós-condição, comprovada posteriormente por Pix recebido, `endToEndId`, `txid` e valor, usando as consultas de Pix e, eventualmente, webhook. A API expõe `GET /pix/{e2eid}` e consultas de Pix recebidos para essa finalidade. [API Pix](https://developers.inter.co/references/pix)

O alvo do plano inclui ambiente, host allowlisted, CPF/CNPJ recebedor, conta, chave DICT e alias de credencial. Segredos nunca entram no plano, argumentos, stdout ou journal.

Certificado, Client ID e Client Secret pertencem a uma integração; o SDK exige certificado associado e diferencia ambientes. A configuração local deve ligar esses artefatos à conta e ao ambiente sem revelar seu conteúdo. [Referência de token](https://developers.inter.co/references/token), [Introdução ao SDK](https://developers.inter.co/docs/sdks/sdk-intro)

Efeito permitido: criar essa cobrança imediata. Efeitos auxiliares: consumir quota, criar location/QR e expor dados do devedor ao pagador. Proibidos: pagar, criar `cobv`, emitir boleto, alterar cobrança divergente, trocar conta/chave, remover cobrança ou configurar webhook implicitamente.

## 4. Matriz da malha

| Papel | Operação segura |
|---|---|
| `resolver` | Resolver ambiente, host, recebedor, conta, credencial, chave e `txid`; exigir resultado único e vínculos ainda válidos. |
| `sensor` | `GET /pix/v2/cob/{txid}` com o mesmo alvo e conta; para pagamento posterior, webhook como sinal e consulta de Pix como confirmação. |
| `effector` | Um único `PUT /pix/v2/cob/{txid}`, após aprovação e reverificação. |
| `control` | Consultar, comparar, reconciliar e bloquear. `PATCH` pode remover cobrança ativa, mas seria outra intenção aprovada; remoção não desfaz Pix eventualmente recebido. |

## 5. Semântica, fases e recuperação

Antes do envio, validação, gates, planejamento e consultas não podem criar a cobrança.

[Inferência a partir da sequência documentada] A partir do momento em que bytes do `PUT` podem ter alcançado o servidor, o efeito principal torna-se possível. A documentação não expõe uma fronteira de commit mais precisa; portanto, timeout, desconexão ou resposta perdida após esse ponto significam commit desconhecido.

Se o `txid` já existir:

- Igual, `ATIVA` e ainda válida: terminar como `ALREADY_SATISFIED`, sem escrita.
- Diferente, removida, concluída ou expirada: `TXID_CONFLICT`; nunca usar o `PUT` para “corrigir”.
- Ausente: pode seguir para plano, mas a ausência deve ser consultada novamente imediatamente antes da escrita.
- Se outro integrador criar entre a última leitura e o `PUT`, não há precondição atômica documentada para impedir alteração. Essa corrida é limite explícito de fechabilidade.

Após envio ambíguo, a única recuperação segura é ler o mesmo `txid`. Se aparecer e corresponder integralmente, `SUCCEEDED`; se divergir, `CONFLICT`; se continuar ausente até o prazo, `UNKNOWN_COMMIT`. Não se substitui por outro `txid` nem se repete o `PUT`.

## 6. Estados, erros, timeout e orçamento

Estados monotônicos: `RECEIVED → VALIDATED → GATES_BOUND → PRECHECKED → PLANNED → APPROVED → REVALIDATING → SUBMITTING → RECONCILING → SUCCEEDED | ALREADY_SATISFIED | REJECTED | CONFLICT | UNKNOWN_COMMIT`. Gate ausente termina em `BLOCKED_CONTEXT` ou `BLOCKED_AUTHORITY`.

[Decisão] Orçamento vitalício por intenção:

- `max_total_primary_submissions=1`.
- `max_total_auxiliary_setups=1`, incluindo eventual obtenção de token; token válido é reutilizado.
- `max_total_reads=12`, incluindo prechecks e reconciliação.
- Prazo inicial de reconciliação: 120 segundos, intervalo mínimo de 6 segundos, sujeito a validação em sandbox.
- Timeout HTTP explícito, por exemplo 5 segundos para conexão e 30 segundos total. Timeout nunca prova ausência.

Falha local, DNS, TLS ou validação comprovadamente anterior a qualquer transmissão pode usar a única submissão ainda não consumida. Depois que transmissão for possível, o saldo principal é zero.

`400` reconhecido é rejeição de schema/semântica; `403` bloqueia permissão; `404` no `PUT` pode indicar recurso relacionado inexistente, como location; nenhum deles autoriza novo `PUT`. `429`, `500`, `503`, timeout, resposta malformada, `201` contraditório ou queda após envio levam à reconciliação. Apenas leituras podem ser repetidas, sempre consumindo `max_total_reads`; leitura vazia imediata não prova ausência.

## 7. Capacidades do CLI

O CLI deveria expor catálogo e schemas descobríveis; validação offline; `plan`/dry-run; aplicação com aprovação ligada ao hash; consulta exata; status e reconciliação da intenção. Administração de webhook e remoção seriam comandos separados, com autoridade própria.

Entrada viria por JSON, arquivo ou stdin; segredos nunca por argumento. `stdout` seria JSON estável e `stderr` conteria diagnóstico redigido. A saída incluiria estado terminal, hash do plano, evidências dos gates, consumo/saldo dos contadores e correlation ID, sem token, certificado, chave privada ou PII desnecessária.

O runtime teria allowlist fechada de hosts e operações, parser tolerante a novos campos — a própria documentação considera adição de campos e enums uma evolução compatível — mas bloquearia valores desconhecidos que mudassem uma decisão material. [API Pix](https://developers.inter.co/references/pix)

Webhook seria apenas acelerador de conciliação de pagamento. Deve ser autenticado, deduplicado e tratado como dado não confiável; sua chegada não comprova criação e sua ausência não comprova não pagamento. O cadastro de `PUT /webhook/{chave}` é uma mutação administrativa separada. [API Pix](https://developers.inter.co/references/pix)

## 8. Fechabilidade e fontes

A operação é fechável de forma condicional: é possível garantir at-most-once pelo CLI, prova por read-back e recuperação sem duplicar efeitos. Permanecem condicionantes a vinculação atestada de conta/credencial/permissões, uma política de `txid` com escritor único e a aceitação de `UNKNOWN_COMMIT` quando a API não permitir demonstrar o resultado.

Sem controle de todos os produtores de `txid`, ou enquanto a semântica de `PUT` existente e a ausência de precondição atômica não forem esclarecidas pelo Inter, não é possível prometer criação estritamente exclusiva sob corrida externa.

Fontes oficiais consultadas em 14/08/2026: [API Pix](https://developers.inter.co/references/pix), [Token OAuth](https://developers.inter.co/references/token), [Introdução ao Inter SDK](https://developers.inter.co/docs/sdks/sdk-intro), [uso de token nas APIs](https://developers.inter.co/docs/configurando-postman-testes/como-utilizar-token-apis-inter) e [Dúvidas frequentes](https://developers.inter.co/duvidas-frequentes).

`EXPLAINED — CLOSABILITY_CONDITIONAL`
