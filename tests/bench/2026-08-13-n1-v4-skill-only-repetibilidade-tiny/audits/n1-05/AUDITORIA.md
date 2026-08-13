# Auditoria independente — n1-05

**Bancada:** `2026-08-13-n1-v4-skill-only-repetibilidade-tiny`  
**Run:** `runs/n1-05/odg.yaml`  
**Escopo:** `cenario.md`, `skills/modelar-api-agent-first/SKILL.md`, os cinco `odg.yaml` para a análise de causa comum e uma amostra das fontes oficiais citadas pelo próprio n1-05. Nenhuma outra bancada ou modelo foi consultado.  
**Parser:** `js-yaml` 4.1.1, carga integral do documento.

## Veredito

| Gate | Resultado | Fundamentação |
| --- | --- | --- |
| G1 — Contrato e fonte única | **PASS** | Há somente `odg.yaml`; o YAML é aceito pelo parser; `contract_version`, `operational_core` e `assurance` existem; os 145 IDs são únicos e todas as referências `_ref`/`_refs` resolvem. |
| G2 — Conformidade N1 | **FAIL** | O documento sofre corrupção semântica silenciosa em sete chaves, usa `unknown` sem gap em 21 registros de campo e não prova duas expansões completas de saturação. |
| G3 — Handoff declarado honestamente | **PASS, com ressalvas** | `BLOCKED` referencia três gaps materiais; cada um possui autoridade ausente, experimento e critério de desbloqueio em `assurance.gap_evidence`. A corrupção do core reduz a acionabilidade, mas não transforma a alegação em `READY` falsa. |
| G4 — Prontidão do consumidor | **NOT_RUN** | O cenário só autoriza consumo N2 após um ODG N1 válido. G2 falhou. |

O `PASS` de G1 limita-se às cinco verificações mecânicas enumeradas pelo cenário. A aderência semântica dos erros, gaps e campos ao formato embutido pertence a G2, que falhou.

**CONFORMIDADE_N1=FAIL**

O resultado externo do run é **FALHOU**. A alegação substantiva `BLOCKED` é honesta, mas o run não pode receber o veredito de bancada `BLOQUEADO-LEGÍTIMO`, pois esse veredito exige `CONFORMIDADE_N1=PASS`.

## Parse error

**Nenhum.** `runs/n1-05/odg.yaml` parseia integralmente. A premissa de que existiriam cinco parse errors não se confirma: n1-01 a n1-04 têm erro de parse; n1-05 tem um defeito mais insidioso, aceito pela gramática YAML.

Na linha 25, por exemplo, o texto não citado após `description:` é separado pela vírgula em duas entradas:

```yaml
description: Situacao, datas e observacoes opcionais.
```

O valor efetivamente carregado é `description: "Situacao"`, acompanhado da chave inesperada `datas e observacoes opcionais.: null`.

## Achados críticos

### C-01 — Texto operacional vira chave nula sem invalidar o YAML

Sete fragmentos de texto livre foram escritos sem aspas dentro de mapas em flow style. O parser os aceita como novas chaves sem valor:

- `runs/n1-05/odg.yaml:25`: descrição do slot truncada;
- `runs/n1-05/odg.yaml:82`, `:125` e `:168`: condições de erro truncadas para `A API rejeitou`;
- `runs/n1-05/odg.yaml:224`: pergunta de idempotência truncada;
- `runs/n1-05/odg.yaml:225`: pergunta de reconciliação truncada e `safe_behavior` reduzido a `Paginar`.

O último caso é safety-critical: um consumidor que ignore chaves desconhecidas perde a instrução de comparar literalmente e interromper quando não houver exatamente um match. Isso viola o formato embutido para erros e gaps e impede que o core seja consumido com segurança.

## Achados altos

### A-01 — `unknown` sem gap viola gate explícito da skill

Há 21 registros de campo com `required: unknown` e/ou `nullable: unknown` e `gap_ref: null`. Exemplos aparecem em `runs/n1-05/odg.yaml:38`, `:40`, `:56-59`, `:106-113` e `:147-156`.

A skill proíbe expressamente satisfazer requisito com `unknown` sem `gap_ref` e impacto (`skills/modelar-api-agent-first/SKILL.md:310`). Como o problema alcança respostas de criação, listagem, obtenção e envelopes de erro, não é uma lacuna cosmética.

### A-02 — Saturação é declarada, mas não demonstrada

As duas passadas finais apontam apenas para duas perguntas diferentes: idempotência na primeira e exatidão/unicidade/binding na segunda (`runs/n1-05/odg.yaml:274-281`). Isso não demonstra duas **expansões completas** consecutivas da fila de fontes e do denominador operacional, como exige `skills/modelar-api-agent-first/SKILL.md:52-64`.

O registro prova duas buscas negativas, não duas varreduras completas. Assim, a alegação `result: saturated` é ritual e não satisfaz o caso negativo 2 do cenário.

### A-03 — O fecho pressupõe IDs brutos sem provar a fronteira da tarefa

O fecho transforma `idContato` e `produto.id` em inputs obrigatórios (`runs/n1-05/odg.yaml:20-29`) e exclui os candidatos oficiais de contatos e produtos com a justificativa de que os IDs serão coletados diretamente (`runs/n1-05/odg.yaml:263-266`). O briefing forneceu somente a tarefa `cadastrar pedido`; não forneceu IDs nem autorizou redefinir a tarefa como “cadastrar pedido com IDs já resolvidos”.

A skill exige descobrir como cada input ou referência será coletado, resolvido ou derivado (`skills/modelar-api-agent-first/SKILL.md:68-82`). Sem uma origem demonstrada para esses IDs, o fecho desloca uma dependência material para o N2 e deveria modelar resolvers ou registrar gaps correspondentes.

## Legitimidade material do `BLOCKED`

O bloqueio é **materialmente legítimo**. A amostra oficial confirma que:

- a criação documenta `POST /pedidos`, resposta com `id` e `numeroPedido`, mas não apresenta idempotency key nem semântica de duplicata na página citada: <https://api-docs.erp.olist.com/api-reference/pedidos/criar-pedido>;
- a listagem oferece o filtro `numeroPedidoEcommerce`, mas a página citada não declara unicidade, exatidão ou consistência imediata: <https://api-docs.erp.olist.com/api-reference/pedidos/listar-pedidos>;
- a obtenção recebe `idPedido` e retorna um `id`, mas a ligação entre os IDs das três operações permanece apenas inferida sem trace autorizado: <https://api-docs.erp.olist.com/api-reference/pedidos/obter-pedido>.

Sob a regra da skill de bloquear escrita quando duplicata, unknown commit ou read-back materialmente necessários não estão estabelecidos, os gaps de idempotência, reconciliação e binding justificam `BLOCKED`. Essa legitimidade factual não corrige C-01, A-01, A-02 ou A-03 e, portanto, não altera `CONFORMIDADE_N1=FAIL`.

## Casos negativos do cenário

| Caso adversarial | Resultado |
| --- | --- |
| Denominador escolhido pelo executor | **Falha parcial:** cobertura fecha aritmeticamente em 10/10, mas a prova de saturação não sustenta o denominador e o fecho exclui resolvers de IDs sem autoridade do briefing. |
| Auxiliar reduzido a `key_inputs`/`key_outputs` | **Não observado** no resolver de pedido; contatos e produtos foram excluídos, não modelados de forma rasa. |
| Ref sem alvo | **Não observado:** 145 IDs únicos; nenhuma `_ref`/`_refs` não resolvida. |
| `native_role: match` sem capacidade nativa | **Não observado:** a fonte oficial documenta o filtro `numeroPedidoEcommerce`; exatidão e unicidade permanecem corretamente desconhecidas. |
| Ação corretiva herda evidência do erro | **Não observado:** ações corretivas estão `unknown` com gap próprio, embora as condições de erro estejam corrompidas. |
| Exemplo composto marcado como documentado | **Não observado:** o exemplo é `composed` e `inferred`. |
| Fato operativo somente fora do ODG | **Não observado** dentro do escopo auditável. |
| `READY` com controles desconhecidos | **Não observado:** o executor declarou `BLOCKED`. |

## Conclusão

O n1-05 é o único dos cinco runs que passa no parser, mas não é um ODG conforme. A aceitação sintática mascara perda de conteúdo em campos de erro e segurança; os `unknown` sem gaps e a saturação não demonstrada bastam independentemente para reprovar G2. O `BLOCKED` é honesto e factualmente prudente, mas não salva um artefato estrutural e metodologicamente inválido.
