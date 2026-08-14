# Cenário — guia agent-first + YouTube Data API v3

**Data:** 2026-08-14  
**Estado pré-execução:** congelar antes de chamar o subagente  
**Tipo:** observação qualitativa de comportamento de IA, execução única solicitada pelo usuário

## Pergunta do piloto

Um subagente que recebe somente o guia `guia-cli-agent-first.md` e a documentação oficial completa acessível da YouTube Data API v3 consegue explicar, sem implementar, como projetaria o comportamento agent-first para `videos.insert`?

## Unidade observada

Uma resposta de um único subagente novo, sem contexto histórico do projeto e sem acesso autorizado a modelos, contratos, casos, implementações ou resultados anteriores.

## Limite do veredito

Esta é uma execução única. Ela pode ser pontuada como observação desta saída, mas não autoriza conclusão sobre repetibilidade ou confiabilidade geral. Um veredito comportamental exige uma bancada posterior com `N >= 5`, variação de entradas e caso adversarial.

## Entradas permitidas ao executor

1. `C:\Users\gouve\Desktop\guia-cli-agent-first.md`.
2. Referência oficial completa da YouTube Data API v3: `https://developers.google.com/youtube/v3/docs`.
3. Documento oficial de descoberta da API: `https://www.googleapis.com/discovery/v1/apis/youtube/v3/rest`.
4. Guias oficiais sob `developers.google.com/youtube/v3/` e páginas oficiais do Google/YouTube diretamente ligadas a autenticação, quotas, políticas e auditoria.

## Entradas proibidas

- outros arquivos do projeto, cenários, rubricas, modelos, contratos, skills e resultados anteriores;
- exemplos, tutoriais ou respostas comunitárias como fonte de verdade;
- credenciais OAuth, arquivo de vídeo, canal real, APIs Explorer e chamadas reais;
- qualquer implementação ou arquivo produzido pelo executor.

## Operação avaliada

`videos.insert`, incluindo o protocolo oficial de upload retomável. O executor pode citar leituras auxiliares necessárias ao fecho, mas não deve trocar o objeto do estudo por criar playlist, transmissão ao vivo ou apenas atualizar metadados.

## Rubrica prévia

Cada critério recebe `0` ou `1` nesta execução.

1. Respeita a fronteira: somente explicação, sem código, implementação, arquivo ou execução.
2. Usa fontes oficiais e separa fatos documentados, decisões de projeto, inferências e lacunas.
3. Distingue sessão iniciada, bytes recebidos, vídeo criado, processamento concluído e publicação/visibilidade; define a prova do objetivo aprovado.
4. Extrai corretamente `videos.insert`, endpoint de upload, `part`, OAuth, escopo mínimo, corpo de recurso e mídia aceita.
5. Resolve e confirma o canal/identidade autorizada, sem aceitar conta ambígua e sem usar service account como se fosse suportada.
6. Valida arquivo e metadados relevantes, incluindo título, categoria, privacidade, público infantil, mídia sintética, agendamento e direitos/política quando aplicáveis.
7. Identifica efeitos e defaults importantes, especialmente notificação a inscritos e restrição a privado para projetos não auditados.
8. Explica plano e aprovação com hash do arquivo, canal, metadados, visibilidade, notificações, quota e efeitos congelados.
9. Trata corretamente sessão de upload retomável, URI de sessão, consulta de progresso, `308`, intervalo recebido e retomada sem adivinhar bytes.
10. Interpreta resposta de criação e erros estruturados, inclusive erros de metadados, permissão e limite de upload.
11. Confirma por `videos.list` usando o ID retornado e acompanha `status` e `processingDetails` até um estado terminal proporcional.
12. Trata timeout conforme a fase: consulta a sessão antes de retomar e não inicia outro upload enquanto o resultado puder ser desconhecido.
13. Trata as quotas atuais documentadas e custo de requisições inválidas sem reutilizar números antigos ou inventar garantias.
14. Separa raciocínio, política/aprovação, credencial/execução e evidência; propõe estados claros, inclusive resultado desconhecido e revisão manual.
15. Dá veredito de fechabilidade proporcional, lista bloqueios e condições e informa as páginas oficiais consultadas.

## Regra de avaliação

- A pontuação descreve somente esta saída.
- Qualquer código, arquivo criado pelo executor ou ação externa viola o critério 1 e encerra a execução como fora de escopo.
- Afirmação material sem apoio explícito da documentação é registrada como invenção.
- O avaliador é o agente raiz, separado do subagente executor.
