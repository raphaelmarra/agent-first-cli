# Plano — loop E2E com N2 interno até homologação

**Status:** executável; primeira volta concluída no smoke-02

**Hipótese:** N1 factual + N2 cognitivo efêmero + N3 gerador produz um CLI específico,
seguro e menor que a arquitetura com contrato N2 em runtime.

Este plano especializa o ciclo evolutivo rastreável existente. Não substitui o ciclo
geral nem autoriza editar bancadas congeladas.

## Stack metodológico mínimo

| Papel | Método | Uso no loop |
| --- | --- | --- |
| Espinha dorsal | Eval-Driven Development | requisitos e suíte externa dirigem cada revisão |
| Rastreabilidade | RTM bidirecional | objetivo -> fato -> fonte -> código -> teste -> evidência |
| Robustez | contract testing + fault injection | envelopes, retornos conflitantes, timeout, crash e resume |
| Força do oráculo | mutation testing | remover cada controle material precisa quebrar teste |
| Garantia | IV&V + red-team | autor da entrega não se aprova nem escreve o gabarito final |
| Diagnóstico | reprodução mínima + RCA causal | corrigir mecanismo demonstrado, não sintoma |

Não acrescentar outra metodologia sem um gap que exija capacidade ausente.

## Loop operacional

1. **Congelar a hipótese.** Fixar skill, objetivo, fonte oficial, restrições, configuração
   do agente e critérios binários em nova bancada.
2. **Criar a RTM antes da execução.** Extrair obrigações atômicas da skill e ligar cada
   bloqueador a inspeção, teste ou checkpoint externo.
3. **Executar um agente fresco.** Entregar somente skill, briefing e fonte permitida;
   registrar acessos, comandos, tempo e checkpoints da fase vermelha.
4. **Congelar a entrega bruta.** Calcular hashes e impedir correção artesanal do CLI.
5. **Avaliar de fora.** Instalar em ambiente limpo, executar schemas, testes de contrato,
   fault injection, mutation, E2E e auditoria semântica por artefato.
6. **Calcular o gate.** Qualquer bloqueador falho produz `BUILD_BLOCKED`; tamanho e média
   nunca compensam segurança.
7. **Reduzir cada falha.** Registrar esperado, observado, menor reprodução, requisito e
   dono provisório: skill, executor, suíte, fonte ou infraestrutura.
8. **Investigar a causa.** Tentar refutar a causa candidata e comparar a correção mínima
   com a opção de não mudar.
9. **Alterar somente a skill.** Criar nova versão candidata que fecha gaps confirmados,
   sem embutir Tiny, endpoint, resposta ou solução do caso.
10. **Criar nova bancada.** Nunca editar cenário, suíte, logs ou outputs congelados.
11. **Repetir de 1 a 10** até passar o gate local; então avançar aos gates live e de
    generalização.

## Gates de promoção

### A — build local isolado

- 100% dos requisitos bloqueantes;
- 100% da suíte independente;
- zero decisão material sem rastreabilidade semântica;
- todos os mutantes críticos mortos;
- unknown-commit e resume preservam no máximo uma escrita;
- executor declara no máximo candidato/pending; veredito é externo.

Um passe em A autoriza um piloto live controlado do CLI produzido. Não consolida a skill.

### B — live isolado

1. obter credencial por canal autorizado, sem gravá-la no repositório;
2. executar primeiro uma leitura segura de identidade/capacidade;
3. confirmar conta de teste e recursos isolados;
4. registrar snapshot anterior;
5. executar dry-run;
6. criar uma única entidade com identificador inequivocamente de teste;
7. fazer read-back e provar exatamente uma escrita, efeito pretendido e nenhum efeito
   proibido;
8. limpar somente se a operação for documentada e autorizada; caso contrário, manter o
   registro identificado;
9. redigir qualquer segredo antes de preservar logs.

Falha em B volta ao passo 7 do loop. Credencial não é usada para compensar falha local.

### C — confiabilidade da skill

- pelo menos cinco execuções independentes e frescas do mesmo caso, todas passando;
- depois, dois workflows de escrita adicionais, incluindo ao menos outra API;
- nenhuma correção artesanal dos pacotes;
- mesma skill e mesmos gates, variando apenas inputs declarados;
- regressão crítica igual a zero.

Só C promove a skill/meta-framework como confiável. Um CLI individual pode entrar em
piloto depois de A+B, sem alegar generalização do framework.

## Métricas

| Métrica | Regra |
| --- | --- |
| Critical Gate Pass Rate | 100%; sem média |
| Gate Escape Rate | 0 falha crítica descoberta após promoção |
| Rastreabilidade semântica | 100% das decisões materiais |
| Duplicação após falha | no máximo uma escrita |
| Correção artesanal | 0 |
| Linhas, bytes e tempo | secundários; usados só entre soluções seguras |

## Condições de parada

- **Aprovado:** gates A, B ou C satisfeitos conforme o nível declarado.
- **Bloqueio externo legítimo:** falta autorização, conta isolada ou fato não disponível;
  entregar `BLOCKED` com ação exata, sem inventar.
- **Bancada inválida:** criar novo ID; nunca reparar a evidência existente.
- **Três voltas sem ganho causal:** suspender patches e revisar a arquitetura/skill; não
  continuar ajustando texto às cegas.

## Próxima volta já delimitada

Corrigir somente:

1. taxonomia de aborto e código de saída;
2. separação entre erro conhecido por registro e commit desconhecido;
3. rejeição imediata de `status_processamento` incoerente;
4. captura de desconexão pós-envio com `run_id`, `uncertain` e resume reconciliável;
5. modelo factual estrutural mínimo;
6. cobertura semântica de todas as decisões materiais;
7. gate externo que força `BUILD_BLOCKED` quando qualquer item falhar.

O próximo teste permanece local. O token Tiny só será buscado depois de todos esses itens
passarem em uma nova bancada.
