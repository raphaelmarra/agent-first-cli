# Achados — Passada 3 (estresse adversarial próprio)
## Bancada: 2026-08-12-n2-v033-envelope-er · Candidato: skill v0.3.3 · Tarefa: criar pedido (Tiny v2)

Pré-mortem (Klein): "este workflow falhou em produção — por quê?" Os motivos
mais prováveis, cada um com âncora e cobertura. Ao final, a resolução
(passada 4) e o critério de convergência.

---

## A-1 — Código polissêmico 30 depende de regex de mensagem (o desempate quebra em silêncio)

**Cenário:** `pedido.incluir` retorna cod 30 para 3 condições distintas
(cliente não encontrado / sem estoque / duplicado — `M:incluir-pedido.md:errors`).
O `mapa_erros` desempata por `padrao_mensagem`, que é **string informal**
("Cliente ... não encontrado"). Se o Tiny mudar a redação ("Cliente com código X
não localizado"), o erro cai sem classificação e o modelo 0.8B recebe um envelope
sem `retentar_com` — exatamente o caso que o desenho prometia cobrir.

**Cobertura no contrato:** linha `generico.ERRO_NAO_MAPEADO` do `mapa_erros`
(consumidor tolera código desconhecido — regra 4 do schema; escala HITL com
`codigo_api` + mensagem opaca em `details`). Falha vira HITL, nunca retry errado.

**Residual aceito:** a gramática formal de match de `padrao_mensagem` é trabalho
do N3 (já registrado como pendência do formato em `notas-design.md` §5 — a
referência de estrutura reconhece a mesma fraqueza).

## A-2 — Vocabulário de guardas v0.3.3 não cobre "sem busca de conteúdo modelada" (gap da skill)

**Cenário:** `incerto` em P10/P11 (lancar-estoque/lancar-contas) não tem busca de
conteúdo modelada (`recuperacao_incerto.busca_conteudo.status: nao_modelada`) e
deve escalar direto para HITL (D-5). Mas o vocabulário nomeado de guardas
(`humano_confirmou | humano_rejeitou | slots_completos | escrita_confirmada |
timeout_sem_resposta | busca_encontrou | busca_vazia` — SKILL:Passada 1 item 4)
não tem valor para "busca ausente/inconclusiva". Prosa em `quando:` é proibida;
escolher outra guarda seria mentira tipada.

**Resolução aplicada:** transição `incerto → aguardando_hitl` com
`quando: busca_vazia` + `nota` explícita limitando o uso aos pivots P10/P11
("busca_vazia cobre 'busca não conclusiva/ausente'") + D-5 registrando a
aproximação. A transição passa no gate de guardas tipadas e o desvio está
declarado, não escondido.

**Sugestão à skill (feedback de bancada):** considerar uma guarda adicional
`busca_inconclusiva` (ou permitir `quando: <guarda>` + `condicao_extra`
estruturada) na próxima revisão. Sem ela, todo workflow com pivot sem verificação
de conteúdo vai repetir esta aproximação.

## A-3 — Pré-checagem de estoque com saldo possivelmente cacheado (falso verde)

**Cenário:** P5 (obter-estoque) aprova o item; entre a leitura e o pivot o saldo
muda — ou o saldo já era cacheado (L-OBE-2) / a conta não tem "Considerar estoque
para API" (L-OBE-3). O pivot falha com cod 30 "sem estoque disponível" **depois**
da prévia aprovada.

**Cobertura no contrato:** `mapa_erros` → `pedido.ESTOQUE_INSUFICIENTE` com
`retentar_com.aplicabilidade: needs_confirmation` (reduzir quantidade exige
confirmação) — o loop volta a `resolvendo`/`aguardando_hitl`, não há ramo morto.
A prévia é re-emitida com hash novo se a quantidade mudar (regra de expiração).

**Residual aceito:** uma corrida entre a prévia e o pivot continua possível —
inerente a API sem lock; o erro documentado é a rede de segurança.

## A-4 — Match em produto PAI (tipoVariacao=P) levaria id errado ao pivot

**Cenário:** usuário pede "camiseta azul M"; a pesquisa retorna o pai
(tipoVariacao=P) como top1. Sem validação, o payload levaria o id do pai —
comportamento do incluir para pai não documentado.

**Cobertura no contrato:** P4 (obter-produto) é passo obrigatório do fecho e
valida `tipoVariacao` ("P exige id da variação, não do pai" —
`M:obter-produto.md:semantics.when_to_use`); com o scorer conservador, a
existência de variações = alternativos → revisão humana com candidatos. Não há
auto_aceita de produto pai com variações.

## A-5 — Âncora YAML `&plano_exemplo` compartilha o MESMO objeto entre previa e dry_run

**Cenário:** os exemplos `previa` e `dry_run` referenciam o mesmo nó YAML
(âncora/alias). Um consumidor que parseie o contrato e **mute** o plano de um
exemplo altera o outro — acoplamento acidental.

**Avaliação:** intencional e fiel ao schema ("mesmo `plano` da prévia" —
SCHEMA:$defs/dry_run); os exemplos são ilustrativos para o gate, o runtime
serializa cada envelope isoladamente. **Aceito, sem mudança** — registrado para
o auditor externo não reportar como achado novo.

---

## Passada 4 — Coerência (resolução + re-leitura integral)

- A-1 → resolvido pela linha `generico.ERRO_NAO_MAPEADO` (já presente; re-lida e
  confirmada consistente com `saidas.retry` — não retentável, HITL).
- A-2 → resolvido na FSM (nota da transição + D-5); re-leitura confirmou que o
  gate de guardas continua verde (10/10 tipadas) e que `recuperacao_incerto`
  conta a mesma história.
- A-3 → coberto pelo `mapa_erros`; re-leitura confirmou que `estoque_ok`
  carrega as ressalvas L-OBE-2/3 e que o loop de retry (2–3× → HITL) não
  contradiz `needs_confirmation`.
- A-4 → coberto por P4 + scorer conservador; re-leitura confirmou que a passada
  de autonomia do slot `itens[].produto` menciona a variação (slot de match).
- A-5 → aceito e documentado.

**Convergência:** após as resoluções, re-li o contrato inteiro uma vez (loop
2→4). Nenhum achado novo com âncora surgiu no ciclo — critério de parada
atingido (zero achados novos).

## Gate externo

`verificacao_adversarial: pendente externa` registrado no contrato. Quem dispara
é o orquestrador: um segundo agente, sem este raciocínio, deve conferir a tabela
de autonomia célula a célula e atacar cada "esgotado" (especialmente
`itens[].quantidade` — a única pergunta aceita).
