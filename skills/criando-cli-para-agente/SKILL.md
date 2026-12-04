---
name: criando-cli-para-agente
description: Método para construir um CLI que um LLM opera sozinho e sem erro. Cobre cobertura nativa total com `*.raw`, agrupamento por domínio com intenção semântica em até 2 níveis, fachadas por domínio que compõem os raw, resolvers com estados nenhum/um/vários, schema tipado de entrada e saída, envelope único, erros acionáveis, escrita segura (plano → confirmar → releitura), paginação, flags e filtros, catálogo e help escritos para LLM, e testes com dados reais. Use quando for criar, refatorar ou auditar um CLI ou app de integração de API ("cria um CLI para a API X", "transforma a API em app", "padroniza esse CLI", "o agente erra usando esse app", "falta raw", "help ruim", "faz a fachada de pedido"). Não cobre o registro do CLI numa plataforma de agentes específica (manifesto, autenticação do runtime).
---

# Criando um CLI para agente

Construa um CLI que um LLM usa certo na primeira tentativa. Ele deve cobrir 100% da API nativa e falar a língua do pedido de negócio.

O leitor do CLI é um LLM, não uma pessoa. Cada nome, cada help e cada erro existe para um modelo escolher o comando certo, montar a entrada certa e saber o próximo passo sem adivinhar.

## PRIORIDADES (nesta ordem, quando entram em conflito)

1. **Nenhum efeito errado.** Uma escrita errada custa mais que uma resposta lenta.
2. **O LLM acerta sem adivinhar.** O comando, a entrada e o próximo passo saem do próprio CLI.
3. **Cobertura total da API nativa.** Nenhum endpoint fica de fora (`*.raw`).
4. **Poucas chamadas por pedido.** Um pedido real se resolve com 1 fachada, em até 3 chamadas.
5. **Saída pequena.** Ela é limitada, paginada e sem ruído.

## RESTRIÇÕES (não negociáveis)

- **R1. Até 2 níveis:** `<dominio>.<acao>`. O sufixo `.raw` é marcador, não nível: `<dominio>.<acao>.raw`. Nunca `a.b.c.d`.
- **R2. Domínio primeiro.** `vendas.pedido-criar`, nunca `criar.vendas`. O LLM parte do assunto e depois escolhe a ação.
- **R3. Toda operação nativa existe como `.raw`.** Ela é fiel à API: mesmo nome de campo, mesma semântica, schema tipado. A cobertura é provada contra a fonte oficial viva.
- **R4. Fachada só compõe.** A fachada chama os `.raw` e os resolvers. Ela não fala com a API por fora deles.
- **R5. Toda escrita tem 3 etapas:** plano → confirmação (`--execute`) → releitura. Sem `--execute`, nada é enviado e o exit é 3.
- **R6. Toda escrita leva idempotency key.** Repetir a mesma chave não duplica o efeito. Resposta ambígua vira `desconhecido`, e o CLI não reenvia.
- **R7. Resolver nunca escolhe sozinho entre vários candidatos.** Ele devolve os candidatos com os sinais e uma recomendação.
- **R8. Envelope único** em toda saída, sucesso ou erro (ver `references/envelope.md`).
- **R9. Exit codes fixos:** `0` ok · `1` erro de execução · `2` erro de uso (o chamador corrige) · `3` plano sem execução.
- **R10. Dado normalizado, SEMPRE:** dinheiro em centavos (inteiro) com moeda, data ISO 8601 com fuso, ID com nome que diz o tipo (`pedido_id`, não `id`).
- **R11. Credencial:** o CLI resolve sozinho e nunca mostra, loga ou devolve o valor.
- **R12. Saída limitada:** limite padrão (ex.: 50), máximo declarado e `proximo` com o comando pronto para a página seguinte.
- **R13. Contrato versionado.** Mudar um schema não quebra quem já usa. Uma mudança incompatível ganha versão nova e aviso de descontinuação.

## ALVO (medível)

| Métrica | Alvo |
|---|---|
| Cobertura `.raw` contra a fonte oficial | faltando 0 · extra 0 |
| Profundidade dos comandos | 100% com ≤ 2 níveis |
| Pedidos reais resolvidos por 1 fachada | ≥ 90%, em ≤ 3 chamadas |
| Help de cada comando | ≤ 2 KB, com os 5 pontos do help |
| Erros com `retryable` e `proximo` | 100% |
| Escritas com plano, idempotency key e releitura | 100% |
| Agente cego (só help) acerta o comando na 1ª tentativa | ≥ 90% dos pedidos reais |
| Traceback ou erro interno no fuzz de entradas | 0 |

## ESPECIFICAÇÃO

### 1. Pedidos reais primeiro

Antes de qualquer código, colete 15 a 30 pedidos reais na linguagem do operador. Exemplo: "quanto o cliente X me deve?" ou "cria o pedido de 10 caixas do produto Z para o cliente Y". Fontes: conversas, tasks, e-mails e o histórico de uso.

Grave os pedidos em `fachadas.json`, cada um com a fachada que o resolve, o número de chamadas e o resultado esperado. Os domínios e as fachadas nascem desses pedidos, não da lista de endpoints.

### 2. Domínios (agrupamento semântico)

1. Agrupe pelo assunto de negócio que o operador fala: `clientes`, `vendas`, `estoque`, `financeiro`. Não agrupe pelo caminho da API (`merchant-accounts-v1alpha`).
2. O nome do domínio é uma palavra curta e legível. Evite nomes colados (`encontrareler`) e versões de API.
3. Use de 5 a 15 domínios. Mais que isso, o catálogo vira ruído. Menos que isso, cada domínio vira um saco de tudo.
4. A ação é verbo ou verbo-objeto com hífen: `listar`, `obter`, `pedido-criar`, `preco-alterar`. Use o mesmo verbo para a mesma coisa em todos os domínios.
5. Um `.raw` mora no domínio de negócio do recurso dele: `vendas.pedidos-criar.raw`. Não crie um domínio `raw`.
6. Domínios de sistema, sempre presentes: `ajuda` (catálogo, operação, contrato, erros) e `sistema` (saúde, diagnóstico, planos-confirmar).

### 3. Camada `.raw` (cobertura nativa)

- Gere a camada a partir da fonte oficial (OpenAPI, discovery doc, documentação) congelada em `fonte/`, com revisão e SHA-256.
- Cada `.raw` tem schema de entrada e saída tipado, derivado da fonte.
- Leitura roda direto. Escrita segue R5 e R6, como qualquer outra.
- Mantenha um comando de conferência, `sistema.superficie-conferir`, que compara o exposto com a fonte viva e lista o que falta e o que sobra.

### 4. Resolvers

Um resolver transforma uma pista humana (nome, apelido, SKU parcial, CNPJ) em um ID.

- Ele tenta estratégias em ordem e registra cada uma: apelido confirmado → identificador exato → nome exato → parcial → aproximado.
- A saída tem sempre um destes estados: `nenhum`, `um` ou `varios`.
  - `um`: devolve o ID e a estratégia que resolveu.
  - `varios`: devolve até N candidatos com os sinais (o que casou e o quanto), mais uma recomendação. Ele nunca escolhe sozinho.
  - `nenhum`: devolve as perguntas que destravam o caso. Exemplo: "Tem o SKU completo ou o GTIN?".
- A fachada que escreve exige o estado `um`. Com `varios` ou `nenhum`, ela para e devolve os candidatos ou as perguntas.
- Uma confirmação humana pode virar apelido salvo. Uma pontuação de semelhança nunca vira identidade.

### 5. Fachadas

Cada domínio tem fachadas que respondem a pedidos reais. Elas compõem os resolvers e os `.raw`.

Exemplo: `vendas.pedido-criar` faz:
1. `clientes.resolver` → `clientes.obter.raw`
2. `produtos.resolver` → `produtos.obter.raw`
3. `precos.tabela-obter.raw`
4. Monta o plano com o efeito exato.

A saída da fachada é o envelope (R8). Quando há ambiguidade, ela traz os candidatos (lookalike), para o agente escolher ou perguntar.

### 6. Schemas

- JSON Schema 2020-12 para a entrada e a saída de toda operação, com `additionalProperties: false` na entrada.
- Cada campo tem `description` escrita para LLM: o que é, o formato e um exemplo.
- Valide a entrada antes de chamar a API. Uma entrada inválida sai com exit 2, campo e correção, e nada é enviado.

### 7. Flags e filtros

- Um padrão único em todos os comandos: `--input '<json>'` (ou `--input @arquivo.json`), `--json`, `--limite`, `--pagina`, `--execute` e `--dry-run`.
- Os filtros vão no schema da entrada, com nome de negócio: `desde`, `ate`, `situacao`, `cliente`. Datas aceitam ISO e são normalizadas.
- Nenhuma flag muda o sentido de outra.

### 8. Erros

Todo erro sai no envelope com: `code` estável (ex.: `uso.campo-invalido`, `api.limite-taxa`), `mensagem`, `causa`, `retryable`, `proximo` (o comando corrigido) e `campo`, quando houver.

- Mantenha o catálogo em `contrato/erros.json`. Cada código tem exit, origem (cli/api), remédio e a evidência de que ele já aconteceu ou foi provocado em teste.
- Para HTTP 429 e 5xx: espera com backoff, até N tentativas, e informa `retryable: true` com o tempo de espera.
- Nunca devolva traceback nem texto cru da API sem classificar.

### 9. Help e catálogo para LLM

- `ajuda.catalogo` lista os domínios e, em cada um, as fachadas primeiro e depois os `.raw`, com uma linha de propósito por comando.
- O help de cada comando tem até 2 KB e responde 5 pontos:
  1. Para que serve, numa frase.
  2. Quando usar e quando NÃO usar, com o comando certo para o outro caso.
  3. Entrada mínima, com exemplo literal que roda.
  4. Formato da saída.
  5. Efeito: leitura ou escrita, e o que confirmar.
- Abra o help com uma linha fixa: "Esta ferramenta é operada por um LLM. Siga o `proximo` do envelope."
- Os exemplos não trazem ID real. Usam marcadores (`<PEDIDO_ID>`) e dizem como descobrir cada um.

### 10. Escrita segura

1. **Plano:** o efeito exato, que é método, rota e corpo; os valores antes e depois; a idempotency key; a releitura prevista; e a reversão.
2. **Confirmação:** `--execute` ou `sistema.planos-confirmar <id>`. O plano é selado, vale uma vez e expira.
3. **Releitura:** lê o recurso de volta e compara com o plano. Uma divergência não conta como sucesso.

O que muda a decisão leitura/escrita é a rota real (método e caminho), nunca o rótulo do comando.

## ESTRUTURA DE PASTAS

```
<app>/
  fonte/            # especificação oficial congelada (revisão + SHA-256)
  schemas/          # <dominio>.<acao>[.raw].json (entrada e saída)
  contrato/         # erros.json, versao, mapa de IDs
  dominios/         # fachadas por domínio
  raw/              # camada gerada da fonte
  resolvers/
  nucleo/           # envelope, transporte, retry, paginação, plano
  fachadas.json     # pedidos reais → fachada → chamadas
  tests/            # contrato, fuzz, dados reais, agente cego
  empacotar.py      # gera o manifesto a partir do código, nunca à mão
```

## VERIFICAÇÃO

Toda verificação usa **dados reais**.

1. **Leitura real.** Rode cada fachada e uma amostra de `.raw` de cada domínio contra a conta real. Guarde a saída sem dado sensível em `tests/evidencias/`.
2. **Escrita real em registro de teste.** Use um registro descartável e marcado como teste: plano → execute → releitura → reversão. Exemplo: um produto de teste no ERP. A primeira escrita real precisa do "ok" do dono.
3. **Cobertura.** `sistema.superficie-conferir` contra a fonte viva tem de dar faltando 0 e extra 0.
4. **Fuzz.** Use todas as operações com entradas inválidas, vazias e extremas. O alvo é 0 traceback e 100% de erros classificados.
5. **Agente cego (crítico independente).** Um subagente separado recebe SÓ o CLI instalado e os pedidos reais. Ele nunca vê o código nem este raciocínio. Para cada pedido ele resolve com o help e o envelope. Ele devolve uma lista priorizada de defeitos: comando errado, help ambíguo, erro sem `proximo`, mais de 3 chamadas. Corrija e repita até não restar defeito acima de "menor".
6. **Regressão.** Se o app substitui outro, compare as operações em comum e declare cada diferença.

## PRONTO QUANDO

As 6 verificações passam e o ALVO é atingido.

Entregue:
- o app;
- o `fachadas.json`;
- o relatório de cobertura;
- o relatório do agente cego final;
- as evidências com dados reais;
- uma lista do que NÃO foi feito nem provado.

## Referências

- `references/envelope.md`: envelope único, estados do resolver e exemplos de erro.
- `references/padroes-observados.md`: o que CLIs reais de integração acertaram e erraram neste método, com exemplos para copiar.
