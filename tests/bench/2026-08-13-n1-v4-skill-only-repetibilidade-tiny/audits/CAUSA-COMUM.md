# Causa comum — serialização YAML nos cinco runs N1

**Escopo:** comparação independente dos cinco `runs/n1-0X/odg.yaml` contra `cenario.md` e `skills/modelar-api-agent-first/SKILL.md`.  
**Parser:** `js-yaml` 4.1.1, primeira falha sintática de cada documento.

## Resultado comparativo

Não existem cinco parse errors. Existem **quatro falhas de parse** e **uma corrupção semântica silenciosa** da mesma família causal.

| Run | Resultado | Primeira evidência | Mecanismo |
| --- | --- | --- | --- |
| n1-01 | `PARSE_FAIL` | `runs/n1-01/odg.yaml:183:54` — `shape: object with itens[] and paginacao` | `[]` não citado dentro de mapa em flow style encerra/abre coleção na gramática. |
| n1-02 | `PARSE_FAIL` | `runs/n1-02/odg.yaml:203:74` — `path: body.itens[].id` | Mesmo uso de `[]` não citado em valor flow. |
| n1-03 | `PARSE_FAIL` | `runs/n1-03/odg.yaml:202:92` — `path: pagamento.parcelas[].dias` | Mesmo uso de `[]` não citado em valor flow. |
| n1-04 | `PARSE_FAIL` | `runs/n1-04/odg.yaml:526:52` — `shape: retorno.pedidos[].pedido` | Mesmo uso de `[]` não citado em valor flow. |
| n1-05 | `PARSE_OK`, conteúdo corrompido | `runs/n1-05/odg.yaml:25`, `:82`, `:125`, `:168`, `:224-225` | Vírgulas não citadas em texto livre são tratadas como separadores; surgem sete chaves inesperadas com valor nulo. |

Os quatro erros sintáticos têm a mesma mensagem do parser: `missed comma between flow collection entries`. O n1-05 evitou o primeiro mecanismo ao citar paths como `"itens[]"`, mas conservou o padrão perigoso de inserir texto livre não citado em mapas compactos.

## Atribuição causal

### Causa sistêmica primária: skill

A skill fornece como contrato canônico dezenas de mapas em flow style e manda apenas substituir marcadores (`skills/modelar-api-agent-first/SKILL.md:139-141`). Ela coloca valores potencialmente livres ou contendo indicadores YAML nesses mapas, por exemplo:

- `description: <text>` em `skills/modelar-api-agent-first/SKILL.md:167`;
- `path: <path>` em `skills/modelar-api-agent-first/SKILL.md:179` e `:194`;
- `shape: <shape>` em `skills/modelar-api-agent-first/SKILL.md:181-182`;
- gaps inteiros, incluindo `question` e `safe_behavior`, em `skills/modelar-api-agent-first/SKILL.md:267-268`;
- ledger, evidências e provas de gap com texto livre em `skills/modelar-api-agent-first/SKILL.md:273-289`.

O gate final verifica saturação, refs, epistemologia e gaps (`skills/modelar-api-agent-first/SKILL.md:299-310`), mas não manda executar um parser YAML nem rejeitar chaves desconhecidas após round-trip. O parser sozinho capturaria n1-01 a n1-04, porém não n1-05; portanto, a ausência é dupla: validação sintática e validação estrutural estrita.

Como cinco executores independentes manifestaram a mesma classe de risco em posições diferentes, a explicação mais forte é que o formato demonstrado pela skill induz serialização frágil. O defeito é sistêmico, não uma coincidência de conteúdo da Tiny.

### Causa proximal: executores

Cada executor ainda é responsável por entregar `odg.yaml` válido. Os executores n1-01 a n1-04 não citaram paths/shapes com `[]` e não executaram um parse antes da entrega. O n1-05 tratou `[]` corretamente, mas não citou textos com vírgulas e não verificou a árvore carregada contra o contrato.

Assim, a atribuição é:

- **skill:** causa comum e dominante, por prescrever o padrão frágil e omitir o gate executável;
- **executores:** causas proximais de cada manifestação, por não validar a serialização final.

Não há evidência para atribuir as cinco ocorrências somente aos executores: a repetição 5/5 e a correspondência direta com o template flow-style apontam para uma falha de interface da skill.

## Recomendação mínima — não implementada

Alterar somente o contrato operacional da skill para:

1. proibir mapas em flow style quando qualquer valor for texto livre, path, shape, locator, question, condition, behavior ou excerpt; usar block style nesses casos;
2. tornar obrigatório, antes da entrega, carregar o arquivo com um parser YAML 1.2 e validar a árvore resultante contra as chaves permitidas e obrigatórias do contrato, rejeitando chaves desconhecidas.

O primeiro item remove os dois mecanismos observados. O segundo transforma a regra em procedimento verificável e captura tanto falhas sintáticas quanto a corrupção silenciosa do n1-05. Nenhuma correção foi aplicada nesta auditoria.
