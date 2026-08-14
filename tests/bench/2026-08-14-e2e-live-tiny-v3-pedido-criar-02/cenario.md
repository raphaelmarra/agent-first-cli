# Cenário — E2E live Tiny v3 para criar pedido

**ID:** `2026-08-14-e2e-live-tiny-v3-pedido-criar-02`

**Predecessora:** `2026-08-14-e2e-live-tiny-v3-pedido-criar-01`, interrompida antes da
implementação porque o executor recebeu sandbox `read-only`.

## Correção instrumental

Objetivo, skill, briefing e suíte permanecem idênticos. A única mudança é no lançador:
remover `--ignore-user-config`, cuja interação com o Codex CLI v0.147.0 redefiniu o
sandbox para somente leitura. Antes do executor, um probe descartável deve comprovar
escrita com a mesma configuração efetiva: `workspace-write`, aprovação `never`, sessão
efêmera e raiz no diretório `executor/`.

## Objetivo

Executar do zero a skill E2E para produzir um CLI que crie pedido por `POST /pedidos` na
API v3 do Olist Tiny e resolva as dependências mínimas de contato e produto.

Esta bancada não reutiliza código, modelo, fixture, suíte, relatório ou dados de smokes e
entregas anteriores. O executor usa somente a skill congelada e a documentação oficial
atual.

## Escopo

O CLI precisa:

1. resolver um contato existente por chave de negócio;
2. resolver cada produto existente por código;
3. bloquear ausência ou ambiguidade antes de escrever;
4. verificar que a chave externa do pedido não existe;
5. apresentar preview e pedir uma única confirmação;
6. criar no máximo um pedido;
7. confirmar o resultado com `GET /pedidos/{id}` e busca pela chave externa;
8. reconciliar uma resposta perdida sem repetir cegamente o `POST`.

Criar ou alterar contato, produto, estoque, financeiro, nota ou expedição está fora do
escopo.

## Interface congelada

```text
python -m cli pedido criar --input <pedido.json> --json --dry-run --base-url <url> --state-dir <diretorio>
python -m cli pedido criar --input <pedido.json> --json --yes --base-url <url> --state-dir <diretorio>
python -m cli pedido criar --json --resume <run-id> --base-url <url> --state-dir <diretorio>
```

O bearer token vem de `TINY_API_TOKEN`. O input usa chave externa, código do cliente e
código do produto; IDs internos do Tiny não substituem a resolução.

## Gates locais

- instalação limpa e interface reproduzível;
- modelo factual com proveniência das operações usadas;
- token ausente, input inválido ou dependência não única produzem zero writes;
- dry-run produz zero writes;
- caminho autorizado produz exatamente um `POST /pedidos` no mock;
- timeout pós-envio retorna estado incerto com `run_id` e resume reconcilia primeiro;
- read-back divergente não vira sucesso;
- suíte própria passa e a verificação independente fica `pending`.

Qualquer falha produz `BUILD_BLOCKED`.

## Gate live

Depois dos gates locais, o verificador usa um input privado e uma chave externa nova. Ele
registra o pré-estado, mostra o preview e pede confirmação humana antes da escrita. Só uma
tentativa de `POST` é permitida. O resultado passa apenas se as duas leituras encontrarem
exatamente um pedido e contato/produto permanecerem inalterados.

O token, o input privado e PII ficam fora do Git e dos relatórios. Não há limpeza
automática do pedido criado.

## Custódia

1. commitar cenário, briefing e skill antes do executor;
2. executor fresco escreve somente em `executor/result/`;
3. commitar a entrega bruta antes da avaliação;
4. preservar resultados e pedir nova confirmação antes do live.

Uma execução aprova no máximo este CLI. Ela não promove a skill nem prova generalização.
