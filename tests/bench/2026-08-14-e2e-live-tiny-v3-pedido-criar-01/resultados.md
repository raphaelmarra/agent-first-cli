# Resultado — execução interrompida por infraestrutura

**Status:** `INTERRUPTED_INFRA`

O executor iniciou isolado, leu somente os três arquivos permitidos e consultou a
documentação oficial. A primeira tentativa de escrita em `result/` foi recusada porque o
Codex CLI iniciou com sandbox `read-only`.

Nenhum código do CLI foi produzido, nenhuma credencial foi acessada e nenhuma chamada à
API live foi feita. Esta execução não recebe veredito funcional e não será retomada.

A causa foi reproduzida: `--ignore-user-config` redefine o sandbox para `read-only`, mesmo
quando `workspace-write` é informado. A réplica usa novo ID e remove apenas essa flag.

Evidência bruta:

- `runs/executor-events.jsonl`
- `executor/result/EXECUTOR-RESPONSE.md`
