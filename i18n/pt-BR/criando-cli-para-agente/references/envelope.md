# Envelope único

Toda saída sai neste formato, seja sucesso, plano ou erro. O LLM lê sempre os mesmos campos.

```json
{
  "ok": true,
  "contrato": "app/1",
  "operacao": "vendas.pedido-criar",
  "classe": "leitura | escrita | plano",
  "dados": {},
  "resolucao": null,
  "plano": null,
  "releitura": null,
  "paginacao": { "limite": 50, "retornados": 50, "tem_mais": true },
  "proximo": "app vendas.listar --input '{\"cursor\":\"<CURSOR>\"}'",
  "avisos": [],
  "erro": null
}
```

Regras:
- `proximo` é sempre um comando que roda, ou `null`. Nunca uma frase vaga.
- Dinheiro: `{ "centavos": 129900, "moeda": "BRL" }`. Data: `"2026-12-04T14:30:00-03:00"`.
- `classe` vem da rota real (método e caminho), não do nome do comando.

## Resolver — 3 estados

```json
"resolucao": {
  "alvo": "cliente",
  "pista": "acme",
  "estado": "varios",
  "estrategias": [
    { "etapa": "apelido", "resultado": "nenhum" },
    { "etapa": "nome-exato", "resultado": "nenhum" },
    { "etapa": "parcial", "resultado": "varios", "total": 2 }
  ],
  "candidatos": [
    { "cliente_id": "<ID_A>", "nome": "Acme Indústria Ltda", "sinais": ["nome contém pista", "CNPJ ativo", "pediu nos últimos 90 dias"] },
    { "cliente_id": "<ID_B>", "nome": "Acme Comércio", "sinais": ["nome parecido"] }
  ],
  "recomendacao": "<ID_A> tem histórico recente; confirme com o operador antes de escrever.",
  "perguntas": []
}
```

- `um`: `candidatos` tem 1 item, e `estrategia_vencedora` vem preenchida.
- `nenhum`: `candidatos` vem vazio e `perguntas` traz o que destrava, como "Tem o CNPJ?".
- Uma fachada de escrita com `varios` ou `nenhum` sai com `ok: false`, `erro.code = "resolucao.ambigua"` ou `"resolucao.nenhum"`, e exit 2.

## Plano (escrita sem `--execute`, exit 3)

```json
"plano": {
  "plano_id": "pl_<ID>",
  "efeito": { "metodo": "POST", "rota": "/pedidos", "corpo": {} },
  "antes": null,
  "depois": { "total": { "centavos": 180000, "moeda": "BRL" } },
  "idempotency_key": "vendas.pedido-criar:<hash-da-entrada>",
  "releitura_prevista": "app vendas.pedidos-obter.raw --input '{\"pedido_id\":\"<NOVO_ID>\"}'",
  "reversao": "app vendas.pedidos-cancelar.raw ...",
  "expira_em": "2026-12-04T15:00:00-03:00"
},
"proximo": "app sistema.planos-confirmar --input '{\"plano_id\":\"pl_<ID>\"}' --execute"
```

## Erro

```json
"erro": {
  "code": "api.limite-taxa",
  "classe": "api",
  "mensagem": "A API recusou por excesso de chamadas.",
  "causa": "HTTP 429",
  "retryable": true,
  "esperar_segundos": 30,
  "campo": null,
  "proximo": "app vendas.listar --input '{...}'"
}
```

Catálogo em `contrato/erros.json`:

```json
{
  "uso.campo-invalido": { "exit": 2, "origem": "cli", "retryable": false, "remedio": "Corrija o campo indicado em erro.campo.", "evidencia": "tests/fuzz/campo-invalido.json" },
  "api.limite-taxa":    { "exit": 1, "origem": "api", "retryable": true,  "remedio": "Espere esperar_segundos e repita.", "evidencia": "tests/evidencias/429.json" },
  "escrita.desconhecido": { "exit": 1, "origem": "cli", "retryable": false, "remedio": "NÃO reenvie. Rode a releitura e reconcilie.", "evidencia": "" }
}
```

| Exit | Sentido | O LLM deve |
|---|---|---|
| 0 | ok | seguir `proximo` ou encerrar |
| 1 | falha de execução | ver `retryable`; se `false`, reportar |
| 2 | erro de uso | corrigir a entrada e repetir |
| 3 | plano, nada enviado | mostrar o plano e confirmar |
