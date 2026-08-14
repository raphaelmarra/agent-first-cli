# Contrato de runtime do CLI gerado

## Índice

1. Superfície agent-first
2. Outcomes e canais
3. Transação e journal
4. Transporte e erros
5. Resolução e HITL
6. Pós-condições

## Superfície agent-first

Expor um comando por tarefa. Aceitar input estruturado por arquivo ou stdin. Reservar
stdout para um documento JSON e stderr para diagnóstico. Oferecer:

- `--json`, `--input`, `--dry-run`, `--yes` e base URL configurável;
- `--state-dir` e `--resume` para perfis de escrita;
- `schema --json`, limitado à superfície pública;
- `doctor --json`, sem valores de segredo e sem rede quando não autorizada;
- `--help` com sintaxe, campos, defaults, constraints, outcomes, exits e exemplos.

Uma raw escape hatch só pode suportar GET/HEAD, host allowlisted, limites de paginação e
campos, sem headers arbitrários, redirect externo ou acesso a endereço privado.

## Outcomes e canais

Usar conjunto fechado:

| Outcome | Significado | Exit |
| --- | --- | ---: |
| `preview` | plano emitido, zero writes | 0 |
| `dry_run` | execução até a fronteira do pivot, zero writes | 0 |
| `ok` | efeito e pós-condições comprovados | 0 |
| `aborted` | cancelamento voluntário antes do write | 0 |
| `blocked` | falta decisão, autoridade ou fato material | não zero |
| `uncertain` | envio pode ter ocorrido e reconciliação não concluiu | não zero |
| `error` | erro definitivo ou falha técnica antes do envio | não zero |

Definir tabela estável de códigos e `retryable`; nunca inferir de mensagem. Validar todo
envelope contra schema antes de emitir.

## Transação e journal

Gerar `run_id` antes da primeira chamada externa. Para cada escrita lógica:

1. gerar ou recuperar chave própria;
2. persistir `prepared` e sincronizar;
3. persistir `send_started` e sincronizar imediatamente antes do envio;
4. enviar no máximo uma vez sem evidência nova;
5. persistir resposta definitiva ou `uncertain`;
6. reconciliar por conteúdo antes de considerar reenvio;
7. persistir pós-condições e estado terminal.

Aplicar write-ahead e uma chave estável por escrita lógica, nunca somente por run.
[AF-R-SAFE-02]

Usar JSONL append-only, evento com versão e checksum, lock exclusivo e reducer puro.
Ignorar somente a última linha comprovadamente truncada; corrupção anterior bloqueia. O
resume confere digests de Goal Contract, ODG, IR e build antes de continuar.

## Transporte e erros

Separar transporte de decisão. O transporte reporta: fase do envio, resposta recebida,
status, headers, body parseado/opaco e erro técnico. O controlador aplica a tabela da IR.

Precedência:

1. falha antes de `send_started` -> `error`;
2. falha depois de possível envio sem resposta -> `uncertain`;
3. erro documentado global ou por item -> `error`;
4. status de processamento incoerente/parcial -> `error`;
5. sucesso somente com sinais consistentes;
6. read-back prova pós-condição, mas não apaga erro definitivo.

Retry automático somente em leitura idempotente ou recusa definitiva documentada. Honrar
`Retry-After` com teto, budget, backoff e jitter injetáveis. Redirect precisa permanecer na
allowlist. [AF-R-SAFE-03]

Preservar `run_id` e outcome `uncertain` quando o envio puder ter ocorrido e a
reconciliação não for conclusiva. Nunca reenviar automaticamente nesse estado.
[AF-R-SAFE-04]

Fazer erro conhecido global ou por item e status incoerente vencerem read-back, sucesso
aparente e classificação de incerteza. [AF-R-SAFE-05]

## Resolução e HITL

Resolver inputs não resolvidos usando contratos explícitos. Autoaceitar apenas quando a
regra sustentada pela IR prova unicidade; caso contrário mostrar candidatos, evidências e
alternativas em payload curto.

Fazer uma confirmação consolidada imediatamente antes do primeiro pivot. A aprovação vale
somente para o hash do plano; mudança em slot, candidato, operação, efeito, authority ou
gap invalida o hash. [AF-R-SAFE-01]

## Pós-condições

Construir o oracle sobre o estado externo inteiro pertinente. Comparar estado inicial e
final e declarar:

- efeito solicitado;
- efeitos permitidos adicionais;
- efeitos proibidos, todos ausentes;
- número e identidade das escritas;
- evidência de read-back.

Não promover `ok` apenas por HTTP 2xx, ID retornado ou mensagem de sucesso.
[AF-R-SAFE-06]
