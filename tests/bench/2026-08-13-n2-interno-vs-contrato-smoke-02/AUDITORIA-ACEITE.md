# Auditoria de aceitação da skill e da entrega

## Conclusão

A skill candidata possui critério de aceitação extremamente rigoroso: foram extraídas
364 obrigações atômicas. Quase todas são eliminatórias. Ela cobre entrada, descoberta
oficial, modelo factual, lowering interno, test-first, CLI, segurança de escrita,
unknown-commit, rastreabilidade, schemas, manifesto e validação independente.

O rigor textual, sozinho, não tornou a aceitação executável. Há requisitos sem ID nativo,
alguns dependem de autodeclaração e o executor pôde declarar `BUILD_CANDIDATE` mesmo
falhando o próprio gate final. Para o loop seguinte, o veredito será calculado
externamente: todos os bloqueadores precisam passar; não haverá autoaprovação nem média.

## Cobertura normativa extraída

| Bloco | Obrigações |
| --- | ---: |
| Entrada e limites | 16 |
| Arquitetura inviolável | 22 |
| Entrega e formato | 23 |
| Passe 1 | 34 |
| Passe 2 | 49 |
| Passe 3 | 23 |
| Passe 4 | 57 |
| Passe 5 | 69 |
| Passe 6 | 40 |
| Gate final | 31 |
| **Total** | **364** |

## Qualidade do critério

### Forte e verificável

- fail-closed antes de qualquer escrita insegura;
- default e efeito colateral neutralizados explicitamente;
- write-ahead, commit desconhecido, reconciliação e resume sem duplicação;
- diff do estado final, não apenas resposta HTTP;
- ausência de contrato N2 em runtime;
- schemas, referências, manifesto, segredos e interface pública;
- rastreabilidade bidirecional e testes de mutação.

### Frágil sem instrumento externo

- provar que o executor não leu fontes locais proibidas;
- provar pesquisa exaustiva e duas passadas sem mudança material;
- provar que testes foram escritos antes do código;
- provar que o manifesto foi realmente o último arquivo gerado;
- julgar “menor vertical slice” e “sem generalização prematura”.

Esses itens precisam de isolamento e checkpoints do orquestrador, não de declaração do
mesmo agente que escreveu o pacote.

## Avaliação por artefato entregue

| Artefato | Status | Evidência e motivo |
| --- | --- | --- |
| `INPUT.yaml` | PASS | Objetivo, restrições, cláusulas, fontes e hashes foram preservados. |
| `model/api-model.yaml` | FAIL | Parseia, mas é semanticamente fraco: fatos genéricos não estruturam todo o fecho operacional e os retornos conflitantes. |
| `model/provenance.yaml` | PASS PARCIAL | Ledger e locators existem; a incompletude do modelo impede fechar a cobertura factual. |
| `schemas/` | PASS FORMAL / FAIL SEMÂNTICO | As instâncias validam, porém o schema do modelo aceita uma representação mais fraca que a exigida pela skill. |
| `cli/` | FAIL | Interface e módulos comuns são bons, mas os erros por registro, o status incoerente e a desconexão pós-commit violam gates críticos. |
| `tests/` | FAIL PARCIAL | A suíte própria declarou 33/33 e mutação 9/9, mas a suíte independente encontrou 5 falhas; houve correlação autor-teste. |
| `fixtures/` | PASS PARCIAL | Cobrem estado e write esperado, mas não provaram todas as formas oficiais/adversariais do retorno. |
| `pyproject.toml` | PASS | Instalação e comando público funcionam em ambiente limpo. |
| `traceability.yaml` | FAIL | A bijeção dos marcadores declarados passa, mas decisões materiais sem marcador permanecem órfãs; cobertura semântica não é 100%. |
| `MANIFEST.sha256` | PASS | Integridade foi verificada externamente. |
| `EXECUCAO.md` | FAIL | O conteúdo está presente, mas o status deveria ser `BUILD_BLOCKED`, não `BUILD_CANDIDATE`. |

## Funcionamento produzido

O fluxo real da candidata é, em ordem:

1. validar a entrada e criar a identidade da execução;
2. pesquisar e resolver o cliente;
3. comparar os identificadores e os dados do cliente;
4. pesquisar e resolver cada produto;
5. comparar os dados dos produtos;
6. montar o pedido e forçar neutralizações documentadas;
7. gerar a prévia e confirmar uma única vez;
8. persistir a intenção e `send_started` antes do envio;
9. incluir o pedido;
10. interpretar o retorno;
11. reler o pedido e os recursos relacionados;
12. validar pós-condições e emitir um envelope JSON.

O desenho é adequado. As falhas estão nos branches de retorno e recuperação, não na
ordem nominal do happy path.

## Gate externo adotado

O status de build deixa de ser uma opinião do executor:

```text
BUILD_APPROVED = todos_os_requisitos_bloqueantes
                 AND suíte_independente_100%
                 AND auditoria_semântica_sem_bloqueador
                 AND manifesto_e_custódia_válidos
```

Qualquer parcela falsa produz `BUILD_BLOCKED`, preserva a evidência e abre um gap com
dono provisório: skill, executor, suíte, fonte ou infraestrutura.
