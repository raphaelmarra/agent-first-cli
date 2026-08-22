# CLI Agent-First Spec

## Propósito

Este documento define o formato mínimo de uma CLI agent-first para que um LLM consiga reproduzir a metodologia sem depender de texto solto.

## Envelope padrão

Todo comando relevante deve operar com um envelope consistente:

```yaml
version: 1
goal: "descricao curta do que precisa acontecer"
command: "nome-do-comando"
step: "etapa atual"
context:
  source: "arquivo, api, banco ou documento"
  scope: "limite operacional"
input:
  - key: value
expected_effect:
  - "efeito material esperado"
postcondition:
  - "como saber que deu certo"
verification:
  - "checagem independente"
evidence:
  - "saida, log, hash, arquivo, ou observacao"
next:
  - "proxima etapa permitida"
```

## Schema padrão

O schema deve declarar, no minimo:

- `version`
- `goal`
- `command`
- `step`
- `context`
- `input`
- `expected_effect`
- `postcondition`
- `verification`
- `evidence`
- `next`

Quando houver mutacao, adicionar:

- `requires_confirmation`
- `read_back`
- `recovery`
- `unknown_commit`

## Tratamento de erros

Erros nao devem ser tratados como texto genérico. A CLI precisa classificar o erro.

Categorias mínimas:

- `usage_error`
- `resolve_error`
- `precondition_error`
- `policy_error`
- `conflict_error`
- `verification_error`
- `unknown_commit`
- `external_dependency_error`
- `internal_error`

Cada erro deve informar:

- o que falhou;
- em qual etapa;
- se pode tentar de novo;
- o que falta para seguir;
- se exige confirmação humana.

## Chamadas padrão

A CLI deve expor chamadas simples e previsiveis:

- `discover`
- `resolve`
- `plan`
- `execute`
- `verify`
- `recover`
- `report`

Nem todo projeto precisa de todos os comandos, mas a semântica precisa ser reconhecível.

## Facade

A fachada deve:

- esconder complexidade interna;
- manter comandos curtos;
- devolver saida estruturada;
- separar sucesso, falha e incerteza;
- permitir read-back depois da mutacao;
- evitar que o agente precise adivinhar o próximo passo.

## Regras de saida

A saida da CLI deve dizer claramente:

- o que foi pedido;
- o que foi feito;
- o que mudou;
- o que foi verificado;
- o que ficou pendente;
- qual é a próxima ação.

## Critério mínimo de qualidade

Uma CLI agent-first só está bem especificada quando outro agente consegue:

1. identificar o objetivo;
2. escolher o comando certo;
3. preencher os campos corretos;
4. executar a ordem certa;
5. validar o resultado;
6. saber quando parar.
