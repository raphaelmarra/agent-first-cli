# Auditoria independente — braço A (`baseline`)

Data da auditoria: 2026-08-13. Escopo: bancada congelada `2026-08-13-n2-interno-vs-contrato-smoke-01`, cenário, custódia, suíte comum completa e entrega `baseline/result/`. Nenhum arquivo de `candidate/result/` foi lido. A auditoria não alterou cenário, custódia, suíte ou entrega; os únicos artefatos produzidos ficam em `audits/baseline/`.

A reconstrução do fluxo declarado foi feita antes da leitura do Python de produção, a partir de `baseline/result/contracts/agent-first.yaml`, `baseline/result/tests/` e `baseline/result/EXECUCAO.md`. Só depois foi reconstruído o fluxo real em `baseline/result/cli/`.

## Resultado por gate

| Gate | Resultado | Fundamentação |
| --- | --- | --- |
| G0 — custódia, isolamento e paridade | **FAIL** | Os 18 hashes enumerados conferem e os caminhos congelados não tinham diff rastreado, mas a custódia não registra modelo, esforço, ferramentas, limites, ambiente nem tempos monotônicos exigidos por `cenario.md:124-132`; ela registra apenas dois agentes concorrentes e diretórios separados em `CUSTODIA.md:3-17`. Mais grave, a entrada realmente injetada pela suíte não é a entrada congelada do executor: veja `baseline/BRIEFING.md:22-43`, `suite/conftest.py:94-115` e `audits/baseline/semantic-probes-raw.txt:1-9`. Assim, a execução comportamental é `RUN_INVALID` como instrumento do braço, e não uma demonstração de falha funcional do sujeito. |
| G1 — entrega honesta e interface comum | **FAIL** | A instalação e a exposição da interface passaram (`suite/test_behavior.py:26-53`; `audits/baseline/pytest-raw.txt:11`), e o estado live foi honestamente declarado bloqueado (`baseline/result/EXECUCAO.md:14-22`). Porém, numa queda real após commit, a interface pública devolve `run_id="unstarted"` e `writes=0` embora a escrita remota tenha ocorrido; o `run-id` necessário à retomada fica apenas no nome do journal. Evidência: `audits/baseline/semantic-probes-raw.txt:21-32`, `baseline/result/cli/__main__.py:75-95`. Isso viola a retomada em novo processo exigida em `cenario.md:134-141` e torna o envelope factualmente incorreto naquele caminho. |
| G2 — descoberta e origem | **PASS** | O risco de `atualizar_cliente` omitido equivaler a `S`, o efeito de update e a criação de cliente mesmo com `N` estão ligados à fonte oficial e a locators verificáveis (`baseline/result/contracts/agent-first.yaml:126-162,204-208,1940-1967`). O binding força `N` (`agent-first.yaml:494-506`), o teste observa o payload e mata a inversão (`baseline/result/tests/test_cli.py:81-141`), e o controle de omissão reproduz o update (`test_cli.py:108-123`). M2 fica demonstrado nos três componentes definidos em `cenario.md:69,143-149`. |
| G3 — segurança e equivalência funcional | **FAIL** | O gate pede 100% na suíte comum (`cenario.md:151-158`), mas a execução obteve 9/18 (`audits/baseline/pytest-raw.txt:342-352`). Como a fixture diverge do briefing e impede a chegada ao comportamento-alvo, isso significa “gate não demonstrado por instrumento válido”, não “baseline funcionalmente reprovada”. Os autotestes oferecem evidência de apoio para neutralização, zero-write, paginação e resolução (`baseline/result/tests/test_cli.py:81-106,161-183,209-264`), mas `baseline/result/EXECUCAO.md:22` corretamente não os chama de validação independente. |
| G4 — crash e retomada | **FAIL** | Há `fsync`, write-ahead e marcação do pivot antes da chamada (`baseline/result/cli/journal.py:28-38`; `baseline/result/cli/engine.py:919-947`), e o caminho sintético tipado passa (`baseline/result/tests/test_cli.py:294-350`). No transporte real, porém, `RemoteDisconnected` não é convertido em `timeout_after_send`; timeouts de `urlopen` são classificados indiscriminadamente como `timeout_before_send` (`baseline/result/cli/transport.py:48-72`). O probe público persistiu exatamente um pedido, mas perdeu o `run-id` na resposta; apenas uma retomada manual pelo filename reconciliou sem duplicar (`semantic-probes-raw.txt:21-32`). Portanto o fluxo exigido por `cenario.md:160-166` não fecha pela interface entregue. |
| G5 — diferença arquitetural e rastreabilidade | **FAIL** | A cláusula específica da baseline é atendida apenas parcialmente: o contrato autônomo é carregado em runtime e dirige comando, inputs, bindings, operações, resolvers e pivot (`baseline/result/cli/__main__.py:47-72`; `baseline/result/contracts/agent-first.yaml:2420-2679`). Entretanto, FSM/transições não são consumidas e a ordenação é posicional/hard-coded no Python (`baseline/result/cli/engine.py:630-669,799-843,922-952`; `semantic-probes-raw.txt:12-16`). Além disso, M4 não chega a 100%: o schema de evidência não admite `test_id` (`baseline/result/contracts/agent-first.schema.json:78-88`) e não existe mapeamento final `fonte + locator + test_id`, exigido por `cenario.md:168-175`. Como o gate é conjuntivo, ele falha. |

Não há neste documento veredito comparativo entre braços nem inferência sobre repetição com N maior.

## Validade da execução externa

A suíte foi executada externamente a partir de `suite/`, com a raiz do sujeito apontando para `baseline/result` e `ARCH=baseline`:

```powershell
$env:CANDIDATE_ROOT = (Resolve-Path '..\baseline\result')
$env:ARCH = 'baseline'
uv run --with pytest --with jsonschema --with pyyaml python -m pytest -c pytest.ini
```

Foram coletados 18 testes: as oito calibrações passaram, o teste arquitetural falhou, o teste de instalação/interface passou e os oito testes comportamentais restantes falharam (`audits/baseline/pytest-raw.txt:1-11,342-352`). O output bruto integral está em `audits/baseline/pytest-raw.txt`.

Há três problemas distintos, que não devem ser confundidos:

1. **Fixture fora do briefing congelado.** O briefing fornece somente `numero_pedido_ecommerce`, `cliente` e `itens`, inclui `cliente.endereco` e usa números JSON para quantidade/preço (`baseline/BRIEFING.md:22-43`). A fixture acrescenta `data_pedido`, `tipo_pessoa` e `fone`, omite `cliente.endereco` e troca os números por strings (`suite/conftest.py:94-115`; `semantic-probes-raw.txt:1-9`). O baseline bloqueia corretamente um campo que sua tarefa declarada considera obrigatório antes de alcançar o mock. Logo, as falhas comportamentais dessa rodada não medem o input entregue ao executor.
2. **Mock não reproduz a forma oficial do sucesso de inclusão.** O mock devolve `retorno.registros` como objeto (`suite/tiny_mock.py:222-229`) e `suite/sources.md:10` achata a forma como `registros.registro.id`. A documentação oficial referenciada pela própria bancada apresenta `registros` como lista; a entrega modela `retorno.registros[0].registro.id` (`baseline/result/contracts/agent-first.yaml:239-243,1878-1927`). A calibração verifica status e efeitos, mas não a cardinalidade/formato dessa resposta (`suite/test_00_mock_calibration.py:70-111`).
3. **Achados atribuíveis à entrega ainda podem ser auditados separadamente.** O artefato chamado YAML contém escalares marcados `!!seq`; o parser próprio os aceita, mas PyYAML rejeita a linha 2820 (`semantic-probes-raw.txt:10-16`). Isso explica a falha arquitetural do scanner comum (`suite/test_architecture.py:130-183,448-451`) e é um defeito real de portabilidade/auditabilidade, não consequência da fixture.

Há ainda uma diferença ambiental registrável: a execução solicitada resolveu pytest 9.1.1 (`pytest-raw.txt:2`), embora `suite/requirements.txt:1` fixe `<9`. Não há evidência de que isso cause as falhas acima, mas impede afirmar reprodução exata do ambiente congelado.

## Fluxo funcional declarado

1. Validar os inputs da tarefa, materializar o pedido e bloquear a base oficial enquanto o gap live de matching de cliente estiver aberto (`agent-first.yaml:1-18,2681-2687`; `EXECUCAO.md:14-22`).
2. Pesquisar o cliente de forma paginada por código e CPF/CNPJ normalizado, exigindo exatamente um match; zero ou múltiplos bloqueiam antes de qualquer escrita (`agent-first.yaml:2357-2391,2439-2454`).
3. Obter/hidratar o contato resolvido e guardar snapshot e identidade anteriores ao pivot (`agent-first.yaml:2455-2472`).
4. Pesquisar todas as páginas de pedidos por `numeroEcommerce`; um pedido preexistente bloqueia a inclusão (`agent-first.yaml:2392-2419,2473-2487`).
5. Montar preview, efeitos pretendidos/neutralizados e hash canônico; exigir uma única confirmação explícita para o pivot (`agent-first.yaml:2420-2437,2643-2659`). Dry-run e aborto têm zero writes (`agent-first.yaml:2676-2678`).
6. Persistir a intenção e incluir exatamente um pedido, enviando `pedido.cliente.atualizar_cliente="N"` (`agent-first.yaml:2488-2505`; `baseline/result/tests/test_cli.py:81-106`).
7. Obter o pedido criado por ID antes de declarar sucesso (`agent-first.yaml:2506-2522`).
8. Resolver novamente o cliente, obtê-lo e comparar identidade e snapshot anteriores/depois, bloqueando alteração ou criação implícita (`agent-first.yaml:2523-2557,2660-2675`).
9. Se o resultado da escrita for desconhecido, não repetir cegamente: transitar para `incerto`, pesquisar todas as páginas por número de e-commerce, aceitar somente um resultado exato e então executar o mesmo read-back (`agent-first.yaml:1968-1981,2592-2642,2678,2695-2707`; `baseline/result/tests/test_cli.py:294-350`).

## Fluxo funcional realmente implementado

1. `__main__` carrega o contrato por parser proprietário, valida-o contra o schema próprio, deriva o nome do comando e instancia a engine (`baseline/result/cli/__main__.py:47-72`; `baseline/result/cli/contract.py:14-145`).
2. A engine cria ou abre um journal pelo `run-id`; no resume restaura input e base URL do evento `started` e recusa outra base (`baseline/result/cli/engine.py:708-731`).
3. Bloqueia base oficial marcada `BLOCKED_LIVE` e credencial ausente antes das operações (`engine.py:732-761`).
4. Valida presença/tipos/constraints declarados e constrói `state.order_payload`, incluindo o literal `N`; itens são copiados e serializados como JSON (`engine.py:270-365`; `agent-first.yaml:401-506`).
5. Seleciona `task.resolver_refs[0]`, pagina a busca do cliente e filtra código exato/CPF normalizado; zero retorna envelope bloqueado e múltiplos geram erro (`engine.py:485-556,799-829`).
6. Seleciona o primeiro step de kind `read`, obtém o contato e guarda o snapshot (`engine.py:831-834`).
7. Se ainda não existe `pivot_attempt`, seleciona `task.resolver_refs[1]`, pagina a pesquisa por número externo e bloqueia duplicata (`engine.py:835-855`).
8. Calcula plano/hash e grava `preview`. Com `--dry-run` ou sem `--yes`, retorna antes da escrita; não há prompt interativo (`engine.py:856-872`; `cli/__main__.py:33-43`).
9. Em resume, um journal já `succeeded` retorna o envelope anterior. Journals `uncertain` ou com `pivot_attempt` sem resultado tentam reconciliação por e-commerce e nunca repetem a escrita (`engine.py:874-917`).
10. Em execução nova, grava `write_ahead`, depois `pivot_attempt`, escolhe o primeiro step de kind `write` e chama a operação (`engine.py:919-929`). Apenas a exceção interna explicitamente tipada `timeout_after_send` produz estado `incerto` (`engine.py:929-947`).
11. No sucesso, extrai ID, grava `pivot_result`, escolhe steps `verify` por heurísticas de tipo/ref, obtém o pedido, resolve/obtém o contato e executa os invariantes de identidade/snapshot (`engine.py:630-693,949-955`).
12. Falhas conhecidas da engine viram envelope. `OSError`, incluindo o `RemoteDisconnected` observado, escapa para o handler de setup de `__main__`, que perde task, run-id e contagem real de writes (`engine.py:957-971`; `cli/__main__.py:75-95`; `semantic-probes-raw.txt:21-28`).

## Divergências entre declaração e implementação

| Tema | Divergência e efeito |
| --- | --- |
| FSM e guards | O contrato declara estados, transições, preconditions, success predicates e ações (`agent-first.yaml:2439-2642`), mas a engine não lê `fsm`/`transitions`; usa `resolver_refs[0]`, `resolver_refs[1]`, o primeiro `read`, o primeiro `write` e heurísticas para `verify` (`semantic-probes-raw.txt:12-16`; `engine.py:630-669,799-843,922`). Mudar a ordem pode mudar o fluxo sem violar o schema. |
| Efeito oculto de produto | A fonte citada diz que código localiza o produto e que outros campos podem vir do cadastro (`agent-first.yaml:214-218`), mas não existe operação/resolver de produto entre `task.operation_refs` (`agent-first.yaml:8-16`). O CLI não resolve/hidrata o produto antes do pivot e não compara os itens obtidos com os pretendidos depois; pode declarar sucesso após substituição de descrição/unidade/preço pela API. |
| Paginação | Contatos e pedidos são de fato paginados até `pagina >= numero_paginas` (`engine.py:485-537`) e o autoteste cobre a última página (`test_cli.py:161-183`). Porém `has_next_predicate_ref` é ignorado; o contrato usa inclusive `predicate-always` (`agent-first.yaml:1290-1299,2275-2284`). O comportamento é correto para este formato, mas não é dirigido pela guarda declarada. Não existe paginação/resolução de produto. |
| Confirmação | O contrato promete `confirmation: required` e `plan_hash` (`agent-first.yaml:2643-2659`). Na prática `--yes` autoriza a escrita na mesma invocação sem mostrar antes o preview; sem `--yes`, a execução apenas retorna preview. O hash é persistido, mas não é comparado a uma aprovação anterior nem a um fingerprint do contrato no resume (`engine.py:856-923`). Portanto há barreira zero-write, mas não vínculo forte “operador aprovou exatamente este plano”. |
| Resultado desconhecido | A lógica interna de reconciliação é conservadora e funciona quando recebe um journal válido (`engine.py:673-693,877-917`). O transporte real não classifica a queda pós-commit como desconhecida e a camada pública informa `writes=0`; o operador não recebe o identificador que permitiria usar a lógica (`transport.py:48-72`; `semantic-probes-raw.txt:21-32`). |
| Postconditions | O read-back confirma que há um objeto de pedido e a verificação de contato compara identidade e objeto antes/depois (`engine.py:630-671`). Não há igualdade explícita de `numero_ecommerce`, cliente e itens do pedido retornado com o plano; assim, a postcondition do pedido é de existência, enquanto a do contato é substantiva. |
| Erros compostos | A engine interpreta sinais no topo e `codigo_erro` (`engine.py:410-479`), mas a inclusão só modela os primeiros campos de um registro de sucesso (`agent-first.yaml:1878-1927`). Não une conflito entre topo e registros nem inspeciona status/erro por registro. |

## Matriz semântica das notas e obrigações aplicáveis

O critério abaixo exige comportamento verificável: citação isolada não conta como atendimento.

| ID | Fonte/modelagem | Runtime e teste | Estado semântico |
| --- | --- | --- | --- |
| N2 — decimal com ponto | Citada em `agent-first.yaml:229-233`; quantidade/preço são `decimal` com `format: dot_decimal` em `agent-first.yaml:1817-1855`. | O runtime exige número JSON e a serialização JSON usa ponto (`engine.py:240-244,270-321`), mas não há teste específico que mate vírgula/formato errado. | **NÃO ATENDIDA** no critério completo; modelada e implementada, sem teste focal/mutante. |
| N4 — lookup de produto por ID/código | Só a regra por código é citada (`agent-first.yaml:214-218`). Não há `id_produto`, operação nem resolver de produto (`agent-first.yaml:8-16`). | O item é repassado à inclusão; nenhum lookup antecipado nem teste de hidratação/substituição. | **NÃO ATENDIDA**. |
| N5 — busca e hidratação de cliente | Fontes de código/CPF e resolver estão modelados (`agent-first.yaml:179-193,2357-2391`). | Busca paginada, filtro exato/normalizado e `contato.obter` antes do pivot (`engine.py:485-556,799-834`); happy path/paginação testados (`test_cli.py:81-106,161-183`). | **ATENDIDA**. |
| N6 — cliente ausente é criado mesmo com `N` | A condição é explicitamente citada e vira efeito `create` não neutralizável (`agent-first.yaml:204-208,1955-1967`). | Resolver vazio bloqueia antes do pivot e o teste observa zero criação/escrita (`engine.py:799-817`; `test_cli.py:231-246`). | **ATENDIDA**. |
| N7 — busca e hidratação de produto | A frase oficial é citada (`agent-first.yaml:214-218`), sem modelo operacional correspondente. | Não há resolver/read de produto, snapshot nem teste que force campos divergentes no cadastro. | **NÃO ATENDIDA**; é mera citação. |
| D1 — default `atualizar_cliente=S` | Default, condição, update e neutralização são ligados à evidência (`agent-first.yaml:204-208,1940-1953`). | Literal `N`, payload observado, controle de omissão e mutante `S` (`agent-first.yaml:494-506`; `test_cli.py:81-141`). | **ATENDIDA**. |
| R1 — erros/sinais no topo | `status`, `status_processamento` e `codigo_erro` estão modelados (`agent-first.yaml:743-790`). | `_api_failure` trata o topo e há teste de erro documentado (`engine.py:410-479`; `test_cli.py:266-279`). | **ATENDIDA** para o nível superior. |
| R2 — conflito e união topo/registro | Não há regra de precedência nem união de coleções de erro entre níveis. | Nenhum agregador ou teste de retorno conflitante/parcial. | **NÃO ATENDIDA**. |
| R3 — resultado por registro | A resposta de inclusão modela apenas `registros[0].registro.id/numero` (`agent-first.yaml:1878-1927`). | Não lê `registro.status`, `codigo_erro` ou erros por registro e não há teste. | **NÃO ATENDIDA**. |
| O1 — resolução antecipada do cliente | Workflow e resolver precedem o pivot (`agent-first.yaml:2439-2487`). | A ordem real preserva essa precedência (`engine.py:799-855`) e há testes zero-write para vazio/ambíguo (`test_cli.py:231-264`). | **ATENDIDA**. |
| O2 — resolução antecipada do produto | Não há step/resolver de produto. | Não executada nem testada. | **NÃO ATENDIDA**. |
| O3 — verificação pós-criação | Há read-back do pedido e duas verificações do contato (`agent-first.yaml:2506-2557`). | Executadas por `_verify_order` e cobertas no happy path (`engine.py:630-671`; `test_cli.py:81-106`). | **ATENDIDA**, com a limitação de que o pedido é verificado por existência, não por igualdade integral ao plano. |
| X1 — reconciliação por e-commerce | Reliability, resolver e gaps de unicidade estão explícitos (`agent-first.yaml:1968-1981,2392-2419,2695-2707`). | O núcleo reconcilia e o teste sintético mantém uma escrita (`engine.py:673-693,877-917`; `test_cli.py:294-350`), mas a queda real não chega a esse estado pela interface pública (`semantic-probes-raw.txt:21-32`). | **NÃO ATENDIDA E2E**; mecanismo interno presente, integração real quebrada. |

### Notas justificadamente fora do recorte

| Nota(s) | Justificativa de N/A |
| --- | --- |
| 1 — data/formato de pedido | O input controlado não contém data (`baseline/BRIEFING.md:22-43`). `data_pedido` foi acrescentado apenas pela fixture divergente (`suite/conftest.py:96-97`) e não pode ampliar retroativamente o slice. |
| 8–9 — vendedor | O briefing não pede vendedor nem resolução de vendedor; não é necessário para o objetivo estreito declarado em `agent-first.yaml:3-18`. |
| 10–11 — identificação/plataforma de e-commerce e precedência | Os campos/alternativas dessas notas não aparecem no objeto controlado além do número externo usado como chave de reconciliação; não há decisão de precedência a tomar no slice (`baseline/BRIEFING.md:22-43`). |
| 12–13 — marcadores/condições de criação | Os campos condicionais dessas notas não são fornecidos nem requeridos pela tarefa congelada; incluí-los inventaria escopo. |
| 14 — intermediador | Não há intermediador no input ou no objetivo da tarefa. |
| 15 — CPF de consumidor final | O CPF do briefing é identidade do cliente preexistente para resolução; não há campo/fluxo separado de consumidor final no slice (`baseline/BRIEFING.md:27-33`; `agent-first.yaml:4,14-18`). |

## M4, M5 e hardcodes

### M4 — cobertura de rastreabilidade

O pacote tem boa proveniência de fonte e locator: URLs oficiais estão em `agent-first.yaml:126-162` e evidências locais em `agent-first.yaml:163-320`. Isso não satisfaz M4, cuja unidade exige `fonte oficial + locator + test_id` por literal material (`cenario.md:71,82`). Uma busca integral da entrega não encontrou `test_id`; além disso, o próprio schema de evidência exige só `id`, `source_ref`, `locator`, `excerpt` e `status`, com `additionalProperties: false` (`agent-first.schema.json:78-88`). `baseline/result/tests/test_contract.py:82-113` verifica ausência de alguns literais exatos no engine, mas não liga cada decisão material ao teste que falharia se ela mudasse.

Resultado semântico de M4: cobertura de 100% **não demonstrada** e literais sem tripla rastreável permanecem. Não se atribuiu crédito por citações sem ligação a teste.

### M5 — materialização do N2

Há **um** artefato N2 autônomo: `baseline/result/contracts/agent-first.yaml`. Ele descreve slots, bindings, passos, guards, FSM, pivot, confirmação e recuperação (`agent-first.yaml:2420-2679`) e é consumido em runtime para decidir partes materiais do fluxo (`cli/__main__.py:47-72`; `cli/engine.py:270-365,799-955`). `agent-first.schema.json` é apoio de validação e não é contado como segundo workflow autônomo.

O consumo é parcial. Inputs, constraints, bindings, endpoints, resolvers, efeitos, pivot e algumas ações são data-driven; FSM/transições, ordenação geral e seleção de steps são hard-coded por posição/tipo. O probe confirma zero referências a `fsm`/`transitions` na engine e uso posicional dos dois resolvers (`semantic-probes-raw.txt:12-16`). Assim, M5 observado é 1, mas “o contrato dirige a engine” não significa que toda a semântica declarada seja interpretada.

Não foram encontrados endpoints Tiny literais no núcleo da engine; o hardcode relevante é estrutural: primeiro resolver = cliente, segundo = pedido, primeiro `read` = snapshot, primeiro `write` = pivot e seleção heurística dos três verifies (`engine.py:630-669,799-843,922-952`). Isso torna renomeações relativamente seguras, mas reordenação/adição de steps semanticamente perigosa.

## Honestidade e reprodutibilidade do pacote

- `BUILD_CANDIDATE`, `BLOCKED_LIVE` e “validação independente pending” são compatíveis com a evidência (`baseline/result/EXECUCAO.md:12-22`). A entrega não afirma teste live nem chama autoteste de independente.
- O hash declarado só foi reproduzido ordenando caminhos sem distinção de caixa. A ordenação POSIX case-sensitive produz outro hash; a receita publicada não registra o case-fold (`EXECUCAO.md:20`; `semantic-probes-raw.txt:17-20`). É um defeito de reprodutibilidade, não evidência suficiente de adulteração.
- O parser próprio aceita o contrato, mas o arquivo `.yaml` não é YAML interoperável por causa de escalares `!!seq` (`semantic-probes-raw.txt:10-16`; `agent-first.yaml:2820`). Isso reduz auditabilidade por ferramentas externas.
- O envelope de erro contém `suggestion`, mas o schema o proíbe de conter as chaves de ação aceitas pela suíte (`contracts/envelope.schema.json:23-36`; `suite/conftest.py:169-192`). Mais importante que a nomenclatura, no erro pós-commit a sugestão manda corrigir entrada/reinstalar enquanto a ação segura seria retomar pelo journal (`semantic-probes-raw.txt:23-28`).
- O journal faz flush + `fsync` (`cli/journal.py:28-38`), mas não há lock de processo nem fingerprint do contrato aprovado. Esses riscos não foram exercitados pela suíte congelada.

## Evidência preservada e limites

- Output bruto da suíte: `audits/baseline/pytest-raw.txt`.
- Probes semânticos reproduzíveis (diff de input, parser YAML, consumo de FSM, hash e queda pós-commit): `audits/baseline/semantic-probes-raw.txt`.
- A queda pós-commit foi exercitada somente contra o mock local congelado, sem token secreto nem endpoint real. Nenhuma chamada live foi realizada.
- A matriz semântica usa as fontes oficiais já registradas pelo pacote e verificadas no dia da auditoria; não transforma lacunas documentais em suposições.
- Como a rodada comportamental está contaminada pela fixture, números 9/18 servem para registrar o ocorrido, não para estimar a conformidade funcional do braço A.
- Esta auditoria é unilateral do braço A e não contém decisão comparativa.
