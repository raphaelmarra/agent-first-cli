# CLI Agent-First

**Como construir um CLI que um LLM usa certo na primeira tentativa.**

Quase todo CLI de API foi feito para pessoas. Ele espelha os caminhos da API, devolve erro em texto livre e confia que alguém vai ler a documentação. Um agente LLM erra nesse terreno: escolhe o comando errado, inventa campo, repete uma escrita e duplica um pedido.

Este repositório é um método curto, em forma de skill para agentes, para construir CLIs onde o leitor é um LLM.

## Antes e depois

```text
Antes (espelho da API)                      Depois (agent-first)
──────────────────────────────────────────  ─────────────────────────────────────────
accounts.v1.orders.lineItems.create         vendas.pedido-criar       ← fachada
erro: "400 Bad Request"                     vendas.pedidos-criar.raw  ← API nativa
cria na hora, sem volta                     { ok, dados, plano, proximo, erro{...} }
"cliente acme" → pega o 1º resultado        exit 3 = plano; --execute = efeito; releitura
                                            resolver: nenhum | um | varios + candidatos
```

## As regras, em 30 segundos

1. **Até 2 níveis.** `<dominio>.<acao>`, com o domínio primeiro.
2. **Toda a API nativa existe como `.raw`.** O `.raw` é marcador, não nível.
3. **Fachadas por domínio** resolvem pedidos reais em ≤3 chamadas e compõem os `.raw`.
4. **Resolvers com 3 estados:** `nenhum`, `um` ou `varios`. Com `varios`, nunca escolhem sozinhos.
5. **Schema tipado** na entrada e na saída (JSON Schema 2020-12).
6. **Envelope único** em toda saída: `ok`, `dados`, `plano`, `releitura`, `paginacao`, `proximo` e `erro`.
7. **Exit codes fixos:** `0` ok · `1` falha · `2` erro de uso · `3` plano, nada enviado.
8. **Erro acionável:** `code`, `causa`, `retryable` e `proximo` (o comando corrigido). Backoff em 429.
9. **Escrita segura:** plano → `--execute` → releitura, com idempotency key.
10. **Paginação limitada**, com o comando pronto da página seguinte.
11. **Dado normalizado:** dinheiro em centavos, datas ISO com fuso.
12. **Credencial invisível:** o CLI resolve sozinho e nunca mostra o valor.
13. **Help e catálogo escritos para LLM.** Cada help tem até 2 KB e diz quando NÃO usar o comando.

Os detalhes estão em [`SKILL.md`](criando-cli-para-agente/SKILL.md).

## Instalar

A skill funciona em qualquer agente que lê skills em Markdown (Claude Code, Codex e similares).

```bash
git clone https://github.com/raphaelmarra/agent-first-cli
cp -r agent-first-cli/i18n/pt-BR/criando-cli-para-agente ~/.claude/skills/
```

Depois peça ao agente: *"cria um CLI agent-first para a API X"*.

## Conteúdo

```text
skills/criando-cli-para-agente/
  SKILL.md                         o método: prioridades, restrições, alvo, spec, verificação
  references/envelope.md           envelope, resolver, plano e catálogo de erros, com exemplos
  references/padroes-observados.md o que CLIs reais acertaram e erraram
```

## Como o método se valida

Um CLI só está pronto quando passa em 6 verificações:

1. Leitura com dados reais.
2. Escrita real num registro de teste, com releitura e reversão.
3. Cobertura contra a especificação oficial viva: faltando 0, extra 0.
4. Fuzz de entradas: 0 traceback.
5. **Agente cego:** um LLM que vê só o help e os pedidos reais, nunca o código, tenta resolver cada pedido. O ciclo se repete até não restar defeito acima de "menor".
6. Regressão contra o CLI anterior, quando ele existe.

## Origem e limites

- O método nasceu do estudo de cerca de 25 CLIs de integração em produção, todos operados por agentes. Eles cobrem ERP, banco, e-mail, anúncios, analytics, marketplace e redes sociais.
- O texto está em português.
- Esta versão ainda não foi aplicada do zero num CLI novo e medido contra o alvo. Esse é o próximo passo.
- A versão anterior deste repositório (metodologia N1/N2/N3, ADRs e bancadas) está no histórico do git.

## Licença

MIT. Veja [LICENSE](../../LICENSE).
