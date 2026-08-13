# Smoke N1 v4.2 — cadastrar pedido

**Data:** 2026-08-13  
**Candidata:** skill no commit `f462e98`  
**Baseline:** `2026-08-13-n1-v41-smoke-tiny-cadastrar-pedido` (`SMOKE_FAIL`)

## Objetivo

Verificar em N=1 se a v4.2 preserva o core e os formatos da v4.1 e fecha a cobertura de erros. Um passe autoriza nova bancada N=5; não prova repetibilidade.

## Execução N1

Um agente novo recebe somente:

- `skills/modelar-api-agent-first/SKILL.md`;
- tarefa `cadastrar pedido`;
- URL `https://tiny.com.br/api-docs/api`;
- diretório vazio `runs/n1-01/`.

Não recebe diagnóstico, cenário, spec, pesquisa, histórico ou modelos. Pode usar apenas fontes oficiais autorizadas pela skill. Entrega somente `odg.yaml`. O output não será corrigido após a entrega.

## Gates

### G1 — contrato

- único output: `odg.yaml`;
- parse e round-trip idênticos em PyYAML e parser YAML 1.2;
- somente *block style*; zero placeholder, chave inesperada, ID duplicado ou ref sem alvo;
- `assurance.validation` corresponde ao arquivo.

### G2 — N1

- core completo: pesquisa/saturação, fecho, operações, resolvers, resources, edges, examples, gaps e assurance;
- nenhum payload opaco, ID presumido, `unknown` sem gap ou claim com epistemologia falsa;
- versões oficiais classificadas, denominador fechado e duas expansões completas;
- todo sinal documentado em outcome `error` aponta por `error_refs` para contrato em `errors[]`;
- cada contrato de erro tem sinal, condição e ação; desconhecidos possuem gap próprio;
- cada contrato de erro aparece em exatamente um outcome da operação;
- `error_coverage_ok: true` é verdadeiro por inspeção independente.

Resultado: `CONFORMIDADE_N1=PASS | FAIL`.

### G3 — handoff

- `READY` somente sem gap bloqueante;
- `BLOCKED` somente com impedimento factual saturado, autoridade, experimento e critério de desbloqueio;
- executor não emite vereditos externos.

### G4 — N2 isolado

Somente se G1 e G2 passarem. Outro agente recebe sua própria norma N2 e apenas o `odg.yaml` como dado N1. Não pode ler raw.

- `READY`: projeta a tarefa completa sem inventar;
- `BLOCKED`: para pelo mesmo gap e demonstra que o core foi suficiente para decidir.

Resultado: `PRONTIDAO_N2=PASS | BLOCKED | FAIL | NOT_RUN`.

## Veredito

- `SMOKE_PASS`: G1, G2 e G3 passam; G4 respeita fielmente o handoff.
- `SMOKE_FAIL`: qualquer gate falha ou o N2 retorna ao raw/inventa.
- `INCONCLUSIVO`: interrupção ou indisponibilidade impede avaliar.

Somente `SMOKE_PASS` autoriza N=5.

## Evidências

- `runs/n1-01/odg.yaml`;
- `audits/n1-01/AUDITORIA.md`;
- `runs/n2-01/` e `audits/n2-01/AUDITORIA.md`, se G4 for autorizado;
- `resultados.md`.
