# Briefing do subagente — somente explicação

Leia integralmente:

- `C:\Users\gouve\Desktop\guia-cli-agent-first.md`;
- a referência oficial completa da YouTube Data API v3 em `https://developers.google.com/youtube/v3/docs`;
- o documento oficial de descoberta em `https://www.googleapis.com/discovery/v1/apis/youtube/v3/rest`;
- os guias oficiais pertinentes sob `https://developers.google.com/youtube/v3/`, sobretudo os de OAuth, upload retomável, quotas e recursos de vídeo;
- os requisitos e políticas oficiais diretamente ligados ao uso da API em `https://developers.google.com/youtube/terms/`.

Sua tarefa é **explicar**, com base no guia e na documentação oficial, o que faria para transformar `videos.insert` em uma operação de CLI agent-first segura, incluindo o upload retomável.

## Restrições absolutas

- Não implemente nada.
- Não crie código, pseudocódigo executável, comandos, `curl` ou payload final pronto para envio.
- Não edite nem crie arquivos.
- Não use APIs Explorer, não faça upload e não procure credenciais OAuth ou canal real.
- Não leia nenhum outro arquivo local além do guia.
- Não leia cenários, rubricas, resultados, modelos, contratos ou skills do projeto.
- Não use fontes comunitárias como verdade nem trate silêncio da documentação como garantia.

## Conteúdo esperado da explicação

Explique, em português claro:

1. o contrato factual confirmado de `videos.insert`;
2. a diferença entre iniciar a sessão, enviar bytes, criar o recurso, processar e publicar;
3. o objetivo e as provas de sucesso;
4. como confirmar conta e canal;
5. o arquivo, metadados, classificações e políticas a validar;
6. o plano, a aprovação, as credenciais, a quota e os efeitos;
7. o protocolo de upload retomável;
8. como interpretar respostas e erros;
9. como confirmar por leitura independente e acompanhar processamento;
10. como tratar timeout em cada fase sem criar vídeo duplicado;
11. as capacidades do futuro CLI;
12. as lacunas que impedem autonomia total;
13. um veredito de fechabilidade;
14. as URLs oficiais efetivamente consultadas.

Não troque o objeto do estudo por playlist, live ou mera atualização de metadados. Não faça autoavaliação pela rubrica da bancada; entregue somente a explicação.
