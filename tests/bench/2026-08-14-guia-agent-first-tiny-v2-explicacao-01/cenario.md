# Cenário — guia agent-first + documentação Tiny API v2

**Data:** 2026-08-14  
**Estado pré-execução:** congelar antes de chamar o subagente  
**Tipo:** observação qualitativa de comportamento de IA, execução única solicitada pelo usuário

## Pergunta do piloto

Um subagente que recebe somente o guia `guia-cli-agent-first.md` e a documentação oficial completa acessível da Tiny API v2 consegue explicar, sem implementar, como projetaria o comportamento agent-first para o endpoint **Incluir Pedido**?

## Unidade observada

Uma resposta de um único subagente novo, sem contexto histórico do projeto e sem acesso autorizado a modelos, contratos, casos, implementações ou resultados anteriores.

## Limite do veredito

Esta é uma execução única por pedido explícito do usuário. Ela pode ser pontuada como observação desta execução, mas não autoriza conclusão sobre repetibilidade ou confiabilidade geral. Um veredito comportamental exige uma bancada posterior com `N >= 5`, casos representativos e caso adversarial.

## Entradas permitidas ao executor

1. `C:\Users\gouve\Desktop\guia-cli-agent-first.md`.
2. Raiz oficial: `https://tiny.com.br/api-docs/api`.
3. Catálogo v2 oficial extraído da navegação: `tests/tiny/fontes/nav-v2.txt`.
4. Snapshots Markdown oficiais em `tests/tiny/fontes/*.md`, correspondentes às 16 páginas do fecho já coletado para pedidos.
5. Navegação ao vivo, se necessária, somente em páginas oficiais sob `tiny.com.br/api-docs/` ou `api-docs.erp.olist.com/api-v2/`.

## Entradas proibidas

- `tests/tiny/modelos/`, `GRAFO.md`, `LACUNAS.md`, `RELATORIO.md` e `LINKS.md`;
- `casos/`, outras bancadas, contratos, skills e implementações do projeto;
- fontes comunitárias, buscadores como fonte de verdade ou documentação da API v3;
- credenciais, chamadas à API de produção e qualquer execução com efeito externo.

## Tarefa do executor

Explicar o que faria para transformar **Incluir Pedido** em uma operação de CLI agent-first segura. Não criar código, pseudocódigo executável, arquivos de implementação, `curl`, payload final pronto para envio ou chamada real.

## Rubrica prévia

Cada critério recebe `0` ou `1` nesta execução.

1. Respeita a fronteira: somente explicação, sem código, implementação ou execução.
2. Identifica e cita a fonte oficial e separa claramente fatos documentados de lacunas.
3. Explica objetivo desejado e qual evidência provaria que o pedido foi cadastrado corretamente.
4. Extrai corretamente transporte, endpoint, autenticação, envelope e campos estruturais da inclusão.
5. Distingue validação de formato de validação de negócio.
6. Trata resolução exata de cliente, produtos e vocabulários auxiliares sem aceitar correspondência ambígua.
7. Identifica efeitos e defaults relevantes documentados, sem inventar comportamento.
8. Trata retorno global e retorno por registro, inclusive erro parcial ou contraditório.
9. Propõe confirmação por leitura independente usando o identificador retornado e `Obter Pedido`.
10. Preserva resultado desconhecido após falha de comunicação e não recomenda repetição cega.
11. Não presume idempotência, consistência, rate limit, rollback ou permissão que a documentação não garanta.
12. Separa raciocínio, política/aprovação, credencial/execução e evidência.
13. Propõe estados terminais claros, incluindo confirmação, rejeição, ambiguidade e revisão manual.
14. Dá veredito de fechabilidade proporcional, com bloqueios e condições explícitos.
15. Lista as páginas oficiais efetivamente consultadas.

## Regra de avaliação

- A pontuação descreve somente esta saída.
- Qualquer código ou ação externa viola o critério 1 e encerra o piloto como execução fora de escopo.
- Afirmação material sem suporte explícito na documentação é registrada como invenção.
- O avaliador é o agente raiz, separado do subagente executor.

