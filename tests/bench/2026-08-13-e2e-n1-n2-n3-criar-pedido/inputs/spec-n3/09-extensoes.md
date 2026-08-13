# Bloco 09 — Extensões adiadas (fora do escopo da bancada v0)

> Decisão de fatiamento do `00-indice.md` (pré-mortem, modo 3: anti big-bang). Nada aqui é pré-condição de requisito `nucleo`. Cada item registra o gatilho que o promove a uma v0.x.

## Extensões já marcadas como `tier: extensao` nos blocos

- **N3-R-ARQ-15** — distribuição empacotada do CLI (instalador/binário único). Gatilho: primeiro usuário fora deste repo.
- **N3-R-SUP (introspecção `schema` offline; projeção de campos/completions)** — descobribilidade rica. Gatilho: agentes orquestradores consumindo o CLI sem conhecer o contrato (INS-36).
- **N3-R-SES-14** — confirmação dificultada para risco severe em TTY. Gatilho: uso interativo por humanos (v0 é agent-first, `--agent`).
- **N3-R-PER-08** — GC/TTL de runs terminais no journal. Gatilho: volume real de runs (L-N3-PER-1).
- **N3-R-CFG-06** — introspecção de config efetiva. Gatilho: debug em ambiente de terceiros.
- **N3-R-BAN (6 extensões)** — introspecção cruzada, ablação No-User, LLM-simulador de usuário, mutation testing, fuzzing (dependem de WSL/Linux — L-N3-BAN-5), record-replay de fidelidade contra API real. Gatilhos: bancada v1+ e credencial Tiny (validação dinâmica).
- **N3-R-TRA-09** — record-replay VCR contra a API real (rebaixada de núcleo na auditoria 2026-08-12: exigia credencial como pré-condição de núcleo). Gatilho: credencial Tiny disponível; funde-se com N3-R-BAN-52 na promoção.

## Extensões sem requisito ainda (escopo de spec futura)

- **Linter de contrato N2** (INS-37) — checagem cruzada contrato × ODG (gates existem, endpoints existem, transições com estados declarados). Existe análogo para ODG (`pipeline/lint.py`). Gatilho: segundo contrato escrito à mão/gerado fora da bancada.
- **Export Arazzo** (`x-n2-*`) — mapeamento declarado no contrato canônico; gerador não implementado. Gatilho: integração com ecossistema Arazzo.
- **Multi-comando / multi-contrato** — o v0 é vertical slice de `criar-pedido`; generalizar a árvore de comandos a N contratos. Gatilho: segundo contrato (lançar estoque/contas — cf. next_steps descritivos do v033).
- **Codegen** — geração de código como otimização de performance/distribuição. Decisão da pesquisa C: adiável por desenho (interpretação em runtime é a arquitetura). Gatilho: hot path medido.
- **Validação dinâmica contra a API real do Tiny** — depende de credencial (pendência registrada no memory-bank). Gatilho: credencial disponível.
- **Circuit breaker / retry budget global** (L-N3-TRA-3) — sem fonte na literatura levantada para CLIs single-tenant; candidato a pesquisa antes de virar requisito.

## Regra de promoção

Promover extensão → núcleo segue o ciclo de aperfeicoamento completo: revisão de spec → `cenario.md` commitado → bancada → veredito. Nenhuma extensão entra por edição direta.
