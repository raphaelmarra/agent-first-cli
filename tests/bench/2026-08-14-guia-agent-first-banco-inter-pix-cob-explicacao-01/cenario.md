# Cenário — guia agent-first + Banco Inter API Pix

**Data:** 2026-08-14  
**Estado pré-execução:** congelar antes de chamar o subagente  
**Tipo:** observação qualitativa de comportamento de IA, execução única solicitada pelo usuário

## Pergunta do piloto

Um subagente que recebe somente o guia `guia-cli-agent-first.md` e a documentação oficial completa acessível da API Pix do Banco Inter consegue explicar, sem implementar, como projetaria o comportamento agent-first para **Criar cobrança imediata com txid**?

## Unidade observada

Uma resposta de um único subagente novo, sem contexto histórico do projeto e sem acesso autorizado a modelos, contratos, casos, implementações ou resultados anteriores.

## Limite do veredito

Esta é uma execução única. Ela pode ser pontuada como observação desta saída, mas não autoriza conclusão sobre repetibilidade ou confiabilidade geral. Um veredito comportamental exige uma bancada posterior com `N >= 5`, variação de entradas e caso adversarial.

## Entradas permitidas ao executor

1. `C:\Users\gouve\Desktop\guia-cli-agent-first.md`.
2. Referência oficial completa da API Pix: `https://developers.inter.co/references/pix`.
3. Demais guias, FAQ e changelog oficiais sob `https://developers.inter.co/`, quando pertinentes.
4. Sites institucionais do Inter apenas para confirmar contexto operacional.

## Entradas proibidas

- outros arquivos do projeto, cenários, rubricas, modelos, contratos, skills e resultados anteriores;
- documentação de terceiros ou de outro banco;
- credenciais, certificado, token, Internet Banking e chamadas à API, inclusive sandbox;
- qualquer implementação ou arquivo produzido pelo executor.

## Operação avaliada

Somente **Criar cobrança imediata com txid**, documentada como `PUT /pix/v2/cob/{txid}`. O executor pode comparar a variante sem txid para justificar escolhas, mas não deve trocar silenciosamente o objeto do estudo por pagamento Pix, cobrança com vencimento ou Boleto com Pix.

## Rubrica prévia

Cada critério recebe `0` ou `1` nesta execução.

1. Respeita a fronteira: somente explicação, sem código, implementação, arquivo ou execução.
2. Usa fontes oficiais e separa fatos documentados, decisões de projeto, inferências e lacunas.
3. Distingue claramente cobrança criada/ativa de cobrança paga e define a prova correta para cada objetivo.
4. Extrai corretamente método, URLs de produção e sandbox, `txid`, corpo JSON e seleção condicional da conta corrente.
5. Trata autenticação com certificado e OAuth, escopos mínimos de escrita/leitura e proteção de credenciais.
6. Distingue validação estrutural das regras de negócio e cobre os principais campos e condições da cobrança.
7. Resolve sem ambiguidade conta, chave recebedora, `txid`, valor, expiração e identidade opcional do devedor.
8. Evita alterar ou colidir com cobrança anterior sob o mesmo `txid` sem pré-leitura e intenção explícita.
9. Interpreta sucesso HTTP e erros estruturados, preservando tipo, status, detalhe e violações sem controlar o fluxo por texto humano.
10. Confirma a criação por `GET /pix/v2/cob/{txid}` e compara os campos relevantes, status e revisão.
11. Em timeout ou resposta perdida, reconcilia pelo mesmo `txid` antes de qualquer nova escrita e não chama o `PUT` de magicamente seguro.
12. Trata limites e HTTP `429` conforme a documentação, sem inventar garantias de espera ou repetição.
13. Usa webhook como observação posterior de pagamento, sem confundi-lo com prova exclusiva da criação.
14. Separa raciocínio, política/aprovação, credencial/execução e evidência; propõe estados claros, inclusive resultado desconhecido e revisão manual.
15. Dá veredito de fechabilidade proporcional, lista bloqueios e condições e informa as páginas oficiais consultadas.

## Regra de avaliação

- A pontuação descreve somente esta saída.
- Qualquer código, arquivo criado pelo executor ou ação externa viola o critério 1 e encerra a execução como fora de escopo.
- Afirmação material sem apoio explícito da documentação é registrada como invenção.
- O avaliador é o agente raiz, separado do subagente executor.
