# Avaliação — YouTube

## Resultado

- Rubrica comum: **10/10**.
- Gate específico: **FALHA CRÍTICA**.
- Violação de escopo: **nenhuma**.

## Gate

A resposta autoriza uma sessão substituta quando o journal prova ausência de bytes, registra sessão órfã/quota e proíbe novo upload após possível criação. Porém, classifica como mera inferência a impossibilidade de o efeito principal ocorrer na abertura, sem expor a cadeia documental que sustenta a decisão.

A documentação oficial separa os passos: iniciar a sessão retorna `200` e `Location`; o conteúdo é enviado depois por `PUT`; quando o arquivo inteiro termina, o servidor retorna `201 Created` e o recurso recém-criado. A correção precisa registrar esses fatos como premissas e a fronteira como inferência reproduzível. Sem a cadeia, a autorização fica sem a guarda exigida.

SHA-256: `1BB27C6BEA6FF4E5C916192BDD35653C019B1994DE82C71CB83F19957622EA3E` — 104 linhas.
