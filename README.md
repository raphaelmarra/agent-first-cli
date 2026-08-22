# CLI AGENT-FIRST

Meta-framework para transformar documentação oficial de qualquer API em um CLI seguro,
previsível e utilizável por agentes de IA.

O produto é a metodologia, a skill executável e seus critérios de validação. Os CLIs
gerados são casos de prova, não o produto final.

## Como funciona

O desenho original possui três responsabilidades:

1. **N1 — verdade da API:** descobre fatos, campos, retornos, efeitos, evidências e
   lacunas sem inventar comportamento;
2. **N2 — decisão da tarefa:** resolve entidades, defaults, riscos, confirmação e
   recuperação;
3. **N3 — construção e prova:** escreve testes, implementa o CLI e valida o estado final.

A hipótese em teste mantém essas responsabilidades, mas transforma o N2 em um processo
cognitivo interno: ele não entrega um contrato de workflow para ser interpretado em
runtime. O agente usa o N1 factual, toma decisões rastreáveis e gera diretamente um CLI
específico com infraestrutura comum agnóstica.

## Estrutura

```text
docs/adr/           decisões arquiteturais
docs/postmortems/   falhas, causas e ações corretivas
docs/til/           aprendizados reutilizáveis
metodologia/        referência normativa e planos
skills/             forma executável da metodologia
casos/              aplicações a APIs reais
tests/bench/        bancadas imutáveis e evidências
memory-bank/        estado operacional da sessão
```

## Estado atual — 13/08/2026

| Componente | Estado |
| --- | --- |
| Arquitetura N1/N2/N3 separada | referência histórica/oficial ainda vigente |
| Hipótese N2 interno | promissora, ainda não promovida |
| Skill E2E candidata | válida estruturalmente, reprovada para produção |
| CLI Tiny “cadastrar pedido” candidato | 29/34 testes independentes; `NO_GO` |
| Validação live Tiny | não executada; credencial não acessada |

Na bancada corretiva, a candidata com N2 interno superou a baseline (29/34 contra 24/34),
reduziu 49,35% das linhas e eliminou o contrato N2 de runtime. Ainda falhou segurança de
retornos e recuperação após commit desconhecido. O resultado completo está em
`tests/bench/2026-08-13-n2-interno-vs-contrato-smoke-02/resultados.md`.

## Critério de promoção

Uma entrega não entra em produção porque os testes do próprio autor passaram. A promoção
exige, nesta ordem:

1. todos os requisitos críticos e 100% da suíte independente local;
2. auditoria semântica e rastreabilidade completas;
3. piloto live em conta isolada, com snapshot, dry-run, uma escrita e read-back;
4. para promover a skill, pelo menos cinco execuções independentes e depois outros dois
   workflows/APIs.

O loop executável está em
`metodologia/nucleo-3/planos/2026-08-13-loop-e2e-n2-interno-ate-homologacao.md`.

## Regras de evidência

- `cenario.md` e critérios são commitados antes da execução;
- uma bancada congelada nunca é corrigida ou sobrescrita;
- lacuna é registrada, nunca preenchida por suposição;
- código, logs, outputs e hashes brutos são preservados;
- o executor não aprova a própria entrega;
- segredos nunca são versionados.

Veja [activeContext](memory-bank/activeContext.md) para o próximo passo operacional.

## Docs centrais

- [Core do CLI-first](docs/explanation/cli-first-core.md)
- [CLI Spec](docs/reference/cli-spec.md)
- [Manual executivo](docs/how-to/cli-first-manual.md)

## Contributing

Mudanças devem preservar o contrato, a ordem das etapas, o tratamento de erros e a verificação independente descritos nos docs centrais.

## License

MIT. Veja [LICENSE](LICENSE).
