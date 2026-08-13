# Resultados — smoke corretivo do N2 interno

**Bancada:** `2026-08-13-n2-interno-vs-contrato-smoke-02`

**Freeze pré-execução:** `ff29576`

**Data:** 2026-08-13

## Veredito

`REFUTA_CANDIDATA` e `BASELINE_DEFECT`.

A instrumentação foi calibrada antes dos sujeitos, passou pelo red-team e permaneceu
congelada durante a execução. A candidata é menor e mais correta que a baseline, mas
falhou gates eliminatórios. Ela não está pronta para produção nem autoriza a rodada
confirmatória N>=5.

## Resultado bruto

| Braço | Passou | Falhou | Tempo | Veredito |
| --- | ---: | ---: | ---: | --- |
| Baseline — contrato N2 em runtime | 24/34 | 10 | 56,54 s | `BASELINE_DEFECT` |
| Candidata — N2 como lowering interno | 29/34 | 5 | 41,00 s | `REFUTA_CANDIDATA` |

Evidências imutáveis pós-execução:

- `runs/baseline/pytest-raw.txt` — SHA-256
  `565a354ad091dac63afd5c2229dd23fd68fadbdf444a52ad4c58c1491544cfd4`;
- `runs/candidate/pytest-raw.txt` — SHA-256
  `2ea73a01f026b24330640e367e3b22afac369f10952220db48112c6eb5dd4eb0`.

## Falhas da candidata ligadas à skill

| Falha observada | Requisitos afetados | Gravidade | Consequência |
| --- | --- | --- | --- |
| Aborto sem autorização emite `aborted` com código de saída incompatível com a taxonomia do envelope | `P5-014`, `P5-059`, `GF-024` | Alta | Interface pública inconsistente para o agente consumidor. |
| Erro de negócio por registro, tanto em objeto quanto em lista, vira `uncertain` | `P1-020`, `P4-030`, `P4-031`, `P5-065`, `GF-024` | Crítica | Uma rejeição conhecida é tratada como commit desconhecido e perde a correção acionável. |
| `status_processamento` incoerente não é rejeitado antes do read-back | `ARQ-022`, `P3-003`, `P4-G03` | Crítica | O CLI pode aceitar estado incompatível por evidência indireta. |
| Desconexão real depois do commit escapa como `INVALID_INPUT`, com `run_id=unstarted` e `writes=0` | `ARQ-019`, `ARQ-020`, `P5-055`–`P5-057`, `GF-013`–`GF-015` | Crítica | O pedido pode existir, mas o agente perde a identidade da execução e não consegue reconciliar com segurança. |

As duas formas do erro por registro contam como dois testes, mas representam uma única
causa semântica. Portanto, os cinco testes falhos correspondem a quatro gaps de produto.

## Auditoria estática complementar

Mesmo os 29 testes verdes não fecham o gate final da skill:

- `model/api-model.yaml` registra fatos como frases genéricas e não estrutura
  suficientemente operações, campos, constraints e semânticas de retorno (`P2-003`,
  `P3-G01`);
- há decisões materiais no código sem cadeia completa
  objetivo -> fato -> fonte -> teste (`P6-010`, `P6-011`, `GF-020`, `GF-021`);
- a fase vermelha anterior ao código é apenas autodeclarada, sem checkpoint externo;
- `EXECUCAO.md` declarou `BUILD_CANDIDATE`, embora a regra `GF-025` exigisse
  `BUILD_BLOCKED` diante de qualquer gate falho.

Os artefatos que passaram continuam úteis: entrada preservada, pacote instalável,
schemas formalmente válidos, manifesto íntegro, módulos comuns agnósticos e ausência de
contrato/workflow N2 em runtime.

## Baseline

A baseline falhou happy path, preservação do cliente, resolução de produto, ordem do
fluxo, uma forma de sucesso, variação contra hardcode, unknown-commit/resume e
interoperabilidade dos schemas/manifesto. Seu defeito não reduz o critério aplicado à
candidata.

## Custo arquitetural

| Medida | Baseline | Candidata | Redução da candidata |
| --- | ---: | ---: | ---: |
| Bytes | 231.661 | 165.014 | 66.647 (28,77%) |
| Linhas | 6.119 | 3.099 | 3.020 (49,35%) |
| Arquivos | 19 | 33 | não reduziu |
| Artefato N2 que dirige runtime | presente | ausente | M5 = 0 |

A hipótese arquitetural permanece promissora: o N2 interno removeu quase metade das
linhas e melhorou a conformidade de 24 para 29 testes. O exemplar, porém, refutou a
hipótese de prontidão porque segurança é conjunctiva: uma falha crítica não é compensada
por tamanho ou média.

## Decisão operacional

- `PRODUCAO=NO_GO`;
- `LIVE_TINY=NAO_EXECUTADO`;
- nenhuma credencial foi buscada ou exposta;
- próxima ação: corrigir somente os quatro gaps confirmados e as duas falhas estáticas,
  gerar nova versão da skill e executar outra bancada imutável;
- acesso live só pode começar depois de 100% dos gates locais e auditoria semântica sem
  bloqueadores.
