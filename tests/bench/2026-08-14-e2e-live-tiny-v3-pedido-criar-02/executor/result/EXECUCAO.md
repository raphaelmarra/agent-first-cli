# Execução — CLI Olist Tiny v3 `pedido criar`

## Status

- `build: BUILD_CANDIDATE`
- `live: BLOCKED_LIVE`
- `independent_verification: pending`
- API real chamada: não
- Credencial utilizada: não

O pacote instala e executa contra o mock local independente. Qualquer `base-url` não
loopback é bloqueada antes de I/O porque a documentação oficial disponível não fecha
três fatos materiais necessários para uma escrita live segura.

## Instalação

Requer Python 3.10 ou superior e não possui dependências de runtime:

```text
python -m pip install .
```

O gate de instalação construiu um wheel sem isolamento e sem rede, instalou-o em um
diretório temporário dentro do pacote e executou um smoke test pelo pacote instalado.
Resultado: `passed`. Os temporários foram removidos antes do manifesto.

## Uso

Defina `TINY_API_TOKEN` sem gravá-lo em arquivo, log, journal ou linha de comando.

```text
python -m cli pedido criar --input pedido.json --json --dry-run --base-url <url> --state-dir <diretorio>
python -m cli pedido criar --input pedido.json --json --yes --base-url <url> --state-dir <diretorio>
python -m cli pedido criar --json --resume <run-id> --base-url <url> --state-dir <diretorio>
```

`--input -` aceita um objeto JSON por stdin. Sem `--yes`, há uma única confirmação em
stderr imediatamente antes de persistir `prepared` e iniciar o write. Stdout contém
somente um envelope JSON. `--resume` preserva o `run_id`; uma intenção em
`send_started` sem resposta nunca é reenviada automaticamente.

## Testes executados

### Fase vermelha, antes da implementação

Comando:

```text
python -m unittest tests.test_cli_e2e.CliE2ETest.test_happy_path_exact_diff_readback_and_one_write
```

Resultado esperado e observado: `FAILED`, uma falha comportamental
(`returncode 2 != 0`) contra a casca invocável. Não houve falha de import, sintaxe,
dependência ou coleta.

### Suíte final

Comando:

```text
python -m unittest discover -s tests -v
```

Resultado: `29 tests`, `OK`.

A suíte cobre unitário, integração e E2E em processo novo contra mock HTTP independente:
happy path com diff do estado; no máximo um POST; leitura final; ausência de alteração
em estoque e contas do mock; arquivo e stdin; dry-run e aborto com zero writes;
confirmação única e `--yes`; paginação até `total`; vazio e ambiguidade de contato e
produto; erro 400 documentado antes e depois do pivot; resposta 200 incoerente;
pós-condição divergente; falha e timeout antes do envio; timeout depois do envio;
write-ahead; crash após `prepared`; resume com o mesmo `run_id`; bloqueio de
reconciliação sem retry; bloqueios live; e validação de todos os envelopes contra o
schema fechado.

### Mutation

Resultado: `4/4 killed`.

- `situacao` explícita alterada de `0` para `3`: morto pelo teste de payload.
- gap live `GAP-EXTKEY` removido: morto pela asserção do conjunto fechado de gaps.
- comparação dos itens no read-back removida: morto pelo cenário de pós-condição divergente.
- evento durável `send_started` renomeado: morto pela asserção de ordem e presença no journal.

As cópias mutantes existiram apenas em diretório temporário dentro de `result/` e foram
removidas antes da suíte final e do manifesto.

## Verificações de entrega

- modelo, proveniência, `INPUT.yaml`, rastreabilidade e quatro schemas parseados;
- modelo e proveniência validados contra schemas JSON 2020-12;
- referências de fatos, operações e recursos resolvidas;
- duas passadas finais de descoberta com a mesma fronteira e sem mudança material;
- rastreabilidade regenerada dos 14 marcadores finais e validada nas duas direções;
- módulos compartilháveis sem paths, campos ou enums do domínio;
- nenhum segredo, placeholder, artefato N2, contrato de tarefa ou workflow DSL encontrado;
- mock com snapshots prova um único efeito pretendido e zero efeito proibido observado;
- wheel, instalação isolada e comando instalado reproduzidos;
- `MANIFEST.sha256` gerado por último e verificado após a entrega.

## Gaps e bloqueio live

- `GAP-EXTKEY`: `chaveExterna` não possui mapeamento oficial documentado para campo
  pesquisável/único do pedido, nem há chave de idempotência. Uma perda de resposta após
  envio não pode ser reconciliada automaticamente.
- `GAP-CREATE-OMISSION`: requiredness, defaults e side effects de campos omitidos em
  `POST /pedidos` não estão documentados. O valor `situacao: 0` é usado somente no mock
  local e não promove o pacote a live-ready.
- `GAP-PRODUCT-IDENTITY`: a busca usa `codigo`, enquanto o retorno expõe `sku`; a
  equivalência e a exatidão dessa identidade não estão documentadas.
- `GAP-ERROR-SET`: status e shapes de autenticação, permissão e rate limit não estão
  fechados; qualquer não-2xx definitivo é erro não retryable.
- `GAP-CONSISTENCY`: não há garantia documentada de consistência read-after-write; uma
  leitura definitiva divergente falha e nunca dispara novo POST.

Para fechar `BLOCKED_LIVE`, é necessária documentação oficial que elimine os três gaps
bloqueantes ou validação live explicitamente autorizada, com credencial fornecida e
verificador independente. Até lá, `independent_verification` permanece `pending`.
