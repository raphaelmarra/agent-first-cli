# Resultados — A/B skill v3.2 vs. v3.3exp (e2e Tiny v2, 16 endpoints)

**Executado em:** 2026-08-11, conforme `cenario.md` (commitado antes). Braço A = `tests/tiny/` (v3.2, congelado); Braço B = `tests/tiny-b/` (v3.3exp, agente fresco, mesmas fontes congeladas, sem acesso ao braço A).

## Cobertura dos 6 gaps (coração do teste)

| Gap | Resultado em B | Status |
|---|---|---|
| 1 — probe render `.md` oficial | Usado como base de extração por instrução do patch (HTML intacto para auditoria) | ✅ |
| 2 — llms.txt parcial | **Achado mais consequente:** llms.txt é da v3, 0/16 alvos v2 no índice → descartado como superfície, com registro explícito | ✅ |
| 3 — `AtLeastOne` | Aplicado (ex.: critério mínimo de pesquisa; auditor confirmou uso) | ✅ |
| 4 — divergência intra-fonte | **7 registradas** com variantes ancoradas (`situacao` com 4 grafias, `info_adicional` vs `informacao_adicional`, tamanhos incluir↔obter) | ✅ |
| 5 — tabela indocumentada | **3 registradas** como `tabela-indocumentada` + candidatas a validação dinâmica — **mas 1 ilegítima** (ver falha abaixo) | ✅ com ressalva |
| 6 — estabilidade com distância de contexto | ~40 afirmações extraídas primeiro, verificadas depois re-lendo só âncoras via grep — **100% localizáveis, 0 oscilações** | ✅ |

**6/6 patches aplicados por instrução, não improviso.**

## Fidelidade (auditoria adversarial cruzada, mesma amostra de 5 modelos, auditores independentes)

| Braço | Auditadas | Confirmadas | Taxa |
|---|---|---|---|
| A (v3.2) | 154 | 151 | **98,1%** |
| B (v3.3exp) | 191 | 188 | **98,4%** |

B dentro da tolerância (não pior que A − 1 p.p.; na prática, marginalmente melhor). **Zero afirmações inventadas do zero nos dois braços** — as reprovações são adornos (typo de endpoint, contagem 7→8 campos, obrigatoriedade omitida) ou de classificação.

## Cobertura funcional

16/16 modelos + GRAFO + LACUNAS + RELATORIO nos dois braços. Arestas: A=61 vs. B=52 — queda explicada por deduplicação mais rigorosa em B (A expandia pares multi-target); tipos de evidência preservados (13 schema-match nos dois). Stubs externos: 13 nos dois.

## Custo

**INCONCLUSIVO por falta de dado:** o braço A não mediu tokens; B reportou estimativa (~115 min, ~150k in/~95k out) incompatível com o tempo de relógio observado (~35 min, similar a A). Métrica de custo precisa de instrumentação real (tokens do executor), não autorrelato — lição para a próxima bancada.

## Falha mais importante encontrada (input v3.4)

**Extração cross-page incompleta (B):** o vocab de `situacao` (8 valores) estava documentado em `obter-pedido.md`, mas B o declarou `tabela-indocumentada` em 2 modelos — lacuna ilegítima que contaminaria o backlog e dispararia validação dinâmica desnecessária. Idem 8 formas de pagamento não coletadas (só os códigos faltavam). Regra candidata: **antes de declarar lacuna de vocab/tabela, buscar o dado em TODAS as fontes congeladas, não só na página do endpoint.**
Falha simétrica em A: stubs da nav consultados de forma desigual entre modelos (mesma classe de problema: consistência cross-page).

## Veredito

**MELHOROU** — pelos critérios commitados: 6/6 gaps cobertos por instrução + fidelidade dentro da tolerância (98,4% vs. 98,1%) + cobertura funcional mantida. Consequência pre-commitada: **merge da v3.3 na skill estável** e remoção da experimental. A falha cross-page vira input da v3.4 — não bloqueia o merge (afeta A e B igualmente; é gap de ambas).

## Dados brutos

Auditores: agent-38 (braço A), agent-39 (braço B) — relatórios completos no log da sessão. Executor B: agent-37 (relatório em `tests/tiny-b/RELATORIO.md`, incluindo 9 gaps novos candidatos para v3.4+).
