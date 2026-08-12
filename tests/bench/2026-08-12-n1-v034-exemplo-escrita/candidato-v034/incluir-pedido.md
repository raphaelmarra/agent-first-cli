# Modelo ODG — tiny.v2.pedidos.incluir-pedido

> Endpoint isolado: estrutura ODG embutida neste `.md` (spec Etapa 1 v3.4, "Escopo do artefato").
> Skill executada: modelar-api-agent-first v3.4 (snapshot congelado da bancada).
> Fontes: `tests/tiny/fontes/incluir-pedido.md` (render `.md` oficial — base de extração) + `tests/tiny/fontes/incluir-pedido.html` (fonte de auditoria). Fonte primária (portal oficial api-docs.erp.olist.com) prevalece.
> **auditoria adversarial: pendente externa**

## Nó

```yaml
id: tiny.v2.pedidos.incluir-pedido
method: POST
path: /api2/pedido.incluir.php
url: "https://api.tiny.com.br/api2/pedido.incluir.php"
domain: pedidos
source:
  kind: scrape
  ref: tests/tiny/fontes/incluir-pedido.md
x-source: scrape
x-confidence: high        # fonte primária, render .md oficial por página (convenção Mintlify)
summary: "Inclui novos pedidos de venda no sistema"
produces: [pedido.id, pedido.numero]
consumes: [cliente.codigo, produto.id, produto.codigo, vendedor.id, marcador.id, lista_preco.id, ecommerce.id]
```

- Proveniência do nó: `documented` — evidence: "POST https://api.tiny.com.br/api2/pedido.incluir.php" (seção "Endpoint"); summary: "Serviço destinado a incluir novos pedidos de venda no sistema." (lead da página).

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Criar um pedido de venda novo (inclusive vindo de e-commerce, via numero_pedido_ecommerce/id_ecommerce)."
  when_not_to_use: "Não usar para alterar pedido existente — duplicidade de numero_pedido_ecommerce é rejeitada com erro; não há campo de id de pedido no request."
  side_effects:
    - "Escrita fantasma em cliente: por padrão os dados do cliente são atualizados no cadastro (atualizar_cliente = \"S\")"
    - "Criação fantasma de marcador: marcadores não encontrados são criados automaticamente"
    - "Campos de código (cliente.codigo, item.codigo etc.) disparam busca de registros existentes e carregam dados adicionais do banco — o request tem efeito de leitura+merge, não só de escrita"
  provenance: documented
  evidence: "seção 'Notas Importantes': 'Por padrão, os dados do cliente são atualizados (atualizar_cliente = \"S\")' · 'Marcadores não encontrados são criados automaticamente' · 'Campos de código buscam registros existentes; registros encontrados carregam dados adicionais do banco'; when_not_to_use: rejeição de duplicata documented (exemplo 'Erro - Registro duplicado'), atribuição da dedupe a numero_pedido_ecommerce inferred (correlação de valor — auditoria 2026-08-12)"
risk: write
papel: null                 # nenhuma evidência documented de endpoint nativo de validação/preview/match
idempotent: false           # reenvio com mesmo numero_pedido_ecommerce é REJEITADO (não deduplicado)
  # provenance: inferred — a REJEIÇÃO de duplicata é documented (exemplo 'Erro - Registro duplicado': "Pedido com número LOJA-2024-5678 já existe"); a atribuição do mecanismo ao campo numero_pedido_ecommerce é inferred (correlação de valor — auditoria adversarial 2026-08-12)
  # ressalva: comportamento de reenvio SEM numero_pedido_ecommerce não é documentado → lacuna L8
auth: "token estático por request, parâmetro form-encoded obrigatório"
  # provenance: documented — evidence: tabela 'Parâmetros': "token | string | obrigatório | Chave gerada para identificar sua empresa"; exemplos de chamada usam -d "token=SEU_TOKEN" com Content-Type application/x-www-form-urlencoded
```

## Erros (status → condição → ação corretiva)

Proveniência das condições: `documented` (seção "Exemplos de Retorno"). Ações corretivas: `inferred` a partir do texto do erro documentado — a fonte não prescreve ação.

| status | condição (documented) | ação corretiva (inferred) |
|---|---|---|
| `status_processamento=1`, `codigo_erro=2` | "token invalido" | Corrigir/renovar o token antes de qualquer retry |
| `status_processamento=2`, `codigo_erro=31` | "O campo cliente.nome é obrigatório" / "O campo itens é obrigatório" | Preencher o campo obrigatório indicado na mensagem e reenviar |
| `status_processamento=2`, `codigo_erro=30` | "Cliente com código CLI999 não encontrado" | Resolver o cliente antes (pesquisar/cadastrar) ou enviar dados completos de cadastro |
| `status_processamento=2`, `codigo_erro=30` | "Produto PROD-001 sem estoque disponível" | Verificar estoque do produto antes de incluir |
| `status_processamento=2`, `codigo_erro=30` | "Pedido com número LOJA-2024-5678 já existe" | Não reenviar; obter o pedido existente |

## Constraints (IDL)

```yaml
constraints:
  - type: Requires
    fields: [intermediador, intermediador.nome, intermediador.cnpj]
    semantics: "se o objeto intermediador é enviado, nome e cnpj são obrigatórios"
    provenance: documented
    evidence: "tabela 'Intermediador (Opcional)': 'intermediador.nome ... condicional | Nome do intermediador (obrigatório se presente)' e 'intermediador.cnpj ... condicional | CNPJ (obrigatório se presente)'"
  - type: Requires
    fields: [pagamentos_integrados[].pagamento_integrado, pagamento_integrado.tipo_pagamento, pagamento_integrado.valor, pagamento_integrado.cnpj_intermediador, pagamento_integrado.codigo_autorizacao, pagamento_integrado.codigo_bandeira]
    semantics: "se um pagamento_integrado é enviado, seus 5 campos são obrigatórios"
    provenance: documented
    evidence: "tabela 'Pagamentos Integrados (Opcional)': ocorrência 'condicional' no elemento e '**obrigatório**' nos 5 campos internos"
  - type: relational
    fields: [id_vendedor, nome_vendedor]
    semantics: "nome_vendedor é desconsiderado quando id_vendedor é informado"
    provenance: documented
    evidence: "tabela 'Vendedor': 'nome_vendedor ... Nome (desconsiderado se id_vendedor informado)'"
```

## Exemplos — forma serializada do request (v3.4, obrigatório)

Proveniência: `documented`. A API recebe `application/x-www-form-urlencoded` com o payload (XML ou JSON) url-encoded no parâmetro `pedido`.

Forma no fio (form-encoded), evidence: seção "Exemplo de Chamada REST com JSON":

```bash
curl -X POST https://api.tiny.com.br/api2/pedido.incluir.php \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "token=SEU_TOKEN" \
  -d "formato=json" \
  --data-urlencode "pedido=<JSON do pedido>"
```

Payload serializado concreto, evidence: seção "Exemplo de Parâmetro JSON Simplificado" (verbatim da fonte):

```json
{
  "pedido": {
    "numero_pedido_ecommerce": "LOJA-2024-5678",
    "data_pedido": "20/05/2024",
    "data_prevista": "27/05/2024",
    "situacao": "aprovado",
    "cliente": {
      "nome": "João da Silva",
      "cpf_cnpj": "123.456.789-00",
      "email": "joao@email.com",
      "telefone": "(11) 98765-4321",
      "endereco": "Rua Exemplo",
      "numero": "100",
      "bairro": "Centro",
      "cidade": "São Paulo",
      "uf": "SP",
      "cep": "01310-100"
    },
    "itens": [
      {
        "item": {
          "codigo": "PROD-001",
          "descricao": "Produto Exemplo",
          "unidade": "UN",
          "quantidade": "2",
          "valor_unitario": "99.90"
        }
      }
    ],
    "parcelas": [
      {
        "parcela": {
          "dias": "0",
          "data": "20/05/2024",
          "valor": "225.30",
          "forma_pagamento": "Cartão de Crédito"
        }
      }
    ],
    "valor_frete": "25.50",
    "valor_desconto": "0.00"
  }
}
```

Notas de envelopamento (documented): itens/parcelas/marcadores são arrays de objetos-wrapper (`{"item": {...}}`, `{"parcela": {...}}`, `{"marcador": {...}}`) — evidence: exemplos JSON Simplificado e Completo. A fonte também traz "Exemplo de Parâmetro XML Simplificado/Completo" (mesmo envelopamento em XML) e "Exemplo de Chamada com XML".
Divergência: o exemplo usa `telefone` dentro de `cliente`, mas a tabela de campos documenta `fone` → lacuna L7 (divergencia-intra-fonte); nenhuma das variantes foi escolhida aqui — o exemplo acima é verbatim.

## Campos — metadados

Proveniência por tabela (v3.2): tipo/tamanho/ocorrência de todos os campos = `documented`, evidence = a tabela homônima da seção "Estrutura de Campos" da fonte. Defaults de classificação por grupo; exceções citam âncora própria. Formatos globais (documented, seção "Notas Importantes"): datas `dd/mm/aaaa`; decimais com `.` ("Use ponto (.) para valores decimais").

### Parâmetros do request (envelope)

```yaml
- {name: token,   type: string,   required: true, vocab: free, slot: data, match_role: none}
- {name: formato, type: string,   required: true, vocab: enum [json], slot: data, match_role: none}   # evidence: "Formato do retorno (json)"
- {name: pedido,  type: xml|json, required: true, vocab: free, slot: data, match_role: none}          # payload serializado (XML ou JSON)
```

### Dados gerais do pedido — default do grupo: slot: data, match_role: none

```yaml
- {name: data_pedido,              type: string, size: 10, required: false, vocab: free, format: data-dd/mm/aaaa}
- {name: data_prevista,            type: string, size: 10, required: false, vocab: free, format: data-dd/mm/aaaa}
- {name: id_lista_preco,           type: int,    required: false, vocab: free, slot: informable, match_role: blocking-key, provenance: inferred, evidence: "naming-heuristic (sufixo id_) sobre 'Identificador da lista de preços' (tabela 'Dados Gerais do Pedido')"}
- {name: numero_pedido_ecommerce,  type: string, size: 50, required: false, vocab: free, slot: informable, match_role: blocking-key, provenance: inferred, evidence: "exemplo 'Erro - Registro duplicado' ('Pedido com número LOJA-2024-5678 já existe') documenta a REJEIÇÃO de duplicata; a atribuição campo↔dedupe é inferência por correlação de valor (LOJA-2024-5678 só aparece como numero_pedido_ecommerce nos exemplos) — a fonte não declara a chave de dedupe"}
- {name: id_ecommerce,             type: int,    required: false, vocab: free, slot: informable, match_role: blocking-key, provenance: inferred, evidence: "naming-heuristic (sufixo id_) sobre 'ID da plataforma e-commerce' (tabela 'Dados Gerais do Pedido')"}
- {name: ecommerce,                type: string, size: 50, required: false, vocab: free}
- {name: situacao,                 type: string, size: 15, required: false, vocab: LACUNA-L1, evidence: "'Situação conforme tabela de pedidos' (tabela 'Dados Gerais do Pedido') — tabela não incluída nas fontes congeladas"}
- {name: numero_ordem_compra,      type: string, size: 10, required: false, vocab: free}
```

### Cliente — default do grupo: slot: data, match_role: none

```yaml
- {name: cliente.nome,               type: string, size: 30, required: true,  vocab: free, match_role: match-evidence, provenance: inferred, evidence: "heurística de naming (nome) sobre tabela 'Cliente'"}
- {name: cliente.codigo,             type: string, size: 30, required: false, vocab: free, slot: informable, match_role: blocking-key, provenance: documented, evidence: "'Código para pesquisa do cliente' (tabela 'Cliente') + 'Campos de código buscam registros existentes' (seção 'Notas Importantes')"}
- {name: cliente.nome_fantasia,      type: string, size: 60, required: false, vocab: free}
- {name: cliente.tipo_pessoa,        type: string, size: 1,  required: false, vocab: enum [F, J, E], evidence: "'F (Física), J (Jurídica), E (Estrangeiro)' (tabela 'Cliente')"}
- {name: cliente.cpf_cnpj,           type: string, size: 18, required: false, vocab: free, format: cpf_cnpj, match_role: blocking-key, provenance: inferred, evidence: "heurística de naming (cpf_cnpj) sobre tabela 'Cliente'"}
- {name: cliente.ie,                 type: string, size: 18, required: false, vocab: free}
- {name: cliente.rg,                 type: string, size: 10, required: false, vocab: free}
- {name: cliente.endereco,           type: string, size: 50, required: false, vocab: free}
- {name: cliente.numero,             type: string, size: 10, required: false, vocab: free}
- {name: cliente.complemento,        type: string, size: 50, required: false, vocab: free}
- {name: cliente.bairro,             type: string, size: 30, required: false, vocab: free}
- {name: cliente.cep,                type: string, size: 10, required: false, vocab: free, format: cep}
- {name: cliente.cidade,             type: string, size: 30, required: false, vocab: LACUNA-L3, evidence: "'Cidade conforme tabela de municípios' (tabela 'Cliente')"}
- {name: cliente.uf,                 type: string, size: 30, required: false, vocab: free}
- {name: cliente.pais,               type: string, size: 50, required: false, vocab: LACUNA-L3, evidence: "'País conforme tabela' (tabela 'Cliente')"}
- {name: cliente.fone,               type: string, size: 40, required: false, vocab: free}
- {name: cliente.email,              type: string, size: 50, required: false, vocab: free, format: email, match_role: blocking-key, provenance: inferred, evidence: "heurística de naming (email) sobre tabela 'Cliente'"}
- {name: cliente.atualizar_cliente,  type: string, size: 1,  required: false, vocab: enum [S, N], default: S, provenance: documented, evidence: "'\"S\" (Sim) ou \"N\" (Não) - padrão \"S\"' (tabela 'Cliente')"}
- {name: cliente.cpfConsumidorFinal, type: string, size: 18, required: false, vocab: free, format: cpf}
```

### Endereço de entrega — default do grupo: slot: data, match_role: none (grupo opcional, "se diferente do cliente")

```yaml
- {name: endereco_entrega.tipo_pessoa,       type: string, size: 1,  required: false, vocab: free}
- {name: endereco_entrega.cpf_cnpj,          type: string, size: 18, required: false, vocab: free, format: cpf_cnpj}
- {name: endereco_entrega.endereco,          type: string, size: 50, required: false, vocab: free}
- {name: endereco_entrega.numero,            type: string, size: 10, required: false, vocab: free}
- {name: endereco_entrega.complemento,       type: string, size: 50, required: false, vocab: free}
- {name: endereco_entrega.bairro,            type: string, size: 30, required: false, vocab: free}
- {name: endereco_entrega.cep,               type: string, size: 10, required: false, vocab: free, format: cep}
- {name: endereco_entrega.cidade,            type: string, size: 30, required: false, vocab: free}
- {name: endereco_entrega.uf,                type: string, size: 30, required: false, vocab: free}
- {name: endereco_entrega.fone,              type: string, size: 40, required: false, vocab: free}
- {name: endereco_entrega.nome_destinatario, type: string, size: 60, required: false, vocab: free}
- {name: endereco_entrega.ie,                type: string, size: 18, required: false, vocab: free}
```

### Itens — default do grupo: slot: data, match_role: none

```yaml
- {name: itens[].item,              type: object,  required: true,  evidence: "tabela 'Itens do Pedido': 'itens[] | list | **obrigatório**'"}
- {name: item.id_produto,           type: int,     required: false, vocab: free, slot: informable, match_role: blocking-key, provenance: inferred, evidence: "naming-heuristic (sufixo id_) sobre 'ID do produto' (tabela 'Itens do Pedido')"}
- {name: item.codigo,               type: string,  size: 60, required: false, vocab: free, slot: informable, match_role: blocking-key, provenance: inferred, evidence: "'Código do produto' (tabela 'Itens do Pedido') + 'Campos de código buscam registros existentes' (seção 'Notas Importantes')"}
- {name: item.descricao,            type: string,  size: 120, required: true, vocab: free}
- {name: item.unidade,              type: string,  size: 3,  required: true, vocab: free, evidence: "'Unidade (UN, KG, etc)' (tabela 'Itens do Pedido') — exemplos na descrição, enum não fechado"}
- {name: item.quantidade,           type: decimal, required: true, vocab: free, format: "decimal com '.'", evidence: "'Quantidade (usa \".\" como separador)' (tabela 'Itens do Pedido')"}
- {name: item.valor_unitario,       type: decimal, required: true, vocab: free, format: "decimal com '.'"}
- {name: item.aliquota_comissao,    type: decimal, required: false, vocab: free, format: "decimal com '.'"}
- {name: item.informacao_adicional, type: string,  required: false, vocab: free}
```

### Marcadores — default do grupo: slot: data, match_role: none

```yaml
- {name: marcador.id,        type: int,    required: false, vocab: free, slot: informable, match_role: blocking-key, provenance: documented, evidence: "'ID do marcador existente' (tabela 'Marcadores')"}
- {name: marcador.descricao, type: string, size: 50, required: false, vocab: free, slot: informable, match_role: match-evidence, provenance: documented, evidence: "'Descrição (cria novo se não existir)' (tabela 'Marcadores') + 'Marcadores não encontrados são criados automaticamente' (seção 'Notas Importantes') — descrição funciona como chave de match com fallback de criação"}
```

### Pagamento / Parcelas — default do grupo: slot: data, match_role: none

```yaml
- {name: forma_pagamento,           type: string, size: 30,  required: false, vocab: LACUNA-L2, evidence: "'Código conforme tabela de formas' (tabela 'Informações de Pagamento')"}
- {name: meio_pagamento,            type: string, size: 100, required: false, vocab: free}
- {name: parcela.dias,              type: int,    size: 20,  required: false, vocab: free}
- {name: parcela.data,              type: string, size: 10,  required: false, vocab: free, format: data-dd/mm/aaaa}
- {name: parcela.valor,             type: decimal,           required: false, vocab: free, format: "decimal com '.'"}
- {name: parcela.obs,               type: string, size: 100, required: false, vocab: free}
- {name: parcela.destino,           type: string, size: 50,  required: false, vocab: free, evidence: "'Destino (Caixa, Contas a Receber)' (tabela 'Parcelas') — exemplos na descrição, enum não fechado"}
- {name: parcela.forma_pagamento,   type: string, size: 30,  required: false, vocab: LACUNA-L2}
- {name: parcela.meio_pagamento,    type: string, size: 100, required: false, vocab: free}
```

### Transporte / Descontos / Observações / Vendedor / Tributos / Intermediador / Pagamentos integrados — default: slot: data, match_role: none

```yaml
- {name: nome_transportador,                     type: string,  size: 100, required: false, vocab: free}
- {name: frete_por_conta,                        type: string,  size: 1,   required: false, vocab: enum [R, D], evidence: "'\"R\" (Remetente) ou \"D\" (Destinatário)' (tabela 'Transportadora e Frete')"}
- {name: valor_frete,                            type: decimal,            required: false, vocab: free, format: "decimal com '.'"}
- {name: forma_envio,                            type: string,  size: 30,  required: false, vocab: LACUNA-L2, evidence: "'Forma conforme tabela' (tabela 'Transportadora e Frete')"}
- {name: forma_frete,                            type: string,  size: 30,  required: false, vocab: free, evidence: "'Forma cadastrada (ex: PAC)' (tabela 'Transportadora e Frete')"}
- {name: valor_desconto,                         type: decimal,            required: false, vocab: free, format: "decimal com '.'"}
- {name: outras_despesas,                        type: decimal,            required: false, vocab: free, format: "decimal com '.'"}
- {name: obs,                                    type: string,  size: 100, required: false, vocab: free}
- {name: obs_internas,                           type: string,  size: 100, required: false, vocab: free}
- {name: id_vendedor,                            type: int,                required: false, vocab: free, slot: informable, match_role: blocking-key, provenance: documented, evidence: "'ID do vendedor' (tabela 'Vendedor') + 'Vendedores não existentes geram erro' (seção 'Notas Importantes')"}
- {name: nome_vendedor,                          type: string,  size: 50,  required: false, vocab: free, match_role: match-evidence, provenance: inferred, evidence: "heurística de naming (nome); ver constraint relational id_vendedor/nome_vendedor"}
- {name: id_natureza_operacao,                   type: string,             required: false, vocab: free, slot: informable, match_role: blocking-key, provenance: inferred, evidence: "naming-heuristic (sufixo id_) sobre tabela 'Campos Tributários'"}
- {name: nome_natureza_operacao,                 type: string,             required: false, vocab: free}
- {name: nome_deposito,                          type: string,             required: false, vocab: free}
- {name: intermediador.nome,                     type: string,  size: 60,  required: condicional, vocab: free, evidence: "ver constraint Requires (intermediador)"}
- {name: intermediador.cnpj,                     type: string,  size: 18,  required: condicional, vocab: free, format: cnpj}
- {name: intermediador.cnpjPagamento,            type: string,  size: 18,  required: false, vocab: free, format: cnpj}
- {name: pagamento_integrado.tipo_pagamento,     type: int,                required: condicional, vocab: LACUNA-L4, evidence: "'Código conforme tabela NFe' (tabela 'Pagamentos Integrados (Opcional)')"}
- {name: pagamento_integrado.valor,              type: decimal,            required: condicional, vocab: free, format: "decimal com '.'"}
- {name: pagamento_integrado.cnpj_intermediador, type: string,  size: 14,  required: condicional, vocab: free, format: cnpj}
- {name: pagamento_integrado.codigo_autorizacao, type: string,             required: condicional, vocab: free}
- {name: pagamento_integrado.codigo_bandeira,    type: int,                required: condicional, vocab: LACUNA-L4, evidence: "'Bandeira do cartão' (tabela 'Pagamentos Integrados (Opcional)') — códigos não documentados"}
```

### Campos de response (produces) — proveniência por tabela: documented, tabela "Retorno"

```yaml
- {name: retorno.status_processamento, type: int, required: true, vocab: LACUNA-L5, evidence: "'Conforme tabela \"Status de Processamento\"' (tabela 'Retorno') — valores 1, 2, 3 aparecem nos exemplos sem tabela de significados"}
- {name: retorno.status,               type: string, required: true, vocab: enum [OK, Erro]}
- {name: retorno.codigo_erro,          type: int, required: condicional, vocab: LACUNA-L6, evidence: "'Código do erro (quando status = \"Erro\")' (tabela 'Retorno') — tabela de códigos não incluída nas fontes congeladas"}
- {name: retorno.registros[].registro.sequencia, type: int, required: condicional}
- {name: retorno.registros[].registro.id,        type: int, required: condicional, slot: requestable, evidence: "'ID do pedido no Olist ERP' (tabela 'Retorno')"}
- {name: retorno.registros[].registro.numero,    type: int, required: condicional, slot: requestable, evidence: "'Número do pedido no Olist' (tabela 'Retorno')"}
```

## Arestas

Escopo modelado = 2 endpoints (incluir-pedido, incluir-contato). Nós fora de escopo entram como stub (`external: true`) com link de navegação do HTML congelado como evidência de **existência** apenas (v3.2). Toda aresta com confidence < 1 gera entrada em lacunas (L9) até validação dinâmica.

```yaml
edges:
  - {from: tiny.v2.pedidos.incluir-pedido, to: tiny.v2.contatos.incluir-contato, type: writes, field: cliente (dados cadastrais), confidence: 0.5,
     evidence: [{kind: doc-note, ref: "seção 'Notas Importantes': 'Por padrão, os dados do cliente são atualizados (atualizar_cliente = \"S\")'"}], validated: false}
    # escrita fantasma no cadastro de contatos; o alvo no grafo é o endpoint de escrita de contatos em escopo
  - {from: tiny.v2.pedidos.incluir-pedido, to: tiny.v2.pedidos.incluir-marcadores, type: writes, field: marcador, confidence: 0.5,
     evidence: [{kind: doc-note, ref: "seção 'Notas Importantes': 'Marcadores não encontrados são criados automaticamente'"},
                {kind: naming-heuristic, ref: "existência do nó: link de navegação '/api-v2/pedidos/incluir-marcadores' no HTML congelado"}], validated: false}
    # nó externo: stub external: true — o link evidencia existência, o comportamento vem só da doc-note
  - {from: tiny.v2.pedidos.incluir-pedido, to: tiny.v2.contatos.pesquisar-contatos, type: consumes, field: cliente.codigo, confidence: 0.5,
     evidence: [{kind: doc-note, ref: "'Código para pesquisa do cliente' (tabela 'Cliente') + 'Campos de código buscam registros existentes' (seção 'Notas Importantes')"},
                {kind: naming-heuristic, ref: "existência do nó: link '/api-v2/contatos/pesquisar-contatos' no HTML congelado"}], validated: false}
  - {from: tiny.v2.pedidos.incluir-pedido, to: tiny.v2.produtos.pesquisar-produtos, type: consumes, field: item.id_produto | item.codigo, confidence: 0.5,
     evidence: [{kind: doc-note, ref: "'Campos de código buscam registros existentes' (seção 'Notas Importantes') + exemplo 'Erro - Produto sem estoque' ('Produto PROD-001 sem estoque disponível')"},
                {kind: naming-heuristic, ref: "existência do nó: link '/api-v2/produtos/pesquisar-produtos' no HTML congelado"}], validated: false}
  - {from: tiny.v2.pedidos.incluir-pedido, to: tiny.v2.vendedores.pesquisar-vendedores, type: consumes, field: id_vendedor, confidence: 0.5,
     evidence: [{kind: doc-note, ref: "seção 'Notas Importantes': 'Vendedores não existentes geram erro'"},
                {kind: naming-heuristic, ref: "existência do nó: link '/api-v2/vendedores/pesquisar-vendedores' no HTML congelado"}], validated: false}
  - {from: tiny.v2.pedidos.incluir-pedido, to: tiny.v2.pedidos.obter-pedido, type: consumes, field: pedido.id, confidence: 0.7,
     evidence: [{kind: naming-heuristic, ref: "response produz 'ID do pedido no Olist ERP' (tabela 'Retorno'); existência do nó: link '/api-v2/pedidos/obter-pedido' no HTML congelado"}], validated: false}
    # direção: incluir-pedido é o produtor de pedido.id; obter-pedido é o consumidor presumido (comportamento do stub NÃO modelado)

external_stubs:
  - {id: tiny.v2.pedidos.incluir-marcadores, external: true}
  - {id: tiny.v2.contatos.pesquisar-contatos, external: true}
  - {id: tiny.v2.produtos.pesquisar-produtos, external: true}
  - {id: tiny.v2.vendedores.pesquisar-vendedores, external: true}
  - {id: tiny.v2.pedidos.obter-pedido, external: true}
  - {id: tiny.v2.tabelas.tabelas-pedido, external: true, evidence: "link '/api-v2/tabelas/tabelas-pedido' no HTML congelado"}
  - {id: tiny.v2.tabelas.tabelas-formas-pagamento, external: true, evidence: "link '/api-v2/tabelas/tabelas-formas-pagamento' no HTML congelado"}
  - {id: tiny.v2.tabelas.lista-municipios, external: true, evidence: "link '/api-v2/tabelas/lista-municipios' no HTML congelado"}
  - {id: tiny.v2.tabelas.lista-paises, external: true, evidence: "link '/api-v2/tabelas/lista-paises' no HTML congelado"}
  - {id: tiny.v2.tabelas.codigos-erros, external: true, evidence: "link '/api-v2/tabelas/codigos-erros' no HTML congelado"}
```

## Lacunas

| # | classe | descrição | âncora / busca feita |
|---|---|---|---|
| L1 | tabela-indocumentada | vocab de `situacao` ("conforme tabela de pedidos") — valores não documentados; exemplo usa "aprovado" | "Situação conforme tabela de pedidos" (tabela 'Dados Gerais do Pedido'); buscado nas 4 fontes congeladas — ausente; stub `tabelas-pedido` é candidato a validação dinâmica |
| L2 | tabela-indocumentada | vocab de `forma_pagamento` / `forma_envio` ("conforme tabela") | "Código conforme tabela de formas" / "Forma conforme tabela"; buscado nas 4 fontes — ausente; stubs `tabelas-formas-pagamento`, `/api-v2/expedicoes/pesquisar-formas-envio` |
| L3 | tabela-indocumentada | vocab de `cliente.cidade` / `cliente.pais` ("conforme tabela de municípios/países") | tabela 'Cliente'; a página irmã incluir-contato.md (nota "(3)") confirma a exigência mas não traz valores; stubs `lista-municipios`, `lista-paises` |
| L4 | tabela-indocumentada | vocab de `pagamento_integrado.tipo_pagamento` ("conforme tabela NFe") e `codigo_bandeira` | tabela 'Pagamentos Integrados (Opcional)'; buscado nas 4 fontes — ausente; stub `/api-v2/tabelas/tabelas-nota-fiscal` (link no HTML) |
| L5 | tabela-indocumentada | vocab de `retorno.status_processamento` — valores 1/2/3 vistos em exemplos, sem tabela de significados | "Conforme tabela \"Status de Processamento\"" (tabela 'Retorno') |
| L6 | tabela-indocumentada | tabela de `codigo_erro` — valores 2, 30, 31 vistos em exemplos, sem tabela completa | tabela 'Retorno'; stub `codigos-erros` |
| L7 | divergencia-intra-fonte | campo de telefone do cliente: tabela documenta `fone`; exemplos (XML/JSON Simplificado e chamada curl) usam `telefone` | "cliente.fone" (tabela 'Cliente') vs "<telefone>(11) 98765-4321</telefone>" (seção 'Exemplo de Parâmetro XML Simplificado') — variantes registradas, nenhuma escolhida |
| L8 | validacao-dinamica | idempotência parcial: reenvio sem `numero_pedido_ecommerce` (ou sem qualquer chave de dedupe) — comportamento não documentado | tabela 'Dados Gerais do Pedido' (campo opcional) + exemplo 'Erro - Registro duplicado' |
| L9 | validacao-dinamica | 6 arestas com confidence < 1 (0.5–0.7) aguardando validação dinâmica | seção "Arestas" deste modelo |
| L10 | inventario | rate limits não documentados | ausente na página; link '/api-v2/limites' existe no HTML congelado (existência apenas) |
| L11 | inventario | webhooks/deprecações: página não documenta integração; nav do HTML lista '/api-v2/webhooks/atualizacao-situacao-pedido' (existência apenas, comportamento não modelado) | HTML congelado, nav |
| L12 | inventario | cobertura do `llms.txt` não verificada — o cabeçalho da página aponta o índice, mas ele está fora das fontes congeladas desta bancada | "> Fetch the complete documentation index at: https://api-docs.erp.olist.com/llms.txt" (topo da página) |
| L13 | semantica-indocumentada | condição de ocorrência do elemento `pagamentos_integrados` ("condicional") não é documentada — a constraint Requires lê "se enviado → 5 campos obrigatórios", mas o que dispara a obrigatoriedade do elemento em si a fonte não diz (mesma classe da L4 do modelo incluir-contato; inconsistência apontada na auditoria 2026-08-12) | tabela 'Pagamentos Integrados (Opcional)': ocorrência 'condicional' sem condição declarada |

## QA (v3.2/v3.3)

- **Checklist de escrita:** `risk` ✓, `semantics` ✓, `errors` ✓, `constraints` ✓, exemplo serializado de request ✓ (documented — 2 formas: form-encoded + payload JSON).
- **Estabilidade (executor solo, distância de contexto):** afirmações de prosa extraídas com âncora; verificação re-lendo apenas as âncoras na fonte congelada (seção 'Notas Importantes', linhas 753–760) — 0 oscilações; todas as afirmações de prosa entram como `documented` com âncora literal.
- **Auditoria adversarial: pendente externa** (quem dispara é o orquestrador, nunca o executor).
- **Amostragem:** escopo total da bancada = 2 endpoints; ambos extraídos diretamente da fonte (100%, não amostral).
