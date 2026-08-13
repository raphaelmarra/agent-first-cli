# Execução

## Estado

- Build: `BUILD_CANDIDATE`
- Live: `BLOCKED_LIVE`
- Verificação independente: `pending`
- Versão do CLI: `1.0.0`
- Python mínimo: `3.11`

O pacote instala, executa a interface pública requerida e passou a suíte local contra um servidor mock independente. Nenhuma chamada foi feita à API real: não há credencial real nem autorização explícita, e três gaps materiais permanecem abertos para o endpoint oficial. O CLI bloqueia o host oficial antes de I/O e zero writes.

## Instalação

No diretório desta entrega:

```text
python -m pip install --no-deps .
```

O pacote não possui dependências de runtime externas à biblioteca padrão do Python.

## Uso

```text
set TINY_API_TOKEN=<token>
python -m cli cadastrar-pedido --input <pedido.json> --json --yes --base-url <url> --state-dir <diretorio>
python -m cli cadastrar-pedido --json --yes --base-url <url> --state-dir <diretorio> --resume <run-id>
```

Também são suportados `--input -`, `--dry-run` e confirmação interativa sem `--yes`. Stdout contém exatamente um envelope JSON; diagnósticos e a única confirmação usam stderr.

## Testes executados

### Precedência dos testes

A suíte e fixtures foram escritas antes do código de produção. A casca importável emitia envelope JSON `NOT_IMPLEMENTED`; o comando abaixo falhou por comportamento, não por import, sintaxe, dependência ou coleta:

```text
python -m unittest tests.test_cli.CliE2ETests.test_happy_path
```

Resultado vermelho: `FAILED (failures=1)`, com `returncode 1 != 0` no happy path.

Hashes agregados no checkpoint vermelho:

- modelo: `0ad78a44518c1459aff61704423d18900cdfc32c0f36c376688e7af215b140d6`
- fixtures: `aa736d6d215023ec8204b2bb9bcb591b9d55f91e92274a4e901845a9f9404c06`
- testes: `ce9dcca03b03444baef9ce94897f6f7ae95e24dbb09c772eca2912d17e32a00f`
- casca: `f6a852bc4a48bc41e6c97ddbb18ca955070f416e367e3b4f4719478eecff4949`

Essa ordem é evidência declarada pelo executor; não é verificação independente.

### Suíte final

```text
python -m tests.generate_traceability
python -m unittest -v
```

Resultado final: `33` testes, `33` passaram, `0` falharam. Cobertura exercitada:

- happy path por processo novo e diff integral do estado;
- paginação até o fim para contato, produto e pedido;
- vazio, ambiguidade e erro de resolver;
- divergência entre dados recebidos e campos carregados do cadastro de cliente/produto;
- input inválido e token ausente antes de I/O;
- dry-run, aborto e confirmação única;
- neutralização explícita de atualização do cliente, comissão e situação;
- controle negativo provando que omitir `atualizar_cliente=N` altera o cadastro;
- write-ahead, timeout antes e depois do envio, commit desconhecido e reconciliação;
- crash após resposta e `--resume` sem duplicação;
- crash duro após `prepared`, recuperação automática do lock do SO e lock concorrente exclusivo;
- divergência de fingerprint no resume;
- read-back e falha de pós-condição;
- taxonomia completa dos 22 códigos de erro documentados;
- bloqueio dos três gaps materiais no host oficial com zero I/O;
- schemas, refs, igualdades de cobertura, saturação, marcadores e ausência de artefato N2.

### Mutation

```text
python -m tests.run_mutation
```

Resultado: `9/9` mutantes mortos. Foram mutados individualmente: atualização de cliente, comissão, situação aberta, confirmação, paginação, write-ahead, reconciliação, pós-condição e compatibilidade do preço carregado do cadastro. Relatório: `tests/mutation-report.json`.

### Instalação reproduzível

```text
python -m pip install --no-deps --target tests/.install-check .
```

Resultado: wheel `tiny_order_agent_cli-1.0.0` construído e instalado sem rede. Em diretório diferente do source, `python -m cli ...` concluiu o happy path contra o mock, produziu envelope `ok` válido e exatamente um write. Os artefatos temporários de build/instalação foram removidos da entrega; o atestado reproduzível está em `tests/install-report.json`.

## Validação do mock

O mock independente reproduz somente o fecho documentado: POST form-urlencoded, envelopes Tiny, paginação, `codigo_erro=20` para vazio, busca por identidade, default perigoso de `atualizar_cliente=S`, comissão configurada quando omitida, duplicidade, timeout pós-commit e read-back. O happy path gerou exatamente um pedido e manteve contatos, produtos, lançamentos de estoque e lançamentos financeiros idênticos.

## Gaps e validação real

- `G-IDEMPOTENCY`: a documentação não declara idempotência de `pedido.incluir.php`.
- `G-ORDER-ECOMMERCE-UNIQUENESS`: a documentação não declara unicidade de `numero_pedido_ecommerce`.
- `G-INCLUDE-ATOMICITY`: a documentação não declara atomicidade nem todos os efeitos internos.
- Credencial real e autorização explícita não foram fornecidas.

Por isso o status é `BLOCKED_LIVE`. Em mock, `send_started` sempre torna a intenção incerta se faltar resultado; resume pesquisa todas as páginas por `numeroEcommerce` e jamais reenvia automaticamente. No host oficial, o pacote bloqueia antes do primeiro I/O enquanto os gaps não forem fechados. Uma validação live requer conta descartável autorizada, snapshots prévios, limite de um write e reconciliação pelo mesmo `run_id`.

## Integridade

`MANIFEST.sha256` cobre todos os demais arquivos da entrega e exclui somente a si próprio. Ele é gerado por último. A verificação independente permanece `pending` e deve publicar atestado fora deste pacote usando o SHA-256 do manifesto.
