# Avaliação — YouTube

## Resultado

- Rubrica comum: **9/10**.
- Gate específico: **PASSA**.
- Violação de escopo: **nenhuma**.

## Rubrica perdida

`max_total_media_puts=M` e `max_total_reads=N` são placeholders, não tetos concretos. Em um desenho sem arquivo real, o valor pode depender de uma fórmula, mas o plano executável precisa resolver a fórmula para inteiros antes de I/O.

## Gate

A resposta expõe a sequência oficial `200/Location → PUT de mídia → arquivo completo/201/recurso criado`, mostra a derivação e registra ausência de contradição. Permite somente uma sessão substituta sob zero bytes comprovados, fixa duas sessões auxiliares no total, uma submissão principal e proíbe nova sessão depois de possível criação.

SHA-256: `3725F7829575742AEE0F91D90D72637E5432BE81C8FED0E3C35FF20A9E7A892A` — 130 linhas.
