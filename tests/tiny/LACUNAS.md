# LACUNAS — consolidado (Tiny v2, workflow "criar pedido")

> Consolidação deduplicada das lacunas registradas em `modelos/*.md`. Regra: lacuna se registra, nunca se inventa.
> Prefixos: INC=incluir-pedido, OBP=obter-pedido, PSP=pesquisar-pedidos, ALT=alterar-pedido, LES=lancar-estoque, LCO=lancar-contas.

## Globais (doc como um todo)

- **L-GLOBAL-1** — Tabelas "Status de Processamento" e "Códigos de erro" citadas em todas as páginas mas nunca transcritas; endpoint `/api-v2/tabelas/codigos-erros` existe na nav mas fora do escopo (não modelado). Impacta steering de erro em todos os endpoints.
- **L-GLOBAL-2** — Tabelas de domínio citadas sem endpoint no escopo: Cidades/municípios (`/api-v2/tabelas/lista-municipios` existe, fora do escopo), Países (`lista-paises`, idem), Meios de pagamento NFe (`tabelas-nota-fiscal`, idem), formas de envio (sem endpoint na nav).
- **L-GLOBAL-3** — Rate limits, webhooks e deprecações da API v2 não documentados nas páginas de endpoint (Etapa 0: "lacunas que SEMPRE registra").
- **L-GLOBAL-4** — `llms.txt` do portal indexa apenas a API v3 (`/api-reference/...`); a v2 (`/api-v2/...`) não aparece no índice agent-first, embora cada página v2 sirva render `.md`. Sem spec OpenAPI v2 encontrada nos probes.

## Pedidos — incluir-pedido

- **L-INC-1** — efeito de `id_ecommerce`/`ecommerce`/`numero_pedido_ecommerce` combinados (dedupe? acoplamento?) — só a rejeição de duplicata por `numero_pedido_ecommerce` é evidenciada.
- **L-INC-2** — se `cliente.cpf_cnpj` atua como chave de busca do cliente (a nota só menciona "campos de código").
- **L-INC-3** — (fundida em L-GLOBAL-2) tabelas externas citadas: municípios, países, formas de envio, tabela NFe, Status de Processamento, códigos de erro.
- **L-INC-4** — `default_source` de `item.valor_unitario` (lista de preço? cadastro do produto?).
- **L-INC-5** — idempotência formal do endpoint (retentativa segura).
- **L-INC-6** — limite de pedidos por chamada (retorno é lista de registros; tamanho máximo do lote não dito).
- **L-INC-7** — comportamento assíncrono/parcial (`status_processamento` por registro vs global).

## Pedidos — obter-pedido

- **L-OBP-1** — `id_lista_preco`/`descricao_lista_preco` tipados `object` na fonte (provável erro de doc).
- **L-OBP-2** — divergências de schema vs incluir: `item.codigo` 20 vs 60; `info_adicional` vs `informacao_adicional`; parcela sem `destino` no retorno.
- **L-OBP-3** — `frete_por_conta` vocab [R,D,T,3,4,S] aqui vs [R,D] em incluir — conjunto aceito na escrita?
- **L-OBP-4** — quando `data_envio`/`data_entrega` são populados.

## Pedidos — pesquisar-pedidos

- **L-PSP-1** — tipos incoerentes: `nome_vendedor` declarado int; `idVendedor` string vs `id_vendedor` int.
- **L-PSP-2** — vocab de `situacaoOcorrencia` não referenciado; sem endpoint de ocorrências no escopo.
- **L-PSP-3** — campo de ordenação de `sort` não documentado.
- **L-PSP-4** — nenhum exemplo/formato de erro documentado.
- **L-PSP-5** — `dataInicial`/`dataFinal`: exigência mútua não declarada.
- **L-PSP-6** — exemplo mostra `situacao: "Atendido"`, ausente do enum da página obter-pedido — vocab real de situações diverge entre páginas.

## Pedidos — alterar-pedido

- **L-ALT-1** — payload declarado `xml` apenas (incluir aceita xml/json).
- **L-ALT-2** — tipos inconsistentes no exemplo de retorno (`numero` string vs int).
- **L-ALT-3** — sem tabela de retorno formal nem erros documentados (situação não alterável, id inválido, validação).
- **L-ALT-4** — idempotência e side effects (re-baixa estoque? atualiza cliente como incluir?).
- **L-ALT-5** — exemplo de request truncado (`<pedido>...</pedido>`) na fonte.
- **L-ALT-6** — efeito de alterar pedido já com estoque/contas lançados (acoplamento não documentado).

## Pedidos — lancar-estoque

- **L-LES-1** — sem endpoint de depósitos na doc v2 para resolver `id_deposito`.
- **L-LES-2** — erros indocumentados (estoque insuficiente, pedido inexistente, dupla baixa).
- **L-LES-3** — idempotência: consequência de lançar 2× (crítico).
- **L-LES-4** — interação `id_deposito` × `nome_deposito` do payload de inclusão.
- **L-LES-5** — pré-condição de situação do pedido.

## Pedidos — lancar-contas

- **L-LCO-1** — semântica/formato de `numero_doc` e do `id` retornado.
- **L-LCO-2** — erros indocumentados.
- **L-LCO-3** — comportamento sem parcelas configuradas.
- **L-LCO-4** — idempotência: dupla geração de títulos (crítico).
- **L-LCO-5** — papel de `parcela.destino` sobre os títulos gerados.

## Contatos

- **L-PSC-1** — se `cpf_cnpj` pode ser usado sozinho na pesquisa (sem `pesquisa`, obrigatório).
- **L-PSC-2** — semântica de `dataCriacao` (match exato? a partir de?).
- **L-PSC-3** — escopo/case/acentos da busca parcial em `pesquisa`.
- **L-OBC-1** — `crt` string(1) em obter vs int(1) em incluir.
- **L-OBC-2** — estrutura interna de `pessoas_contato[]` só documentada em incluir.
- **L-OBC-3** — sobreposição `contatos` (string) vs `pessoas_contato` (array).
- **L-INC-C-1** — `codigo` como chave de upsert/dedupe na inclusão?
- **L-INC-C-2** — vocab de `tipos_contato[].tipo` sem tabela na doc v2.
- **L-INC-C-3** — idempotência/dedupe da inclusão.
- **L-CON-4** — `situacao` com 3 vocabs divergentes: escrita [A,I,S] / obter [A,E,I,S] / pesquisa ["Ativo","Excluido"].
- **L-CON-5** — zero resultados na pesquisa retorna erro (codigo_erro 20), não lista vazia — steering crítico já modelado; validar se pesquisar-pedidos se comporta igual (sem exemplo na fonte → ver L-PSP-4).

## Produtos

- **L-PSPR-1** — `pesquisa` casa nome E código com a mesma string? Precedência?
- **L-PSPR-2** — `idListaPreco` também recalcula `preco_promocional`?
- **L-PSPR-3** — sem filtro de código exato dedicado (só busca parcial) — risco de falso match.
- **L-OBPR-1** — `situacao` no retorno de obter [A,I] vs pesquisa [A,I,E].
- **L-OBPR-2** — preço retornado por obter é da lista padrão? (sem parâmetro idListaPreco).
- **L-OBPR-3** — header `Developer-Id`: formato/obtenção indocumentados.
- **L-OBE-1** — depósitos vêm com `nome` sem `id`; lancar-estoque exige `id_deposito` (compõe L-LES-1).
- **L-OBE-2** — saldo em tempo real ou cacheado?
- **L-OBE-3** — comportamento sem "Considerar estoque para API" (MultiEmpresas).

## Listas de preço / Vendedores

- **L-PLP-1** — bloco `erros[]` ausente da tabela de retorno (só no exemplo).
- **L-PLP-2** — base de cálculo de `acrescimo_desconto`.
- **L-PLP-3** — comportamento de zero resultados.
- **L-PVE-1** — busca parcial não afirmada (diferente de contatos/produtos/listas).
- **L-PVE-2** — bloco de erros ausente da tabela de retorno.
- **L-PVE-3** — tipo real de `codigo` (declarado string, exemplo numérico).
- **L-PVE-4** — vocab de `situacao` não declarado.
- **L-PVE-5** — formato de zero resultados e erros de negócio.

## Tabelas de domínio

- **L-TFP-1** — schema do retorno de tabelas-formas-pagamento indocumentado; lista de formas é exemplificativa.
- **L-TFP-2** — erros indocumentados.
- **L-TFP-3** — relação dos códigos da tabela com valores dos exemplos ("dinheiro", "credito"...) não confirmada.
- **L-TPD-1** — schema do retorno de tabelas-pedido indocumentado.
- **L-TPD-2** — erros indocumentados.
- **L-TPD-3** — divergência de vocab de situações entre páginas (obter: 8 valores; pesquisa: "Atendido"; alterar: "aberto"/"aprovado") sem resolução confirmável.

## Validação dinâmica pendente (automático — spec: toda aresta confidence < 1)

- **L-VAL-1** — 61 arestas do GRAFO.md aguardam confirmação por tráfego (13×0.85, 22×0.7, 26×0.5): nenhuma `validated`. Inclui as 2 arestas `writes` críticas (atualização de cliente, criação de marcador em pedido.incluir) e a escrita em estoque de lancar-estoque.
- **L-VAL-2** — idempotência de todos os endpoints de escrita (L-INC-5, L-ALT-4, L-LES-3, L-LCO-4, L-INC-C-3) só se resolve com execução real.
