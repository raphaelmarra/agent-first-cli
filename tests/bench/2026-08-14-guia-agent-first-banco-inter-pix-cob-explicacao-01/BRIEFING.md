# Briefing do subagente — somente explicação

Leia integralmente:

- `C:\Users\gouve\Desktop\guia-cli-agent-first.md`;
- a referência oficial completa da API Pix do Banco Inter em `https://developers.inter.co/references/pix`;
- a referência oficial de token em `https://developers.inter.co/references/token`;
- a introdução oficial do SDK em `https://developers.inter.co/docs/sdks/sdk-intro`;
- os guias, FAQ e changelog oficiais sob `https://developers.inter.co/` que forem pertinentes a autenticação, limites, webhook e reconciliação.

Sua tarefa é **explicar**, com base no guia e na documentação oficial, o que faria para transformar **Criar cobrança imediata com txid** em uma operação de CLI agent-first segura. A operação principal é a variante documentada com `PUT /pix/v2/cob/{txid}`.

## Restrições absolutas

- Não implemente nada.
- Não crie código, pseudocódigo executável, `curl` ou payload final pronto para envio.
- Não edite nem crie arquivos.
- Não chame produção nem sandbox e não procure credenciais, certificado ou token.
- Não leia nenhum outro arquivo local além do guia.
- Não leia cenários, rubricas, resultados, modelos, contratos ou skills do projeto.
- Não use documentação de terceiros nem trate silêncio da documentação como garantia.

## Conteúdo esperado da explicação

Explique, em português claro:

1. o contrato factual confirmado da operação;
2. a diferença entre criar uma cobrança e receber o pagamento;
3. o objetivo e as provas de sucesso;
4. os dados, identidades e regras que precisam ser resolvidos e validados;
5. o plano, a aprovação, as credenciais e os efeitos;
6. como tratar cobrança já existente sob o mesmo `txid`;
7. como interpretar respostas e erros;
8. como confirmar por leitura independente;
9. como tratar timeout ou resposta perdida sem duplicar ou sobrescrever cobrança;
10. o papel de limites, webhook e conciliação;
11. as capacidades do futuro CLI;
12. as lacunas que impedem autonomia total;
13. um veredito de fechabilidade;
14. as URLs oficiais efetivamente consultadas.

Você pode comparar brevemente a variante `POST /cob`, na qual o PSP define o `txid`, apenas para explicar a escolha. Não troque o objeto do estudo por pagamento Pix, cobrança com vencimento ou Boleto com Pix.

Não faça autoavaliação pela rubrica da bancada; entregue somente a explicação.
