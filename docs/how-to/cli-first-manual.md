# Manual executivo do CLI agent-first

## Como usar

Use este manual para sair da ideia e chegar a uma CLI agent-first que outro agente consiga repetir.

## Passo 1: definir o objetivo

Escreva uma frase que diga:

- o que precisa ser entregue;
- para quem;
- com qual limite;
- qual é o resultado esperado.

## Passo 2: fixar a forma final da CLI

Antes de implementar, decida:

- quais comandos existem;
- qual é a entrada de cada comando;
- qual é a saida;
- quais erros existem;
- onde ocorre confirmação humana;
- onde ocorre read-back.

## Passo 3: definir o contrato

Para cada operação, registre:

- pré-condição;
- entrada;
- efeito;
- pós-condição;
- validação;
- falha esperada.

## Passo 4: construir a fachada

A CLI externa deve ser simples.

Regras:

- nome curto;
- subcomandos previsiveis;
- saida estável;
- ajuda clara;
- erro classificado;
- sem ambiguidade de ordem.

## Passo 5: implementar resolução

Se a tarefa depender de ID, fonte, recurso ou entidade:

- defina a fonte canônica;
- defina como localizar;
- defina como validar;
- defina o que fazer se houver empate ou dúvida.

## Passo 6: implementar execução e read-back

Depois de qualquer mutação:

- confirme o efeito;
- leia o estado real;
- compare com o esperado;
- registre a diferença se houver.

## Passo 7: adicionar verificador independente

Crie uma checagem fora do executor para:

- validar schema;
- validar erro;
- validar efeito;
- validar evidência;
- validar parada.

## Passo 8: testar com cenários curtos

Teste primeiro:

- caminho feliz;
- erro de entrada;
- erro de resolução;
- falha de confirmação;
- mutação sem read-back;
- estado desconhecido.

## Passo 9: publicar a versão

Só publique quando:

- a forma da CLI estiver estável;
- os erros estiverem classificados;
- os testes mínimos passarem;
- a evidência estiver guardada;
- o que mudou estiver documentado.

## Checklist final

- o LLM sabe o que fazer;
- o LLM sabe quando parar;
- o LLM sabe como validar;
- o LLM não precisa adivinhar a ordem;
- o executor não se autoaprova.
