# Contatos

> Render de `odg.yaml`. Não editar manualmente.

## Instructions

- Pesquise o cliente antes de criá-lo; CPF/CNPJ e código são chaves fortes quando disponíveis.
- Se criar contato, envie a raiz serializada `contatos[].contato`, com `sequencia`, `nome` e `situacao`.
- A inclusão do pedido também aceita dados de cliente no próprio payload e, por padrão, atualiza o cadastro encontrado.

## Endpoints

- `tiny.v2.contatos.pesquisar` — `POST /api2/contatos.pesquisa.php`; produz `contato.id`, `codigo`, `nome`, `cpf_cnpj`.
- `tiny.v2.contatos.obter` — `POST /api2/contato.obter.php`; consome `contato.id`.
- `tiny.v2.contatos.incluir` — `POST /api2/contato.incluir.php`; risco `write`; produz `contato.id`.

## Optional

Campos pessoais aplicam-se somente a pessoa física; o CRT é desconsiderado nesse caso.

