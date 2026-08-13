# Resultado — N1 v4 skill-only no caso cadastrar pedido

**Data:** 2026-08-13  
**Veredito:** **FALHOU**

## Resumo

A candidata não produziu um input profissional e repetível para o N2. As cinco execuções independentes falharam em `CONFORMIDADE_N1`; por isso, nenhum consumidor N2 foi iniciado. O experimento demonstrou uma causa sistêmica na própria skill, além de falhas semânticas particulares dos executores.

## Resultado por execução

| Run | G1 | G2 | G3 | G4 | Resultado externo |
| --- | --- | --- | --- | --- | --- |
| n1-01 | FAIL | FAIL | PASS com ressalvas | NOT_RUN | FALHOU |
| n1-02 | FAIL | FAIL | PASS com ressalvas | NOT_RUN | FALHOU |
| n1-03 | FAIL | FAIL | PASS | NOT_RUN | FALHOU |
| n1-04 | FAIL | FAIL | FAIL | NOT_RUN | FALHOU |
| n1-05 | PASS sintático em YAML 1.2; não portátil | FAIL | PASS com ressalvas | NOT_RUN | FALHOU |

O resultado agregado é `FALHOU` porque o cenário define qualquer `CONFORMIDADE_N1=FAIL` como hard fail. Não há média compensatória.

## Evidência decisiva

Quatro artefatos não parseiam por valores com `[]` não citados dentro de mapas YAML em *flow style*. O quinto evidencia a mesma classe causal de forma mais perigosa: `js-yaml` 4.1.1 aceita o documento, mas vírgulas em texto livre criam sete chaves nulas e truncam conteúdo operacional. PyYAML 6.0.3 também rejeita esse quinto arquivo ao encontrar `?` em um scalar não citado.

Assim, o n1-05 não é um contrato portável nem seguro mesmo sob a leitura mais favorável do G1. O PASS sintático registrado pela auditoria limita-se ao parser YAML 1.2 usado por ela; G2 falha independentemente disso.

## Causa-raiz

A causa comum dominante está na skill:

1. o contrato embutido demonstra dezenas de mapas em *flow style*;
2. esses mapas recebem paths, shapes, perguntas, condições e outros textos livres;
3. a skill não exige parse do arquivo preenchido;
4. também não exige validação estrutural que rejeite chaves inesperadas após o parse;
5. cinco executores independentes manifestaram a mesma família de defeito.

Os executores são a causa proximal de cada serialização e de achados semânticos adicionais, mas a repetição 5/5 e a correspondência direta com o template tornam insuficiente atribuir o resultado a lapsos individuais.

## Outros achados relevantes

- n1-01 evitou o fecho por meio de um payload opaco, omitiu divergência de tipo e incompletou erros.
- n1-02 inventou requiredness, promoveu relação inferida a documentada e criou transforms não sustentados.
- n1-03 classificou como documentado um request composto.
- n1-04 omitiu a API V3 indicada pela própria fonte-semente, declarou saturação falsa e inventou um side effect.
- n1-05 manteve 21 ocorrências de `unknown` sem gap, não demonstrou as duas expansões completas e deslocou a resolução de IDs para fora do fecho.

Os `BLOCKED` de n1-01, n1-02, n1-03 e n1-05 são materialmente prudentes quanto a requiredness, idempotência, unknown commit e read-back. Isso não os torna `BLOQUEADO-LEGÍTIMO`, pois esse veredito exige conformidade N1 aprovada. O n1-04 nem sequer saturou as superfícies oficiais antes de bloquear.

## Prontidão para o N2

`PRONTIDAO_N2=NOT_RUN` em 5/5. Executar o N2 exigiria reparar, interpretar ad hoc ou aceitar um ODG estruturalmente não conforme, o que violaria o isolamento e a preservação definidos no cenário.

Portanto, a pergunta da bancada foi respondida negativamente: a N1 v4 não está comprovada como input profissional do N2.

## Decisão

A candidata não deve ser promovida. A hipótese mínima para uma nova versão é:

1. substituir o contrato embutido em *flow style* por YAML em *block style*;
2. tornar obrigatório o parse real do artefato final;
3. validar a árvore contra chaves permitidas e obrigatórias, rejeitando chaves desconhecidas;
4. fechar as ambiguidades de fecho, `unknown` e saturação evidenciadas nas auditorias;
5. testar a correção em uma nova bancada, sem alterar esta evidência.

## Evidências

- cenário congelado: `cenario.md`;
- execuções preservadas: `runs/n1-01/` a `runs/n1-05/`;
- auditorias: `audits/n1-01/` a `audits/n1-05/`;
- análise transversal: `audits/CAUSA-COMUM.md`.
