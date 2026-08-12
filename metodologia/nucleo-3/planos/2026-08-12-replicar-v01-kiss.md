# Plano KISS — replicar o benchmark N3 v0.1

> **Status:** ativo, aprovado pelo Gouve em 2026-08-12.

## Objetivo

Repetir o benchmark `criar-pedido` do N3 v0.1 com o mesmo conteúdo em executores isolados, preservar cada entrega e só então comparar gaps. Não corrigir candidatos e não construir infraestrutura nova antes de uma necessidade observada.

## Invariante

O benchmark original é o snapshot Git `fffeebcdbdcb49e40edd054b9104a310729ae197`. Nada nele será editado, completado ou reutilizado como diretório de nova execução. Toda réplica nasce em worktree, branch e diretório próprios.

## Pacote idêntico

Cada executor recebe somente:

1. `metodologia/nucleo-3/spec/`;
2. `casos/tiny/odg/odg.yaml`;
3. `tests/tiny/modelos/`;
4. `tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml`;
5. `metodologia/nucleo-2/formato/envelope.schema.json`;
6. a seção `Candidato (executor isolado)` do `cenario.md` original, copiada literalmente como briefing.

Os executores usam o mesmo modelo, esforço e limites. Nenhum lê `cli/`, resultados, relatórios ou réplicas anteriores.

## Sequência

1. Criar `bench/n3-v01-replica-001` em worktree baseado em `fffeebc`.
2. Criar `tests/bench/2026-08-12-n3-v01-cli-tiny-replica-001/` com o briefing literal, referência ao snapshot e hashes dos seis inputs.
3. Commitar o cenário antes da execução.
4. Despachar um executor isolado; saída em `cli/`, como no benchmark original.
5. Preservar e commitar código, testes, relatório e saída bruta sem correção.
6. Rodar a suíte do executor e os gates/cenários já definidos em `verificacao.md`; salvar comando, exit code, stdout e stderr.
7. Registrar o resultado da réplica sem alterar o candidato.
8. Repetir os passos 1–7 em `replica-002`, a partir do mesmo `fffeebc`, com pacote/modelo/limites idênticos.
9. Comparar benchmark original, réplica 001 e réplica 002: gaps recorrentes, exclusivos e comportamento observado.
10. Somente gaps reproduzidos avançam para investigação causal isolada.
11. Só criar versão candidata do N3 se a causa confirmada pertencer ao N3.

## Rastreabilidade mínima

Cada réplica registra apenas:

- commit-base e commit pré-execução;
- prompt literal;
- caminhos e SHA-256 dos inputs;
- modelo, esforço e limites;
- commit da entrega bruta;
- comandos de teste, stdout, stderr e exit codes;
- resultado e gaps observados.

## Proibições

- não tocar no diretório do benchmark original;
- não corrigir a entrega de executor;
- não entregar ao executor testes, rubrica, gaps ou resultados anteriores;
- não criar meta-schema, harness novo ou sistema de manifestos antes de um gap exigir;
- não executar réplicas em paralelo;
- não promover gap autorrelatado sem reprodução.

## Gate de saída

O plano termina com duas réplicas preservadas e uma comparação versionada. Se nenhum gap for recorrente, ampliar para outro workflow em novo benchmark; se houver gap recorrente, iniciar RCA pelo protocolo `metodologia/nucleo-3/ciclo-evolutivo-rastreavel.md`.
