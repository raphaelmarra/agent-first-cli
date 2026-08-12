# Cenário — bancada da skill N2 v0.3 (mesmo briefing da v0.1)

**Pergunta:** a v0.3 (reescrita em óticas: passada 0, auditoria mecânica, estresse, coerência, gate externo + regra de completude de warnings + autonomia em slots de match + saída YAML) mantém o 10,0 da v0.2 e fecha os 2 gaps persistentes?

## Desenho

- **Braço único:** candidato com a skill v0.3 (`skill-v03.md`, cópia do arquivo reescrito).
- **Prompt idêntico ao da bancada v0.1** (mesmo material, mesma tarefa, mesmas proibições com exceção administrativa deste diretório, mesmo formato de retorno).
- **Avaliação:** mesmo avaliador blind (mesma régua de 10 itens) + 2 itens suplementares marcados como novos:
  - **11. Inferência de match/variação/frete do histórico** (slot de match — gap persistente das v0.2)
  - **12. Completude de warnings** (toda lacuna operativa → warning ou justificativa de absorção — regra nova da v0.3; auditoria mediu 52% sem ela)

## Critérios de leitura

- **MELHOROU:** ≥10,0 nos 10 itens originais (manter o teto da v0.2) + item 11 ou 12 fechados.
- **REGRESSÃO:** <10,0 nos originais — investigar se a estrutura de passadas adicionou atrito.
- Saída esperada em YAML (a v0.3 manda contrato em YAML): o avaliador pontua conteúdo, não formato; a forma YAML é verificada separadamente (parse + presença das chaves).

## Pre-mortem

- Skill maior que a v0.2 (óticas + regras novas) — risco de o executor cumprir as passadas e perder profundidade no desenho.
- Saída YAML pode omitir exemplos renderizados que ajudavam a nota — registrar se a forma custar pontos.
- Item 12 mede adesão à regra nova; se falhar, verificar se a regra está localizável na skill (posição da instrução).

## Execução

1. Executor → `candidato-v03/` (contrato YAML + artefatos das passadas).
2. Avaliador blind → `avaliacao/` com grade 1×12 + verificação de forma YAML.
