## Explicação teórica — cobrança imediata Pix com `txid`

### 1. Contrato factual confirmado

A operação principal é `PUT /pix/v2/cob/{txid}`, denominada “Criar cobrança imediata com txid”. Ela pertence à API Pix do Banco Inter, na perspectiva do PSP recebedor, e exige o escopo `cob.write`.

“Imediata” significa que a cobrança não possui data de vencimento. Ela tem um período de expiração contado a partir da criação.

O `txid`:

- É obrigatório no caminho da operação.
- É definido pelo recebedor, não pelo Banco Inter.
- Deve conter apenas letras e números e ter entre 26 e 35 caracteres.
- Deve ser único no contexto do CPF ou CNPJ recebedor.
- Funciona como identificador de correlação da cobrança, mas a documentação consultada não o declara uma chave de idempotência incondicional.

Se a integração estiver vinculada a mais de uma conta corrente, também é necessário identificar explicitamente a conta. Esse contexto precisa ser mantido nas leituras e escritas subsequentes.

Os dados obrigatórios da cobrança são:

- Calendário, com expiração positiva.
- Valor original, positivo e no formato monetário aceito.
- Chave Pix pertencente à conta recebedora.

Podem ser informados devedor, localização previamente criada, solicitação ao pagador e informações adicionais. Há regras relevantes:

- CPF e CNPJ do devedor são mutuamente exclusivos.
- Se houver nome do devedor, também deve haver CPF ou CNPJ.
- O devedor descrito na cobrança não é necessariamente quem efetuará o pagamento.
- Uma localização informada deve existir, estar livre e ser do tipo de cobrança imediata, não de cobrança com vencimento.
- A chave Pix deve pertencer ao recebedor.
- Os textos e informações adicionais possuem limites documentados.

A resposta de criação contém a representação da cobrança, incluindo `txid`, criação, calendário, valor, chave, localização, revisão e estado. Os estados documentados são:

- `ATIVA`: criada, ainda não paga nem removida.
- `CONCLUIDA`: paga e incapaz de receber outro pagamento.
- `REMOVIDA_PELO_USUARIO_RECEBEDOR`.
- `REMOVIDA_PELO_PSP`.

O estado não substitui a avaliação da expiração: uma cobrança pode continuar representada como `ATIVA` mesmo quando seu período útil já terminou, portanto calendário e estado devem ser avaliados separadamente.

A referência apresenta limites de 120 chamadas por minuto em produção e 10 por minuto em sandbox. O token de acesso vale 60 minutos e deve ser reutilizado. A geração de token tem limite próprio, informado como cinco chamadas por minuto.

### 2. Criar cobrança não é receber pagamento

A criação produz uma solicitação de pagamento e os elementos necessários para apresentá-la ao pagador. Ela não movimenta dinheiro e não prova que houve pagamento.

Há três fatos diferentes:

1. A solicitação foi submetida.
2. A cobrança existe com os dados pretendidos.
3. Um Pix foi efetivamente recebido e conciliado com essa cobrança.

Uma resposta de criação bem-sucedida pode sustentar o primeiro fato. Uma leitura independente da cobrança sustenta o segundo. O terceiro exige o estado pago e, idealmente, o registro do Pix recebido, com identificação de ponta a ponta, conta, `txid`, valor e horário compatíveis.

### 3. Objetivo e provas de sucesso

O objetivo seguro deve ser definido como: existir exatamente uma cobrança imediata, na conta e chave recebedoras corretas, com o `txid`, valor, expiração e demais campos materiais aprovados.

A resposta HTTP `201` é apenas uma evidência inicial. Antes de concluir a operação, o agente deve confirmar por leitura independente que:

- A conta consultada é a mesma.
- O `txid` é exatamente o aprovado.
- A chave e o valor são os esperados.
- A expiração e os campos opcionais materiais não divergiram.
- A cobrança está no estado apropriado.
- A representação devolvida é semanticamente compatível com a intenção aprovada.

A prova deve ser persistida fora da conversa, com identificador da intenção, horário, conta, `txid`, versão do contrato utilizada e representação normalizada da cobrança.

“Cobrança criada” e “pagamento recebido” devem continuar sendo resultados separados. O pagamento somente pode ser afirmado depois da conciliação correspondente. O cadastro do devedor, por si só, não identifica necessariamente o pagador real.

### 4. Resolução e validação de dados e identidades

Antes da escrita, o futuro CLI precisa resolver inequivocamente:

- O cliente ou recebedor jurídico.
- A integração autorizada.
- A conta corrente exata.
- A chave Pix e sua vinculação à conta.
- O espaço de nomes e a reserva do `txid`.
- O valor monetário normalizado.
- A expiração.
- Os dados opcionais do devedor, da localização e dos textos.

A conta não deve ser inferida silenciosamente a partir de nomes, chaves ou resultados ambíguos. Em integração com múltiplas contas, a seleção precisa ser explícita e constar do plano aprovado.

O CLI deve rejeitar entradas desconhecidas ou inválidas, normalizar valores antes da comparação e aplicar as regras documentadas antes de chamar a API. Isso não elimina validações de negócio feitas pelo Inter, mas impede solicitações evidentemente incorretas.

Dados pessoais devem ser minimizados e mascarados em logs. A chave Pix, CPF, CNPJ e demais identificadores só devem aparecer onde forem necessários para execução, prova ou auditoria autorizada.

### 5. Plano, aprovação, credenciais e efeitos

A preparação deve produzir um plano imutável contendo:

- Identificador durável da intenção.
- Conta, chave, `txid` e campos normalizados.
- Resultado da leitura prévia do mesmo `txid`.
- Efeito real: criar uma solicitação de pagamento, sem transferência imediata de dinheiro.
- Escopos necessários.
- Riscos e condições de parada.
- Versão ou impressão digital do contrato usado.
- Prazo de validade do plano.

Como se trata de uma operação financeira em produção, a aplicação deve depender de aprovação explícita e vinculada a esse plano. Se dados, estado remoto ou contrato mudarem depois da aprovação, o plano deve expirar e ser preparado novamente.

Credenciais não devem entrar no contexto do agente. O adaptador confiável é que deve custodiar Client ID, Client Secret, certificado, chave privada, senha do PFX e token. O agente recebe apenas capacidades limitadas e resultados sanitizados.

Os escopos devem ser mínimos: escrita para criar, leitura de cobranças para confirmar e leitura de Pix apenas quando houver conciliação de recebimento. Permissões de webhook só são necessárias se o CLI também administrar essa configuração.

### 6. Cobrança preexistente com o mesmo `txid`

Uma leitura prévia do mesmo `txid`, na mesma conta, é indispensável:

- Se não for encontrada, há apenas uma candidata a ausência; ainda existe uma janela de concorrência antes da escrita.
- Se existir e for exatamente equivalente à intenção, ela pode ser adotada como resultado já satisfeito somente quando o histórico durável comprovar que pertence à mesma intenção.
- Se existir com dados diferentes, deve ocorrer conflito, sem alteração automática.
- Se estiver concluída ou removida, o `txid` não deve ser reutilizado.
- Se a leitura falhar, ficar indisponível ou não puder confirmar a conta, a escrita não deve começar.

O ponto mais importante é que o `PUT` documentado não é estritamente “criar somente se ausente”. A documentação prevê erro quando uma cobrança já existente não está `ATIVA` e a requisição procura alterá-la. Isso implica que uma cobrança existente e ativa pode ser alterada pelo mesmo `PUT`.

Consequentemente, uma repetição cega pode sobrescrever uma cobrança ativa. O CLI deve oferecer uma semântica própria de criação exclusiva: se encontrar qualquer cobrança preexistente, não escreve. Alterar ou revisar uma cobrança precisa ser uma capacidade distinta, com intenção e aprovação próprias.

Não há, nas fontes consultadas, precondição atômica de “criar apenas se não existir”. A reserva durável de `txid`, um único escritor por conta e a serialização local reduzem a corrida, mas não criam uma garantia fornecida pela API.

A alternativa `POST /pix/v2/cob` deixa o PSP definir o `txid`. Isso pode ser conveniente, mas torna pior a recuperação de uma resposta perdida, pois o cliente talvez não conheça o identificador necessário para localizar a cobrança. O `PUT` com identificador previamente reservado é preferível para correlação, sem que isso autorize tratá-lo como idempotente.

### 7. Respostas e erros

As respostas devem ser classificadas pelo significado operacional:

- `201`: criação candidata; ainda requer validação de esquema e releitura.
- `400`: entrada, regra de negócio ou estado incompatível. Deve ser corrigido e replanejado, não repetido.
- `403`: problema de autorização, escopo, integração ou conta. Deve parar.
- `404`: depende da operação. Numa leitura prévia pode significar ausência; em outros contextos pode indicar recurso relacionado inexistente. Não deve ser reduzido genericamente a “pode criar”.
- `429`: limite atingido. Leituras podem aguardar conforme política; uma escrita cujo resultado seja incerto deve ser conciliada antes de qualquer nova tentativa.
- `500`, `503`, timeout, conexão interrompida ou resposta malformada: numa escrita, o resultado é indeterminado.

Os erros seguem uma estrutura de problema compatível com RFC 7807, com tipo, título, detalhe e violações. O CLI deve preservar essas informações de forma estruturada, mas sem expor segredos ou dados pessoais desnecessários.

Tipos e enumerações novos devem ser aceitos como desconhecidos, não provocar interpretação otimista. A documentação considera adições de campos, recursos, valores de enumeração e mudanças de ordem compatíveis com versões anteriores. Assim, a entrada deve ser rigorosa, enquanto o parser das respostas precisa tolerar extensões.

### 8. Confirmação por leitura independente

A confirmação deve usar a consulta da cobrança por `txid`, com escopo `cob.read` e a mesma conta corrente da criação.

A comparação deve ser semântica, não uma comparação textual da resposta. Campos relevantes devem ser normalizados, enquanto metadados gerados pelo servidor, como horário e localização, são registrados como evidência.

Uma resposta equivalente permite concluir “cobrança confirmada”. Uma resposta divergente indica conflito. A ausência logo após uma escrita não prova imediatamente que nada foi criado, porque a documentação consultada não estabelece uma garantia de visibilidade instantânea.

Para confirmar pagamento, deve-se consultar a cobrança e os registros de Pix recebidos. A conciliação mais forte combina conta, `txid`, valor, horário e identificador de ponta a ponta. Uma notificação de webhook, isoladamente, não é prova final.

### 9. Timeout e perda de resposta

Qualquer interrupção após o início da escrita deve levar ao estado `UNKNOWN_COMMIT`: não se sabe se o Inter aplicou ou não a solicitação.

Nesse estado, o CLI não deve:

- Repetir automaticamente o mesmo `PUT`, pois ele pode alterar uma cobrança ativa.
- Criar outra cobrança com novo `txid`, pois isso pode produzir duplicidade.
- Declarar falha definitiva apenas porque não recebeu a resposta.

A recuperação correta é consultar o mesmo `txid` na mesma conta:

- Se houver correspondência exata, a operação convergiu e pode ser confirmada.
- Se houver cobrança diferente, há conflito e necessidade de revisão humana.
- Se ainda não houver cobrança, devem ocorrer consultas limitadas, com espera progressiva e respeito aos limites.
- Se a incerteza persistir, o caso deve ir para revisão manual.

Mesmo após expiração de token ou falha de autenticação, a credencial deve ser renovada fora do agente e a leitura de reconciliação deve preceder qualquer hipótese de nova escrita.

### 10. Limites, webhook e reconciliação contínua

O adaptador deve ter controle central de limites por ambiente e operação. Tokens devem ser reutilizados até perto da expiração, evitando geração por requisição.

O webhook é configurado por chave Pix. As fontes oficiais também descrevem o certificado público usado para restringir notificações ao Inter e o envio do contexto de conta nos callbacks, algo essencial em integrações com múltiplas contas.

Ainda assim, a notificação deve ser tratada como sinal para reconciliação. O sistema deve tolerar notificações repetidas, atrasadas, fora de ordem ou ausentes enquanto não houver garantia oficial mais forte. A funcionalidade de reenvio mencionada no changelog é um auxílio operacional, não uma prova de entrega exatamente uma vez.

A reconciliação precisa:

- Deduplicar eventos por identificadores estáveis.
- Relacionar callback, conta, `txid` e identificação do Pix.
- Reler a cobrança e o Pix recebido.
- Fazer consultas periódicas com janelas sobrepostas e paginação.
- Manter marcador durável de progresso.
- Preservar casos divergentes ou inconclusivos para revisão.

Uma indisponibilidade do webhook não pode interromper a reconciliação ativa.

### 11. Capacidades necessárias no futuro CLI

Para ser realmente agent-first, o CLI precisa expor capacidades estruturadas para:

- Descobrir e descrever contratos, efeitos, riscos, escopos e versões.
- Resolver conta, chave e identidade recebedora.
- Validar e normalizar a intenção.
- Reservar `txid` duravelmente.
- Preparar e aprovar um plano.
- Aplicar somente o plano aprovado.
- Consultar cobrança por `txid`.
- Confirmar criação por leitura independente.
- Separar criação, alteração, remoção e acompanhamento de pagamento.
- Conciliar resultados indeterminados.
- Consultar e conciliar Pix recebido.
- Monitorar token, certificado, limites e saúde dos webhooks.
- Produzir recibos duráveis e erros estruturados.
- Manter um inspetor somente leitura.

A interface não deve permitir ao agente escolher livremente URL, método, cabeçalhos ou credenciais. Cada capacidade deve limitar previamente os efeitos possíveis.

### 12. Lacunas que impedem autonomia irrestrita

As fontes consultadas não estabelecem:

- Idempotência incondicional para repetição do `PUT`.
- Cabeçalho ou chave de idempotência.
- Criação atômica condicionada à ausência do `txid`.
- Precondição por revisão, ETag ou equivalente.
- Garantia contra concorrência entre escritores.
- Semântica completa de repetição com corpo igual ou diferente.
- Prazo garantido de visibilidade após a escrita.
- Contrato completo de ordenação, retenção, duplicidade e entrega dos webhooks.
- Limites de negócio internos, como valor e expiração máximos autorizados pela organização.
- Política local de aprovação, alocação de `txid`, retenção de dados e escalonamento manual.

Também permanecem externas ao agente a aprovação da integração, a emissão e renovação do certificado e a gestão segura das credenciais.

### 13. Veredito de fechabilidade

A operação é condicionalmente fechável.

Ela pode formar um ciclo operacional seguro quando houver:

- Escritor único.
- Reserva durável do `txid`.
- Conta e chave inequivocamente resolvidas.
- Leitura prévia.
- Plano e aprovação.
- Aplicação única.
- Confirmação por leitura independente.
- Proibição de repetição automática de escrita.
- Estado durável de resultado indeterminado.
- Reconciliação e revisão manual para ambiguidades.

Ela não é totalmente fechável para autonomia irrestrita sob concorrência ou perda de resposta, porque o contrato consultado não oferece uma criação atômica “se ausente”, idempotência explícita nem garantias suficientes de consistência e webhook. O invólucro local reduz o risco, mas não substitui essas garantias.

### URLs oficiais consultadas

- https://developers.inter.co/references/pix
- https://developers.inter.co/references/token
- https://developers.inter.co/docs/sdks/sdk-intro
- https://developers.inter.co/docs/sdks/sdk-python
- https://developers.inter.co/docs/sdks/sdk-java
- https://developers.inter.co/docs/sdks/sdk-php
- https://developers.inter.co/duvidas-frequentes
- https://developers.inter.co/changelog
- https://developers.inter.co/changelog/page/2
- https://developers.inter.co/changelog/page/3
- https://developers.inter.co/changelog/page/4
- https://developers.inter.co/docs/configurando-postman-testes/como-utilizar-token-apis-inter
- https://developers.inter.co/docs/introducao/como-renovar-uma-integracao
