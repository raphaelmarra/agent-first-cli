# activeContext — CLI AGENT-FIRST

**Atualizado:** 2026-08-13 — smoke corretivo do N2 interno executado e reprovado para produção

## Produto

O produto é o meta-framework que transforma documentação oficial de uma API em um CLI
agent-first seguro; CLIs específicos são casos de prova. O desenvolvimento continua
indutivo: executar casos reais, medir, corrigir a metodologia e só então consolidar.

## Hipótese arquitetural vigente

Está em teste uma simplificação dos três núcleos:

1. N1 mantém somente fatos neutros da API, evidências, lacunas e saturação;
2. N2 deixa de ser um entregável/contrato de runtime e vira lowering cognitivo efêmero;
3. N3 escreve testes e gera um CLI específico, com infraestrutura comum agnóstica.

A hipótese ainda não é arquitetura oficial. A skill candidata está em
`tests/bench/2026-08-13-n2-interno-vs-contrato-smoke-01/candidate/SKILL.md`. A skill
oficial em `skills/construir-cli-agent-first-e2e/` não foi substituída.

## Evidência mais recente

A bancada corretiva congelada em `ff29576` está em
`tests/bench/2026-08-13-n2-interno-vs-contrato-smoke-02/`.

| Braço | Resultado independente | Estado |
| --- | ---: | --- |
| Baseline — contrato N2 em runtime | 24/34 | `BASELINE_DEFECT` |
| Candidata — N2 interno | 29/34 | `REFUTA_CANDIDATA` |

A candidata reduziu 28,77% dos bytes e 49,35% das linhas e eliminou o artefato N2 que
dirigia o runtime. Mesmo assim, não está pronta para produção. Gaps críticos:

- erro conhecido por registro vira `uncertain`;
- `status_processamento` incoerente não é rejeitado imediatamente;
- desconexão pós-commit perde o `run_id` e a reconciliação segura;
- taxonomia/código de saída do aborto são incompatíveis;
- modelo factual e rastreabilidade semântica não fecham todos os requisitos;
- executor declarou `BUILD_CANDIDATE` quando deveria declarar `BUILD_BLOCKED`.

Ver `resultados.md` e `AUDITORIA-ACEITE.md` na bancada smoke-02.

## Critério de aceitação

A skill candidata contém aproximadamente 364 obrigações atômicas. O novo gate é externo
e conjuntivo:

```text
aprovado = todos os bloqueadores
           + 100% da suíte independente
           + auditoria semântica sem bloqueador
           + custódia e manifesto válidos
```

Testes próprios, média, tamanho ou relato do executor não compensam falha crítica.

## Próxima ação

Executar o plano
`metodologia/nucleo-3/planos/2026-08-13-loop-e2e-n2-interno-ate-homologacao.md`:

1. criar nova versão da skill corrigindo somente os gaps confirmados;
2. criar nova bancada imutável com RTM pré-execução;
3. usar executor fresco e avaliação independente;
4. repetir localmente até 100% dos gates;
5. só então acessar a credencial Tiny via RAVI e fazer piloto live isolado;
6. após o piloto, executar N>=5 e depois outros dois workflows/APIs para consolidar a skill.

O usuário autorizou buscar o token ativo na VPS se necessário. Ele não foi acessado: a
falha local tornou o uso desnecessário e inseguro neste momento.

## Regras operacionais

- nunca editar uma bancada depois do freeze;
- correção ou réplica sempre recebe novo ID/diretório;
- lacuna se registra, não se inventa;
- critério e suíte vêm antes do executor;
- saída bruta e hashes são preservados;
- veredito é de IV&V externo, nunca do autor do pacote;
- nenhum segredo entra em Git, stdout, fixture, journal ou relatório;
- Markdown de domínio é render e não deve ser editado manualmente.
