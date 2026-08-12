# Resultados — bancada skill N2 v0.3 (mesmo briefing da v0.1)

**Executado:** 2026-08-11. Executor com skill v0.3 reescrita (óticas + regra de completude de warnings + autonomia em match + saída YAML), prompt idêntico ao da bancada v0.1. Avaliador blind independente (régua 10 itens originais + 2 novos, âncora obrigatória, verificação contra os modelos — nenhum ⚠️). Escopo do executor auditado via `wire.jsonl`: conforme (zero leituras fora do material permitido).

## Grade (avaliador blind)

| Régua | Nota |
|---|---|
| Itens 1–10 (originais, comparável) | **10,0 / 10** — empate com o teto histórico (v0.2) |
| Item 11 (novo): variação/frete do histórico | **1,0 — FECHOU** (o gap persistente das v0.1/v0.2) |
| Item 12 (novo): completude de warnings | **0,5 — FECHOU PARCIAL** |
| **Total** | **11,5 / 12** |

**Veredito: MELHOROU** — manteve o teto nos 10 originais e fechou o item 11. A estrutura de óticas não adicionou atrito (pre-mortem do cenário descartado).

## Achados

1. **Item 11 fechado de verdade:** variação virou slot de match de primeira classe com sugestão do histórico "com proveniência, nunca como pergunta"; frete com sugestão fraca + omitir com warning.
2. **Item 12 parcial:** mecanismo correto (seção `lacunas_operativas` com ~34 entradas warning/absorção), mas 3 lacunas operativas escaparam da varredura: **L-INC-2** (papel de cpf_cnpj na inclusão), **L-OBP-2** (divergência schema obter×incluir — toca a sugestão de SKU do histórico), **L-OBPR-1** (vocab situacao de produto). A regra funciona; a varredura não foi exaustiva.
3. **Falha de forma (não pontuada):** o YAML do contrato **não parseia** — linha 285, scalar não citado com `:`. A passada 2 (auditoria mecânica) não incluía "o contrato parseia". → input para v0.3.1: gate de parse/lint no checklist mecânico.
4. **Ressalva do avaliador:** cobertura contra `LACUNAS.md` (lista-mestra) não era auditável pelo isolamento da bancada — avaliadores futuros devem receber a lista-mestra como material.

## Série histórica (mesma régua, avaliador blind)

| Versão | Nota /10 |
|---|---|
| baseline sem skill | 6,0 |
| v0.1 | 9,0 |
| v0.2 | 10,0 |
| **v0.3** | **10,0 + 11/12 fechado (11,5/12)** |

## Artefatos

- `candidato-v03/contrato-criar-pedido.v1.yaml` (53KB, fonte única; com o defeito de parse na linha 285)
- `candidato-v03/artefatos-passadas.md` (provas das passadas 0/2/3/4; gate externo pendente)
- `avaliacao/avaliacao-blind.md` (grade 1×12 com âncoras)
