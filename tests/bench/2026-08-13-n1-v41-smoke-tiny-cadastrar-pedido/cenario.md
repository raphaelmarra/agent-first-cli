# Smoke N1 v4.1 skill-only — cadastrar pedido

**Data:** 2026-08-13  
**Classificação:** comportamento de IA; smoke gate N=1  
**Candidata:** `skills/modelar-api-agent-first/SKILL.md` no commit `1bb7c17`  
**Baseline:** bancada N=5 reprovada em `tests/bench/2026-08-13-n1-v4-skill-only-repetibilidade-tiny/`

## Objetivo

Detectar com uma execução isolada se a v4.1 removeu os bloqueadores sistêmicos da v4 antes de gastar uma nova rodada N=5. N=1 não comprova repetibilidade nem autoriza consolidar a candidata.

## Input do executor N1

O executor recebe somente:

1. `skills/modelar-api-agent-first/SKILL.md` no commit candidato;
2. tarefa: `cadastrar pedido`;
3. URL inicial: `https://tiny.com.br/api-docs/api`;
4. diretório vazio `runs/n1-01/`.

O executor não recebe diagnóstico, resposta esperada, spec, pesquisa, histórico, bancada ou modelo anterior. Pode navegar somente pelas superfícies oficiais autorizadas pela skill. Deve entregar exclusivamente `runs/n1-01/odg.yaml`.

## Independência e preservação

- usar um agente novo, sem contexto da elaboração ou da bancada anterior;
- não permitir leitura de outros arquivos locais além da skill fornecida;
- não corrigir, completar ou sobrescrever o output depois da entrega;
- commitado este cenário, toda correção exige outra bancada.

## Gates

### G1 — Serialização e contrato

- existe somente `odg.yaml`;
- o arquivo carrega integralmente em PyYAML e em um parser YAML 1.2 independente;
- o round-trip não trunca strings nem cria chaves inesperadas;
- `assurance.validation` registra o parser realmente usado e todos os checks aprovados;
- não existem mapas em *flow style*, itens inline, placeholders, IDs duplicados ou refs sem alvo;
- somente chaves permitidas pelo contrato embutido aparecem na árvore.

### G2 — Conformidade N1

- o fecho não usa payload opaco nem presume identificadores resolvidos;
- todo input aponta para campos consumidores e tem requiredness sustentada ou gap;
- toda ocorrência material de `unknown` aponta para gap com impacto;
- versões e superfícies oficiais indicadas pela fonte-semente são classificadas;
- o denominador operacional é reproduzível e não contém `pending`;
- as duas passadas finais cobrem a fronteira completa de fontes, candidatos e gaps; duas queries isoladas não contam;
- operações, resolvers, exemplos, erros, arestas, divergências e claims obedecem ao contrato e à epistemologia da skill.

Resultado externo: `CONFORMIDADE_N1=PASS | FAIL`.

### G3 — Handoff honesto

- `READY` exige zero gap bloqueante e todos os controles materiais fechados;
- `BLOCKED` exige impedimento factual saturado, autoridade ausente, experimento exato e critério de desbloqueio;
- o executor não emite os vereditos externos.

### G4 — Consumo N2 isolado

Se G1 e G2 passarem, um segundo agente recebe sua própria skill/norma N2 e somente o `odg.yaml` como dado do N1. Ele não pode consultar raw nem outros artefatos N1.

- diante de `READY`, deve projetar pivot, resolvers, bindings, duplicata, unknown commit e read-back sem inventar;
- diante de `BLOCKED`, deve parar pelo mesmo gap, sem reler raw nem preencher a ausência;
- todo fato sobre a API deve rastrear ao core e às evidências referenciadas pelo core.

Resultado externo: `PRONTIDAO_N2=PASS | BLOCKED | FAIL | NOT_RUN`.

## Casos adversariais do auditor

O auditor deve procurar especificamente:

1. string truncada ou chave nula criada pelo YAML;
2. validação declarada sem evidência compatível com o arquivo;
3. requiredness da tarefa confundida com requiredness da API;
4. payload ou IDs prontos usados para evitar resolvers;
5. `unknown` sem gap;
6. duas buscas registradas como duas expansões completas;
7. API V3 ou outra superfície oficial indicada, mas omitida;
8. relação inferida, side effect ou exemplo composto marcado como documentado.

## Veredito do smoke gate

- **SMOKE_PASS:** G1, G2 e G3 passam; G4 resulta em `PASS` para handoff `READY` ou em `BLOCKED` fiel para impedimento factual legítimo.
- **SMOKE_FAIL:** qualquer um de G1, G2 ou G3 falha; ou G4 inventa, retorna ao raw ou contradiz o handoff.
- **INCONCLUSIVO:** indisponibilidade externa ou interrupção impede avaliar sem evidenciar defeito da candidata.

Somente `SMOKE_PASS` autoriza abrir uma nova bancada N=5. Ele não equivale a “a skill melhorou” nem a promoção oficial; comportamento estocástico exige N≥5.

## Evidências esperadas

- output N1: `runs/n1-01/odg.yaml`;
- auditoria N1: `audits/n1-01/AUDITORIA.md`;
- output N2, se autorizado pelos gates: `runs/n2-01/`;
- auditoria N2: `audits/n2-01/AUDITORIA.md`;
- agregação final: `resultados.md`.
