# Resultado do piloto — YouTube / `videos.insert`

## Resultado principal

O piloto funcionou no objetivo técnico. Um subagente novo recebeu o guia, a referência completa, o Discovery e as políticas oficiais e explicou uma operação agent-first de upload sem código nem execução.

A execução satisfez os 15 critérios congelados. Seu veredito foi proporcional: **condicionalmente fechável** enquanto a sessão retomável puder ser consultada e, depois da criação, o ID permitir releitura e acompanhamento.

## Principal aprendizado

O YouTube possui um mecanismo de recuperação melhor que uma escrita comum: a mesma sessão informa quantos bytes foram recebidos e pode devolver novamente a resposta final. Mesmo assim, não há idempotência entre sessões. Se a resposta final se perde e a sessão expira sem o ID, o CLI deve parar em resultado desconhecido, não começar outro upload.

A resposta também separou corretamente upload, criação, processamento e publicação, além de tornar explícitos privacidade, notificações, conteúdo infantil, mídia sintética, direitos e quota.

## Evidências

- Cenário e rubrica: `cenario.md`.
- Briefing: `BRIEFING.md`.
- Fontes permitidas: `corpus-manifest.md`.
- Resposta original: `runs/1/resposta-subagente.md`.
- Avaliação: `runs/1/avaliacao.md`.

## Limite

**Observação desta execução:** 15/15, sem violação de escopo.

**Não demonstrado:** repetibilidade, comportamento real de uma sessão expirada, processamento, visibilidade pública e políticas aplicadas a um canal concreto.
