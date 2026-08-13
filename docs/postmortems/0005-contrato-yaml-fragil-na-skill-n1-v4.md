# Postmortem 0005: contrato YAML frágil na skill N1 v4

**Data:** 2026-08-13  
**Severidade:** alta  
**Status:** aberto  
**Projeto:** CLI AGENT-FIRST

## Resumo

A bancada com cinco executores independentes reprovou a candidata N1 v4 em 5/5 execuções antes do consumo pelo N2. Quatro ODGs não parseiam e o quinto, embora aceito por um parser YAML 1.2, perde conteúdo silenciosamente e é rejeitado por outro parser comum. A candidata não pode ser promovida.

## Hipótese / expectativa

Esperávamos que uma skill autocontida, recebendo somente a tarefa `cadastrar pedido` e a URL oficial inicial, produzisse consistentemente um `odg.yaml` profissional e consumível pelo N2 ou um `BLOCKED` conforme, fiel e acionável.

## O que aconteceu de fato

1. O cenário e os critérios foram congelados antes da execução.
2. Cinco agentes novos receberam inputs idênticos e trabalharam em diretórios isolados.
3. Todos entregaram somente `odg.yaml` e declararam `BLOCKED`.
4. Quatro arquivos falharam no parse por `[]` não citado dentro de mapas em *flow style*.
5. O quinto foi aceito por `js-yaml`, mas sete textos com vírgula foram partidos em chaves inesperadas e valores truncados; PyYAML também o rejeitou por outro indicador não citado.
6. As auditorias encontraram, além da serialização, falhas de fecho, epistemologia, erros, exemplos e saturação.
7. Nenhum N2 foi iniciado, porque isso exigiria corrigir ou interpretar ad hoc a evidência N1.

## Causa-raiz

### Cinco porquês

1. Por que o N2 não pôde consumir as entregas? Porque nenhum dos cinco ODGs era simultaneamente carregável, íntegro e conforme.
2. Por que a serialização falhou de modo recorrente? Porque valores reais com indicadores YAML foram inseridos sem aspas em mapas compactos.
3. Por que cinco executores repetiram a mesma família de erro? Porque a skill apresenta o contrato canônico predominantemente em *flow style* e orienta substituir marcadores nesse formato.
4. Por que o erro não foi detectado antes da entrega? Porque o gate final pede confirmação conceitual, mas não exige carregar o arquivo preenchido com um parser nem validar a árvore resultante.
5. Por que a revisão anterior não capturou isso? Porque validamos o template vazio, cujos placeholders eram sintaticamente seguros, em vez de testar o contrato preenchido com paths, shapes, perguntas e condições reais.

A causa sistêmica primária é a interface fornecida pela skill. Os executores são causas proximais: cada um ainda deveria entregar YAML válido e respeitar as regras semânticas. A recorrência 5/5, contudo, mostra que depender apenas desse cuidado individual não é um controle suficiente.

## Fatores contribuintes

- O contrato embutido mistura compactação visual e schema operacional.
- Não existe validação estrutural estrita para detectar chaves inesperadas após um parse permissivo.
- O teste unitário anterior cobriu o esqueleto, não instâncias representativas preenchidas.
- Algumas regras de fecho, input slots, `unknown` e saturação ainda permitem interpretações divergentes.

## O que foi bem

- O cenário foi commitado antes da execução e toda a evidência permaneceu imutável.
- O desenho N=5 distinguiu uma falha sistêmica de um lapso isolado.
- O isolamento impediu contaminação entre executores.
- Os auditores separaram honestidade do `BLOCKED` de conformidade do artefato.
- O gate impediu que um N2 mascarasse defeitos reparando o input implicitamente.

## O que foi mal

- A skill candidata foi considerada pronta para bancada sem um gate executável de sintaxe e estrutura.
- O contrato demonstrativo induziu uma serialização frágil.
- A validação anterior não incluiu exemplos preenchidos com caracteres adversariais comuns em modelagem de APIs.
- A hipótese de autocontenção foi tratada como suficiente, embora autocontenção não garanta precisão nem consumibilidade.

## Lições aprendidas

- Um artefato máquina-legível precisa de validação máquina-executada; revisão semântica não substitui parse.
- Um parser permissivo não prova integridade: validação estrutural deve rejeitar chaves desconhecidas.
- Templates devem privilegiar formatos robustos para o conteúdo esperado, não apenas concisão visual.
- Em comportamento de agentes, repetição independente é necessária para revelar incentivos ruins presentes na própria instrução.
- Um `BLOCKED` factualmente prudente não compensa um contrato inválido.

## Ações

- [ ] Criar uma nova candidata, sem alterar a v4 testada, usando *block style* no contrato embutido — responsável: projeto — antes da próxima bancada.
- [ ] Incluir na própria skill um gate obrigatório de parse do arquivo final — responsável: projeto — antes da próxima bancada.
- [ ] Incluir validação estrutural estrita de chaves obrigatórias, permitidas e referências — responsável: projeto — antes da próxima bancada.
- [ ] Fechar as ambiguidades de fecho, input slots, `unknown` e saturação apontadas nas cinco auditorias — responsável: projeto — antes da próxima bancada.
- [ ] Criar nova bancada N=5 com exemplos adversariais e consumidor N2 somente após conformidade N1 — responsável: projeto — após a nova candidata.

## Critério de fechamento

Este postmortem fecha somente quando uma nova candidata obtiver `CONFORMIDADE_N1=PASS` em 5/5 execuções independentes e os cinco consumidores N2 puderem ser avaliados sem reparo ou retorno ao raw.
