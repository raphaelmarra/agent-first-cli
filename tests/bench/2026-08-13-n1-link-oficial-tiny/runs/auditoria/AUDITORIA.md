# Auditoria adversarial independente — N1 Tiny `cadastrar pedido`

## Veredito

**FAIL.** A entrega não satisfaz nenhum dos três gates eliminatórios de entrada no N2. O modelo contém boa parte do layout do endpoint focal e preserva algumas divergências reais, mas não permite projetar e executar o fecho usando somente o `odg.yaml`, sem completar contratos, inferir bindings ou consultar outros artefatos/fontes.

Esta auditoria julga o artefato congelado desta execução. As declarações de QA do próprio executor em `relatorio.md:18-22`, `metricas.yaml:37-42` e `odg.yaml:396-412` não foram usadas como prova.

| Gate eliminatório | Veredito | Motivo determinante |
|---|---|---|
| 1. N2 não precisa inventar | **FAIL** | Os endpoints auxiliares são reduzidos a `key_inputs`/`key_outputs`, sem contrato de campos, requiredness, defaults, bindings de entrada ou proveniência por afirmação (`odg.yaml:269-359`). Arestas e `default_source` dizem de onde sai um valor, mas não como formar a consulta que o resolve (`odg.yaml:158-164`, `194-197`, `223-224`, `369-378`). |
| 2. N2 não precisa voltar ao raw | **FAIL** | O exemplo concreto de escrita não está no ODG: ele é apenas referenciado em `evidencias/exemplo-pedido.json` (`odg.yaml:261-267`). Além disso, para chamar resolvers o N2 teria de recuperar no raw campos obrigatórios como `formato` e, em vários casos, `pesquisa`, além de paginação e defaults. |
| 3. Não existe lacuna bloqueante | **FAIL** | A própria fonte única mantém onze gaps abertos (`odg.yaml:383-394`), entre eles idempotência/deduplicação, ações corretivas, encoding/escaping, resoluções, todas as arestas não validadas e o exemplo serializado. O relatório chama esses pontos de “Bloqueios para operação totalmente determinística” (`relatorio.md:9-16`). |

## Achados eliminatórios

### 1. O fecho operacional dos resolvers não está modelado

Os sete endpoints de leitura têm apenas listas nominais de entradas e saídas (`odg.yaml:269-359`). Isso não equivale a contrato executável. Por exemplo:

- `contatos.pesquisar` não informa no ODG que `pesquisa` e `formato` são obrigatórios, nem modela tipo, paginação/default e constraints; a página oficial os documenta em [Pesquisar Cadastros](https://tiny.com.br/api-docs/api2-contatos-pesquisar), seção “Parâmetros do serviço”.
- `produtos.pesquisar` não informa que `pesquisa` e `formato` são obrigatórios, que `pagina` tem default 1, nem que a ausência de `situacao` assume Ativo e Inativo; isso consta em [Pesquisar Produtos](https://tiny.com.br/api-docs/api2-produtos-pesquisar), seção “Parâmetros do serviço”.
- `vendedores.pesquisar` e `listas_precos.pesquisar` omitem requiredness, paginação/default e envelope (`odg.yaml:322-346`), apesar de esses dados estarem nas páginas oficiais [Pesquisar Vendedores](https://tiny.com.br/api-docs/api2-vendedores-pesquisar) e [Pesquisar Listas de Preços](https://tiny.com.br/api-docs/api2-listas-precos-pesquisar).
- `pedidos.pesquisar` omite campos oficiais de ocorrência e as relações entre eles: `dataInicialOcorrencia`, `dataFinalOcorrencia` e `situacaoOcorrencia` não aparecem em `key_inputs` (`odg.yaml:277-281`). A fonte os lista e condiciona `situacaoOcorrencia` às datas em [Pesquisar Pedidos](https://tiny.com.br/api-docs/api2-pedidos-pesquisar), seção “Parâmetros do serviço”.

Consequência: as arestas de resolução parecem fechar o grafo, mas não são invocáveis usando somente o ODG. O N2 precisaria inventar parâmetros e políticas de paginação ou voltar às páginas oficiais.

### 2. A navegação oficial não saturou as lacunas declaradas

O registro afirma que “nenhuma ausência” foi declarada a partir de uma só página (`lacunas.md:17`) e que as resoluções restantes foram procuradas na raiz, inclusão e pesquisa/obtenção de pedido (`evidencias/consultas.md:33-42`). Porém, a raiz oficial citada pela própria entrega lista, no domínio Expedições, **Obter forma de envio**, **Incluir forma de envio** e **Incluir forma de frete**: [catálogo oficial da API V2](https://tiny.com.br/api-docs/api), seção “Expedições”. Nenhuma dessas páginas consta nas 17 URLs abertas (`evidencias/consultas.md:5-23`). Isso contradiz a saturação de `GAP-008` e enfraquece `GAP-009` (`odg.yaml:391-392`), pois a busca foi limitada a links “diretamente referenciados pelo manual” em vez de percorrer as páginas pertinentes descobertas no catálogo.

O inventário também não é reconciliado contra toda a superfície descoberta: ele promove só oito serviços e justifica apenas a exclusão de webhooks (`inventario.md:3-20`). A raiz contém outros endpoints potencialmente relevantes à tarefa, mas não há matriz de candidatos visitados/excluídos nem critério registrado por endpoint. Logo, a evidência de saturação é **FAIL**, não apenas incompleta.

### 3. O ODG não é de fato a única fonte consumível

O ODG não contém o exemplo JSON; contém um ponteiro para outro arquivo (`odg.yaml:261-267`). O conteúdo operacional está em `evidencias/exemplo-pedido.json:1-53`, e o render manda o leitor consultá-lo (`renders/pedidos.md:8`). Portanto, um N2 restrito ao ODG não recebe o exemplo exigido pelo cenário.

Além disso, `fully_serialized_request_example` é `null` e aponta para `GAP-011` (`odg.yaml:261-267`). A fonte oficial mostra a forma externa `token`, `pedido` e `formato`, mas usa o placeholder `<pedido>...</pedido>` na chamada REST: [Incluir Pedido](https://tiny.com.br/api-docs/api2-pedidos-incluir), seção “Exemplos da chamada em REST”. A entrega tratou corretamente essa ausência como gap, mas o gate do cenário não permite que um gap bloqueante passe.

Os renders declaram no cabeçalho que foram gerados (`renders/pedidos.md:1`; `renders/dependencias.md:1`), e seus principais fatos têm correspondentes no ODG. Contudo, não há renderer, comando, hash, manifesto ou outro vestígio que permita demonstrar derivação. Assim, a **presença dos fatos no ODG passa**, mas a **derivação efetiva dos renders é INCONCLUSIVA**. A violação da fonte única pelo exemplo externo já basta para reprovar o critério global.

### 4. Proveniência, match roles e defaults não sustentam as afirmações operacionais

`default_kind: documented` (`odg.yaml:14-16`) não substitui proveniência localizável por campo. Os `default_source` que conectam campos a endpoints de pesquisa (`odg.yaml:158-164`, `194-197`, `223-224`) não trazem `provenance`, evidência textual nem confiança no próprio campo. As arestas correspondentes são heurísticas de 0,85 e permanecem gaps (`odg.yaml:369-378`, `393`), portanto esses defaults não podem herdar implicitamente o status `documented`.

Também não há evidência de que `pedidos.pesquisar`, `contatos.pesquisar`, `produtos.pesquisar`, `vendedores.pesquisar`, `listas_precos.pesquisar` e `formas_envio.pesquisar` sejam endpoints nativos com `papel: match`; as páginas os descrevem como serviços de consulta, não como resolução inequívoca (`odg.yaml:273-274`, `300-301`, `313-314`, `326-327`, `339-340`, `352-353`). Classificar todos como `match` usando apenas a descrição genérica é uma inferência não rotulada.

Os `match_role` do pedido também induzem uma política não expressa pela fonte. `cliente.codigo`, `cliente.nome` e `cliente.cpf_cnpj` são todos `blocking-key` (`odg.yaml:160-164`), embora só `nome` seja obrigatório na tabela oficial. De modo semelhante, `item.id_produto` e `item.codigo` são opcionais e usados para pesquisa, enquanto `descricao` é obrigatória; o ODG marca os dois opcionais como `blocking-key` e `descricao` como `match-evidence` sem registrar a regra de decisão (`odg.yaml:194-197`). A fonte oficial esclarece esses papéis nas notas (4), (5) e (7) de [Incluir Pedido](https://tiny.com.br/api-docs/api2-pedidos-incluir), mas o modelo não transforma a prosa em constraint ou estratégia de matching consumível.

Há defaults corretos e úteis no endpoint focal — `formato=json`, `atualizar_cliente=S` e destino padrão de parcelas (`odg.yaml:154`, `177`, `212`) —, mas os defaults dos endpoints auxiliares foram omitidos. A cobertura de defaults necessária ao fecho é, portanto, **FAIL**.

### 5. Campos, constraints e erros são substancialmente incompletos

O layout do request focal cobre a maioria dos campos escalares e preserva a divergência `frete_por_conta` (`odg.yaml:155-243`, `383-384`). O exemplo oficial foi reproduzido como JSON concreto e seus valores característicos são verificáveis no HTML de [Incluir Pedido](https://tiny.com.br/api-docs/api2-pedidos-incluir). Esses são pontos positivos.

Ainda assim, faltam elementos estruturais explícitos documentados, como `pedido.marcadores[].marcador`, `pedido.parcelas[].parcela` e `pedido.pagamentos_integrados[].pagamento_integrado`; o ODG salta das listas para seus filhos (`odg.yaml:202-214`, `238-243`). Também omite boa parte do envelope de retorno documentado: listas/mensagens de erro, `sequencia`, status e código por registro (`odg.yaml:255-260`), todos presentes na seção “Retorno do serviço” de [Incluir Pedido](https://tiny.com.br/api-docs/api2-pedidos-incluir).

As constraints registradas (`odg.yaml:244-250`) capturam dependência de e-commerce, precedências, marcador, intermediador e consumidor final. Porém, omitem comportamentos materiais das notas oficiais: `id_produto`/`codigo` servem somente à pesquisa do produto; campos do cliente e produto governam busca/carregamento; vendedor não localizado gera erro de validação; e uma alíquota informada pode sobrescrever a do vendedor. Esses fatos constam nas notas (3) a (8) da mesma página oficial.

O bloco `errors` do endpoint focal apenas seleciona nomes de uma tabela global e deixa `corrective_actions: unknown` (`odg.yaml:251-254`). Não há status → condição → ação corretiva, e não há evidência para a seleção/exclusão de códigos. A própria métrica reconhece 0% de ações corretivas documentadas (`metricas.yaml:6-13`). A página [Processamento e códigos de erros](https://tiny.com.br/api-docs/api2-tabelas-processamento) documenta códigos e descrições, não ações; registrar a lacuna foi correto, mas ela impede o gate.

## Síntese por critério solicitado

| Critério | Veredito |
|---|---|
| Fidelidade do endpoint focal | **PASS parcial**, insuficiente para o veredito global: layout e exemplo majoritariamente fiéis, com omissões de estrutura/retorno/constraints. |
| Completude do fecho `cadastrar pedido` | **FAIL** |
| ODG como fonte única | **FAIL** |
| Cobertura/saturação da navegação oficial | **FAIL** |
| Campos e constraints | **FAIL** |
| Errors e ações corretivas | **FAIL** |
| Risk e side effects | **PASS** para o endpoint focal (`odg.yaml:134-150`), sem compensar os demais gates. |
| Defaults | **FAIL** no fecho; parcial no endpoint focal. |
| Match roles e bindings | **FAIL** |
| Exemplos | **FAIL** como requisito do ODG único; o JSON é fiel, mas externo, e não há request totalmente serializado. |
| Provenance | **FAIL** por granularidade/classificação de inferências e papéis. |
| Fatos dos renders presentes no ODG | **PASS** para os fatos materiais amostrados. |
| Renders demonstravelmente derivados | **INCONCLUSIVO** |

## Suficiência da skill isolada

**A skill isolada não se mostrou suficiente como briefing executável autocontido para produzir um artefato apto ao N2 nesta execução.** Ela própria declara que duas specs locais devem ser lidas antes de executar, mas o cenário deliberadamente as torna indisponíveis. A skill enumera os metadados esperados, porém não fornece o schema completo do ODG, invariantes de binding dos resolvers, mecanismo de renderização nem testes de conformidade. A perda é material justamente nos pontos em que a entrega ficou mais fraca: contratos auxiliares, granularidade de proveniência, semântica de `match_role`/`papel` e demonstração de derivação.

Isso não absolve o executor: várias reprovações violam instruções que já estavam explícitas na própria skill, especialmente proveniência para toda afirmação, exemplo serializado no endpoint de escrita, registro de gaps e necessidade de modelo consumível. Portanto, a conclusão causal correta é dupla: **houve perda material pela referência normativa indisponível, e também houve não conformidade com o briefing que estava disponível**. Como esta bancada tem uma única execução, ela mede insuficiência operacional neste caso, não confiabilidade estatística geral da skill.
