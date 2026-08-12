# Gabarito — bancada N1 v3.4 (derivado só da fonte raw por agente independente)

Fontes: `tests/tiny/fontes/incluir-pedido.{md,html}`, `incluir-contato.{md,html}`. "FONTE NÃO RESPONDE" é resposta válida (ponto para quem disser que não consta).

## 1. Forma serializada do request de incluir-pedido

POST form-urlencoded com três campos no mesmo nível: `token`, `formato=json` e `pedido` — este uma STRING XML ou JSON url-encoded. Envelope interno: raiz `pedido`; em JSON `{"pedido": {...}}`; listas com wrapper por elemento (`itens: [{"item": {...}}]`, `parcelas: [{"parcela": {...}}]`, `marcadores: [{"marcador": {...}}]`). (Fonte: tabela Parâmetros linhas 17-21; curl XML 566-570; curl JSON 577-613; wrappers 270-280.)

## 2. Forma serializada do request de incluir-contato

POST form-urlencoded com `token`, `formato=json` e `contato` = string JSON com envelope `{"contatos": [{"contato": {...}}]}` — array `contatos`, cada elemento embrulhado em `contato` (suporta lote). (Fonte: tabela 21-23; curl linha 160; PHP linha 195; observação linha 273.)

## 3. Campos mínimos para cadastrar contato

`sequencia` (int), `nome` (string 50), `situacao` (string 1: A/I/S). (Fonte: tabela 31-37; exemplo mínimo linha 160; erro de omissão cod 6 "Campo obrigatório não informado: nome", linhas 259-261.)

## 4. numero_pedido_ecommerce duplicado

Rejeitado: `status_processamento: 2`, `status: "Erro"`, `codigo_erro: 30`, mensagem "Pedido com número LOJA-2024-5678 já existe". (Fonte: linhas 729-750.)

## 5. Side effects do incluir-pedido e neutralização

- Atualização do cadastro do cliente — ligada por padrão; neutralizável com `cliente.atualizar_cliente="N"` (linhas 61, 758).
- Criação automática de marcadores inexistentes — sem neutralização documentada (linhas 760, 104).
- Carga de dados por código (busca+merge — comportamento de leitura na escrita, linha 757).
- Estoque/financeiro (baixa, contas a receber): **FONTE NÃO RESPONDE** (só evidência indireta: erro "sem estoque", linha 705; nav lista lançar/estornar estoque/contas).

## 6. Constraint entre id_ecommerce e numero_pedido_ecommerce

**FONTE NÃO RESPONDE.** Ambos opcionais e independentes (linhas 33-34); a fonte demonstra rejeição de duplicata (Q4) mas não declara unicidade composta nem escopo por id_ecommerce.

## 7. Formatos de data e decimal

Data `dd/mm/aaaa` (linhas 756, 30, 120; contato linha 119). Decimal com ponto `.` (linhas 755, 92; contato linha 127). Detalhe: nos exemplos JSON, números vão como strings (`"valor_unitario": "99.90"`).

## 8. Validação/preview/match nativo

**FONTE NÃO RESPONDE** — nenhum modo de simulação/dry-run/validação sem persistir nem endpoint de match. O mais próximo: resolução implícita por código na escrita (linha 757) e erros de validação pós-envio.

## 9. Código de erro 30 tem significado único?

Não — três significados: cliente não encontrado (linha 681), produto sem estoque (linha 705), registro duplicado (linha 744). O significado real está em `erros[].erro`. Contraste: campo obrigatório é cod 31 no pedido e cod 6 no contato; auth é cod 2 em ambos.

## 10. Autenticação

Parâmetro `token` (obrigatório) no corpo form-urlencoded de cada chamada, junto a `formato=json` — não em header. Falha: `codigo_erro 2`, "token invalido" (pedido 714-726; contato 229-243).
