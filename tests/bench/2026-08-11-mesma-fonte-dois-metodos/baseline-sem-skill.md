# Incluir Pedido — Olist ERP API v3 (api.tiny.com.br)

Serviço destinado a incluir novos pedidos de venda no sistema.

> Documentação derivada exclusivamente da página oficial do endpoint. Onde a
> fonte remete a tabelas externas não incluídas na página, isso está marcado
> como **[referência externa]**; inconsistências da própria fonte estão em
> "Lacunas e inconsistências" no final.

## Endpoint

```
POST https://api.tiny.com.br/api2/pedido.incluir.php
Content-Type: application/x-www-form-urlencoded
```

O body é **form-urlencoded** (não JSON puro). O pedido é enviado como uma
**string** no campo `pedido`, e deve ser URL-encoded (use `--data-urlencode`
ou equivalente).

## Parâmetros do POST (form fields)

| Parâmetro | Tipo | Ocorrência | Descrição |
|---|---|---|---|
| `token` | string | obrigatório | Chave gerada para identificar sua empresa |
| `formato` | string | obrigatório | Formato do retorno (`json`) |
| `pedido` | xml/json | obrigatório | Dados do pedido em formato XML ou JSON |

## Convenções de formato (valem para todo o payload)

- **Decimais:** separador é ponto (`.`), ex.: `"5.25"`.
- **Datas:** `dd/mm/aaaa`, ex.: `"20/05/2024"`.
- **Em JSON, todos os valores vão como string** — inclusive quantidades,
  valores, ids e inteiros (ver exemplos oficiais: `"quantidade": "2"`,
  `"valor_unitario": "99.90"`).

## Estrutura do campo `pedido`

Elemento raiz: `pedido` (object, obrigatório).

### Dados gerais

| Campo | Tipo | Tam. | Ocorrência | Descrição |
|---|---|---|---|---|
| `data_pedido` | string | 10 | opcional | Data do pedido (dd/mm/aaaa) |
| `data_prevista` | string | 10 | opcional | Data de previsão do pedido |
| `id_lista_preco` | int | - | opcional | Identificador da lista de preços |
| `numero_pedido_ecommerce` | string | 50 | opcional | ID do pedido no e-commerce |
| `id_ecommerce` | int | - | opcional | ID da plataforma e-commerce |
| `ecommerce` | string | 50 | opcional | Plataforma que está enviando o pedido |
| `situacao` | string | 15 | opcional | Situação **[referência externa: tabela de pedidos]**. Exemplo oficial usa `aprovado` |
| `numero_ordem_compra` | string | 10 | opcional | Número de ordem de compra |

### `cliente` (object, obrigatório)

| Campo | Tipo | Tam. | Ocorrência | Descrição |
|---|---|---|---|---|
| `nome` | string | 30 | **obrigatório** | Nome do cliente |
| `codigo` | string | 30 | opcional | Código para pesquisa do cliente (busca registro existente) |
| `nome_fantasia` | string | 60 | opcional | Nome fantasia |
| `tipo_pessoa` | string | 1 | opcional | `F` (Física), `J` (Jurídica), `E` (Estrangeiro) |
| `cpf_cnpj` | string | 18 | opcional | CPF ou CNPJ |
| `ie` | string | 18 | opcional | Inscrição estadual |
| `rg` | string | 10 | opcional | RG |
| `endereco` | string | 50 | opcional | Endereço |
| `numero` | string | 10 | opcional | Número |
| `complemento` | string | 50 | opcional | Complemento |
| `bairro` | string | 30 | opcional | Bairro |
| `cep` | string | 10 | opcional | CEP |
| `cidade` | string | 30 | opcional | Cidade **[referência externa: tabela de municípios]** |
| `uf` | string | 30 | opcional | Unidade Federativa |
| `pais` | string | 50 | opcional | País **[referência externa: tabela de países]** |
| `fone` | string | 40 | opcional | Telefone |
| `email` | string | 50 | opcional | E-mail |
| `atualizar_cliente` | string | 1 | opcional | `S` ou `N` — **padrão `S`** (atualiza o cadastro do cliente com os dados enviados) |
| `cpfConsumidorFinal` | string | 18 | opcional | CPF para consumidor final |

### `endereco_entrega` (object, opcional — só se diferente do endereço do cliente)

| Campo | Tipo | Tam. | Ocorrência | Descrição |
|---|---|---|---|---|
| `tipo_pessoa` | string | 1 | opcional | Tipo de pessoa |
| `cpf_cnpj` | string | 18 | opcional | CPF/CNPJ de entrega |
| `endereco` | string | 50 | opcional | Logradouro |
| `numero` | string | 10 | opcional | Número |
| `complemento` | string | 50 | opcional | Complemento |
| `bairro` | string | 30 | opcional | Bairro |
| `cep` | string | 10 | opcional | CEP |
| `cidade` | string | 30 | opcional | Cidade |
| `uf` | string | 30 | opcional | UF |
| `fone` | string | 40 | opcional | Telefone |
| `nome_destinatario` | string | 60 | opcional | Nome do destinatário |
| `ie` | string | 18 | opcional | Inscrição estadual |

### `itens[]` (list, obrigatório) — cada elemento é `item` (object)

| Campo | Tipo | Tam. | Ocorrência | Descrição |
|---|---|---|---|---|
| `id_produto` | int | - | opcional | ID do produto |
| `codigo` | string | 60 | opcional | Código do produto (busca registro existente) |
| `descricao` | string | 120 | **obrigatório** | Descrição do produto |
| `unidade` | string | 3 | **obrigatório** | Unidade (UN, KG, etc) |
| `quantidade` | decimal | - | **obrigatório** | Quantidade (separador `.`) |
| `valor_unitario` | decimal | - | **obrigatório** | Valor unitário |
| `aliquota_comissao` | decimal | - | opcional | Alíquota de comissão do item |
| `informacao_adicional` | string | - | opcional | Informação adicional |

**Formato da lista em JSON:** cada item vai envelopado —
`"itens": [ { "item": { ... } }, { "item": { ... } } ]`.
**Em XML:** `<itens><item>...</item><item>...</item></itens>`.

### `marcadores[]` (list, opcional) — cada elemento é `marcador` (object)

| Campo | Tipo | Tam. | Ocorrência | Descrição |
|---|---|---|---|---|
| `id` | int | - | opcional | ID de marcador existente |
| `descricao` | string | 50 | opcional | Descrição — **cria o marcador se não existir** |

Mesmo envelope do `itens`: `{"marcadores": [{"marcador": {...}}]}`.

### Informações de pagamento (campos soltos do pedido)

| Campo | Tipo | Tam. | Ocorrência | Descrição |
|---|---|---|---|---|
| `forma_pagamento` | string | 30 | opcional | Código **[referência externa: tabela de formas de pagamento]**. Exemplos oficiais usam `credito`, `dinheiro` |
| `meio_pagamento` | string | 100 | opcional | Descrição do meio (ex.: `Cartão de Crédito Visa`) |

### `parcelas[]` (list, opcional) — cada elemento é `parcela` (object)

| Campo | Tipo | Tam. | Ocorrência | Descrição |
|---|---|---|---|---|
| `dias` | int | 20 | opcional | Dias de vencimento |
| `data` | string | 10 | opcional | Data de vencimento (dd/mm/aaaa) |
| `valor` | decimal | - | opcional | Valor da parcela |
| `obs` | string | 100 | opcional | Observação |
| `destino` | string | 50 | opcional | Destino (ex.: `Caixa`, `Contas a Receber`) |
| `forma_pagamento` | string | 30 | opcional | Forma de pagamento |
| `meio_pagamento` | string | 100 | opcional | Meio de pagamento |

Mesmo envelope: `{"parcelas": [{"parcela": {...}}]}`.

### Transportadora e frete (campos soltos)

| Campo | Tipo | Tam. | Ocorrência | Descrição |
|---|---|---|---|---|
| `nome_transportador` | string | 100 | opcional | Nome da transportadora |
| `frete_por_conta` | string | 1 | opcional | `R` (Remetente) ou `D` (Destinatário) |
| `valor_frete` | decimal | - | opcional | Valor do frete |
| `forma_envio` | string | 30 | opcional | Forma **[referência externa: tabela]**. Exemplo oficial usa `X` |
| `forma_frete` | string | 30 | opcional | Forma cadastrada (ex.: `PAC`) |

### Descontos, despesas, observações, vendedor (campos soltos)

| Campo | Tipo | Tam. | Ocorrência | Descrição |
|---|---|---|---|---|
| `valor_desconto` | decimal | - | opcional | Valor total de desconto |
| `outras_despesas` | decimal | - | opcional | Outras despesas |
| `obs` | string | 100 | opcional | Observação do pedido |
| `obs_internas` | string | 100 | opcional | Observação interna |
| `id_vendedor` | int | - | opcional | ID do vendedor. **Vendedor inexistente gera erro** |
| `nome_vendedor` | string | 50 | opcional | Nome — desconsiderado se `id_vendedor` informado |

### Campos tributários (campos soltos)

| Campo | Tipo | Ocorrência | Descrição |
|---|---|---|---|
| `id_natureza_operacao` | string | opcional | ID da natureza de operação |
| `nome_natureza_operacao` | string | opcional | Nome da natureza |
| `nome_deposito` | string | opcional | Nome do depósito |

### `intermediador` (object, opcional)

| Campo | Tipo | Tam. | Ocorrência | Descrição |
|---|---|---|---|---|
| `nome` | string | 60 | **condicional** | Obrigatório se o elemento estiver presente |
| `cnpj` | string | 18 | **condicional** | Obrigatório se o elemento estiver presente |
| `cnpjPagamento` | string | 18 | opcional | CNPJ da instituição de pagamento |

### `pagamentos_integrados[]` (list, opcional) — cada elemento é `pagamento_integrado` (object)

| Campo | Tipo | Tam. | Ocorrência | Descrição |
|---|---|---|---|---|
| `tipo_pagamento` | int | - | **obrigatório** | Código **[referência externa: tabela NFe]** |
| `valor` | decimal | - | **obrigatório** | Valor do pagamento |
| `cnpj_intermediador` | string | 14 | **obrigatório** | CNPJ intermediador |
| `codigo_autorizacao` | string | - | **obrigatório** | Código de autorização |
| `codigo_bandeira` | int | - | **obrigatório** | Bandeira do cartão |

## Mínimo para uma chamada válida

Obrigatórios no payload: `cliente` (com `cliente.nome`) e `itens[]` (com
`descricao`, `unidade`, `quantidade`, `valor_unitario` por item). Confirmado
pelo exemplo de erro de validação oficial: `"O campo cliente.nome é
obrigatório"` e `"O campo itens é obrigatório"`.

## Retorno

Estrutura raiz: `retorno` (object).

| Campo | Tipo | Ocorrência | Descrição |
|---|---|---|---|
| `status_processamento` | int | obrigatório | **[referência externa: tabela "Status de Processamento"]** — valores observados nos exemplos: `3` (sucesso), `2` (erro de processamento/validação), `1` (erro de autenticação) |
| `status` | string | obrigatório | `"OK"` ou `"Erro"` |
| `codigo_erro` | int | condicional | Código do erro (quando `status = "Erro"`) |
| `erros[]` | list | condicional | Erros de nível global (ex.: autenticação) — elementos `{"erro": "..."}` |
| `registros[]` | list | condicional | Resultados por pedido — elementos `{"registro": {...}}` |

Cada `registros[].registro`:

| Campo | Tipo | Descrição |
|---|---|---|
| `sequencia` | int | Identificador sequencial de cada pedido |
| `status` | string | `"OK"` ou `"Erro"` |
| `codigo_erro` | int | Código do erro do registro |
| `erros[]` | list | Erros do registro — elementos `{"erro": "..."}` |
| `id` | int | **ID do pedido no ERP** (presente em sucesso) |
| `numero` | int | **Número do pedido no ERP** (presente em sucesso) |

### Como interpretar

- `registros` é **sempre uma lista**, mesmo para um único pedido; o resultado
  útil está em `retorno.registros[0].registro`.
- Sucesso = `retorno.status == "OK"` **e** `registro.status == "OK"`; o
  pedido criado é identificado por `registro.id` e `registro.numero`.
- Erros de autenticação aparecem em `retorno.erros[]` (sem `registros`);
  erros de negócio/validação aparecem dentro de cada `registro.erros[]`.

### Códigos de erro observados nos exemplos oficiais

| Código | Situação | Mensagem de exemplo |
|---|---|---|
| 2 | Autenticação (status_processamento 1) | `token invalido` |
| 30 | Erro de negócio | `Cliente com código CLI999 não encontrado`; `Produto PROD-001 sem estoque disponível`; `Pedido com número LOJA-2024-5678 já existe` |
| 31 | Validação (campo obrigatório) | `O campo cliente.nome é obrigatório`; `O campo itens é obrigatório` |

A lista completa de códigos está em uma página "Códigos de Erro"
**[referência externa, não incluída na fonte]**.

## Semântica operacional (Notas Importantes da fonte)

- **Campos de código buscam registros existentes**: ao enviar `cliente.codigo`
  ou `item.codigo`, o sistema localiza o cadastro e **carrega dados
  adicionais do banco** (o pedido não fica limitado aos campos enviados).
- **`atualizar_cliente` padrão é `"S"`**: por padrão, os dados do cliente são
  **atualizados** com o que foi enviado. Envie `"N"` se a intenção for apenas
  referenciar o cliente sem alterar o cadastro.
- **Vendedor inexistente gera erro** (não é criado).
- **Marcadores não encontrados são criados automaticamente** (via `descricao`).
- **Duplicidade**: reenviar um `numero_pedido_ecommerce` já existente retorna
  erro 30 (`Pedido com número X já existe`) — use esse campo como chave de
  idempotência.

## Exemplo de chamada (JSON via form-urlencoded)

```bash
curl -X POST https://api.tiny.com.br/api2/pedido.incluir.php \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "token=SEU_TOKEN" \
  -d "formato=json" \
  --data-urlencode 'pedido={
    "pedido": {
      "numero_pedido_ecommerce": "LOJA-2024-5678",
      "data_pedido": "20/05/2024",
      "situacao": "aprovado",
      "cliente": {
        "nome": "João da Silva",
        "cpf_cnpj": "123.456.789-00",
        "email": "joao@email.com",
        "endereco": "Rua Exemplo",
        "numero": "100",
        "bairro": "Centro",
        "cidade": "São Paulo",
        "uf": "SP",
        "cep": "01310-100"
      },
      "itens": [
        { "item": {
            "codigo": "PROD-001",
            "descricao": "Produto Exemplo",
            "unidade": "UN",
            "quantidade": "2",
            "valor_unitario": "99.90"
        } }
      ],
      "valor_frete": "25.50"
    }
  }'
```

### Retorno de sucesso

```json
{
  "retorno": {
    "status_processamento": 3,
    "status": "OK",
    "registros": [
      { "registro": { "sequencia": 1, "status": "OK", "id": 789456, "numero": 12345 } }
    ]
  }
}
```

### Retorno de erro (autenticação)

```json
{
  "retorno": {
    "status_processamento": 1,
    "status": "Erro",
    "codigo_erro": 2,
    "erros": [ { "erro": "token invalido" } ]
  }
}
```

## Lacunas e inconsistências da fonte

- **`telefone` vs `fone`**: a tabela de campos do cliente define `fone`
  (string 40), mas o exemplo simplificado oficial usa `telefone`. O exemplo
  completo usa `fone`. Tratar `fone` como o nome correto (é o da tabela e do
  exemplo completo).
- **Valores de `status_processamento`** (1/2/3) foram inferidos dos exemplos
  de retorno; a tabela "Status de Processamento" completa não está na página.
- **Tabelas referenciadas mas não incluídas na fonte**: situações de pedido,
  municípios, países, formas de pagamento, formas de envio, tipo_pagamento
  (tabela NFe), bandeiras de cartão e códigos de erro. Os valores válidos
  precisam ser obtidos nessas tabelas antes de operar com esses campos.
- **Tipagem solta nos exemplos**: no retorno de erro, `sequencia` e
  `codigo_erro` aparecem como strings (`"1"`, `"31"`) e no sucesso como
  números — não depender do tipo JSON ao fazer parse.
