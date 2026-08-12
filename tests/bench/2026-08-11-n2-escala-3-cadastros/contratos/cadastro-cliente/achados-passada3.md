# Achados — Passada 3 (estresse adversarial próprio)

Pré-mortem (Klein): "este workflow falhou em produção — por quê?" + tentativa de quebra contra os modelos.
Cada achado tem âncora e disposição (resolvido na passada 4 / aceito como warning).

## Pré-mortem — os 3 motivos mais prováveis

### A1 — Duplicata real criada após timeout pós-escrita (mais provável)
- Cenário: S5 enviado, rede cai, CLI vai a `incerto`. `incluir-contato` tem `idempotent: unknown` (L-INC-C-3) e **não existe chave de idempotência emulável** (nada equivalente ao `numero_pedido_ecommerce` de pedido.incluir — skill-v031.md:Passada 1 item 4 cita essa unicidade só para pedidos).
- Cobertura atual: SX-incerto faz busca de conteúdo por blocking-key antes de reenviar. **Furo:** se o pedido original não trouxe cpf_cnpj, a busca de conteúdo fica só por nome parcial — evidência fraca (L-PSC-3) — e o reenvio automático pode duplicar.
- Âncora: incluir-contato.md:Metadados (idempotent: unknown); pesquisar-contatos.md:Lacunas L-PSC-3.
- Disposição: **resolver na passada 4** — sem blocking-key, `incerto` não reenvia automaticamente: vai a HITL.

### A2 — Falso "já cadastrado" ou falso "novo" por formatação/grafia do CPF e do nome
- Cenário 2a: cadastro tem "Fabiana Silva" gravado como "Fabiana  Silva" (ou o CPF com máscara no retorno vs dígitos no request). O match "cpf exato" falha → cria duplicata; ou a query combinada nome+cpf retorna cod 20 (zero) mesmo existindo cadastro → falso `vazio-significativo` → duplicata.
- Cenário 2b: retorno traz cpf_cnpj mascarado e a comparação de "exato" do ER é byte-a-byte → match verdadeiro perdido → duplicata.
- Âncora: pesquisar-contatos.md:Lacunas L-PSC-1 (cpf sozinho não declarado) e L-PSC-3 (escopo/case/acentos desconhecidos); formato do cpf_cnpj no retorno não especificado (pesquisar-contatos.md:Campos response — sem nota de máscara).
- Disposição: **resolver na passada 4** — ER normaliza os dois lados antes de comparar (extensão de D3, marcada como decisão de desenho); falso-negativo residual vira warning explícito na prévia e no envelope.

### A3 — Sucesso falso: registro com erro sob status global "OK"
- Cenário: API retorna status global OK com `registros[].registro.status = "Erro"` (cod 6). Agente ingênuo lê "OK" e reporta sucesso sem contato criado.
- Âncora: incluir-contato.md:Metadados side_effects (exemplo "Erro - Dados inválidos", status_processamento 2, status "OK").
- Cobertura atual: `parser_2_camadas` em S5 + correlação por `sequencia` (eco do payload, incluir-contato.md:Campos response). **Coberto** — verificação re-lida na passada 4.

## Quebra contra os modelos (checklist adversarial)

| ataque | resultado |
|---|---|
| Erro documentado não mapeado? | Não: incluir-contato (cod 2, registro cod 6, vendedor nota 7), pesquisar-contatos (cod 2, cod 20), obter-contato (cod 2, cod 32), pesquisar-vendedores (cod 2, zero-resultados L-PVE-5) — todos têm ramo em `saida.erro` ou `outcomes_3`. |
| Código polissêmico? | cod 30 = "Registro em duplicidade" (incluir-produto.md:Metadados) e "Cliente não encontrado" (pedido.incluir, GRAFO.md) — para incluir-contato NÃO documentado → `contatos.ERRO_DESCONHECIDO` → HITL, sem inferência (L-GLOBAL-1). Coberto. |
| Ramo sem saída operacional? | 3 achados: (a) **A4** — humano rejeita tudo na prévia/revisão e não corrige nada: contrato não declara outcome terminal de cancelamento; (b) **A5** — S6 detecta campo persistido divergente do payload aprovado: não há endpoint de correção operável (contatos.alterar é stub, GRAFO.md:Stubs) — caminho precisa ser declarado (HITL + lacuna), não improvisado; (c) query de dedupe com nome+cpf pode retornar cod 20 por grafia → coberto parcialmente por A2. |
| Gate humano em passo reversível? | Não: único gate em S4 (pré-pivot); revisão de ER em S3 é ambiguidade de match, não gate de escrita — classificação mantida (skill-v031.md:Regras inegociáveis). |
| Side effect silencioso no pivot? | Não há side effects de prosa documentados em incluir-contato (diferente de pedido.incluir); o único documentado (validação por registro) virou parser_2_camadas e é declarado na prévia. Coberto. |
| Estado no contexto do modelo? | FSM persistida a cada transição + turno = estado resumido + o que falta + comandos (fsm.persistencia). Coberto. |

## Achados novos com âncora (a resolver na passada 4)

- **A1** — `incerto` sem blocking-key → HITL em vez de reenvio automático. (âncoras acima)
- **A2** — ER compara cpf normalizado dos dois lados; falso-negativo de dedupe por grafia → warning novo. (L-PSC-1, L-PSC-3)
- **A4** — outcome terminal `cancelado_pelo_humano` ausente do contrato (FSM e envelope).
- **A5** — divergência detectada em S6 (read-after-write) sem caminho declarado → declarar HITL + ref ao stub contatos.alterar (GRAFO.md:Stubs; LACUNAS.md não cobre correção pós-inclusão — lacuna do modelo, registrada aqui como achado de desenho).

---

# Passada 4 — Resolução e convergência

Resolução de cada achado (edita-se o YAML, fonte única):

| achado | resolução no contrato |
|---|---|
| A1 | `SX-incerto` ganhou ramo "SEM cpf_cnpj → HITL, nunca reenvio cego"; transição FSM `incerto→executando` agora exige "cod 20 E cpf_cnpj presente" |
| A2 | `slots_de_match` passa a exigir comparação normalizada dos dois lados; D3 estendida; warning W-dedupe-grafia adicionado (vai à prévia e ao envelope) |
| A3 | já coberto (parser_2_camadas + correlação por sequencia) — confirmado na releitura |
| A4 | outcome terminal `cancelado_pelo_humano` adicionado à FSM (`outcomes_terminais_extra`, transição a partir de `aguardando_hitl`) e ao envelope `saida` |
| A5 | `S6-verificar` ganhou ramo `divergencia` → HITL com diff, sem correção autônoma; warning W-correcao-pos-inclusao adicionado |

Inconsistências encontradas na releitura integral pós-correção (e corrigidas):

- C1 — transição FSM `incerto→executando` não refletia a condição de A1 (cpf presente). Corrigida.
- C2 — `S2`/`S2b` apontavam para "tabela_retries" (nome inexistente); harmonizado para `saida.erro.canais.protocolo`.

**Critério de convergência:** após as correções, nova varredura adversarial (erros documentados × ramos, códigos polissêmicos, ramos sem saída, gates, side effects, estado) não gerou achado novo com âncora → **zero achados novos no ciclo; convergido**.

Gate de parse final (colado):

```
$ uv run --with pyyaml python -c "import yaml; ..."
PARSE OK
passos: ['S1-coletar', 'S2-dedupe', 'S2b-vendedor', 'S3-entity-resolution', 'S4-previa-hitl', 'S5-pivot-incluir', 'S6-verificar', 'SX-incerto']
warnings: 12
decisoes: ['D1', 'D2', 'D3', 'D4', 'D5', 'D6']
saida keys: ['sucesso', 'cancelado_pelo_humano', 'erro']
fsm transicoes: 10
```

**Verificação adversarial: pendente externa** (quem dispara é o orquestrador — registrado no contrato, campo `contrato.verificacao_adversarial`).
