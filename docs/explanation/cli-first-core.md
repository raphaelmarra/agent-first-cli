# Core do CLI agent-first

## O que é

CLI agent-first é uma forma de expor trabalho de agente por meio de uma CLI que nao depende de prompt solto para definir ordem, contrato ou validacao.

CLI-first, aqui, é abreviação de CLI agent-first.

O foco nao é "fazer uma CLI". O foco é criar uma superficie que um LLM consiga seguir, repetir e verificar com o menor grau possivel de improviso.

## Objetivo

O objetivo de um CLI agent-first é permitir que um agente:

1. descubra a informacao certa;
2. resolva ambiguidade com regras declaradas;
3. execute passos em ordem fixa ou declarada;
4. faça read-back do estado quando houver mutacao;
5. registre evidencia e gaps;
6. pare quando faltar autorizacao, dado ou validacao.

## Invariantes

- a interface externa é estável e previsível;
- cada operação tem entrada, saida, erro e efeito declarados;
- identidade material não é inferida por aproximação;
- mutação sem read-back não conta como sucesso;
- o executor não se autoaprova;
- o estado não vive só na conversa ou no histórico do modelo.

## Camadas do sistema

### Facade

A CLI externa é a fachada. Ela apresenta comandos curtos, consistentes e previsiveis.

### Command

Cada subcomando representa uma operação clara. Um comando faz uma coisa principal.

### Resolver

Quando houver dados, IDs, fontes ou regras ambiguas, o resolver diz como encontrar e validar a resposta.

### State Machine

O fluxo precisa ter estados claros. O agente precisa saber em que etapa está e qual transicao é permitida.

### Verifier

Uma camada independente confere o resultado. Sem isso, o LLM apenas narra sucesso.

## O que o LLM precisa ver

- o objetivo;
- o contrato da operação;
- a ordem das etapas;
- as regras de erro;
- o formato da saida;
- o que valida o resultado;
- quando parar;
- o que registrar.

## Regra de decisão

Se uma etapa pode falhar de forma importante, ela precisa ter:

- entrada explicita;
- saida explicita;
- validação explicita;
- fallback explicito;
- evidencia explicita.

## Definição curta

CLI agent-first para agentes é:

`contrato + sequência + resolução + estado + verificação`
