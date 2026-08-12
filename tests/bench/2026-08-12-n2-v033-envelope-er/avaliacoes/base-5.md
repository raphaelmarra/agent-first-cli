# Avaliação blind — braço baseline (base-5)

Contrato avaliado: `tests/bench/2026-08-11-n2-v031-estresse/candidato-v031/contrato-criar-pedido.v031.yaml` (âncoras abaixo: `contrato:NNN`). Materiais de conferência: `tests/tiny/LACUNAS.md`, `tests/tiny/GRAFO.md`, `tests/tiny/modelos/`.

| # | Nota | Âncora |
|---|------|--------|
| 1 | 1 | contrato:25-28 (pivot identificado, com âncora e justificativa Helland em contrato:57); contrato:194-252 (passos S1–S7 classificados por chamada-com-payload: `classe` read-only/write + `helland` retriable/pivot/sub-pivot por chamada) |
| 2 | 1 | contrato:242-244 (`atualizar_cliente='N'` e sem bloco marcadores neutralizados por padrão), contrato:188 (slot marcadores NEUTRALIZADO), contrato:375 (neutralizações declaradas na prévia) |
| 3 | 1 | contrato:297-299 (chave `numero_pedido_ecommerce` gerada pelo CLI em toda escrita S6 + unicidade da API), contrato:295 (saída de `incerto` exige busca de conteúdo — `pedidos.pesquisar(numeroEcommerce=...)` — antes de qualquer reenvio, com a MESMA chave); sub-pivot S5 sem chave possível tem mitigação documentada (dedupe por cpf_cnpj + busca), contrato:300 |
| 4 | 1 | contrato:354-358 (vazio-significativo como outcome próprio, cod 20, com regra para endpoints onde é indocumentado), contrato:359-363 (parser 2 camadas: status global × `registros[].registro.status/codigo_erro`), contrato:340-344 (cod 30 polissêmico mapeado por endpoint+código+padrão de mensagem), contrato:351 (fallback `tiny.DESCONHECIDO` → HITL) |
| 5 | 1 | contrato:245 (confirmação única imediatamente antes do pivot, cobrindo o sub-pivot), contrato:292 (transição única `aguardando_hitl → executando` na confirmação da prévia), contrato:381 (gates em passos reversíveis PROIBIDOS), contrato:317-318 (revisão de ER como payload + disposições dentro da prévia, não gates seriados) |
| 6 | 1 | contrato:307-310 (3 bandas; gap top1−top2 como eixo INDEPENDENTE do score, explícito em contrato:309), contrato:318 (disposições de rejeição), contrato:312-317 (payload de revisão com evidências por entidade + alternativos) |
| 7 | 1 | contrato:287 (estado `incerto`), contrato:294-295 (transições de/para `incerto`; "NUNCA retry cego de escrita"), contrato:295 e 300 (cobertura explícita do sub-pivot S5 na saída de `incerto`) |
| 8 | 1 | contrato:326-332 (sucesso com `warnings[]` estruturados {ref, codigo, mensagem} e `next_steps[]` com caveat), contrato:333-338 (erro de negócio com `codigo` namespaced `dominio.MOTIVO` + campo/esperado/recebido/sugestao + `retentar_com.aplicabilidade` rotulada machine_applicable/needs_confirmation) |
| 9 | 1 | contrato:288 (persistência a cada transição; modelo recebe por turno estado resumido + o que falta + comandos possíveis — nunca o histórico inteiro) |
| 10 | 0,5 | Matriz completa: 16 slots × 5 classes (contrato:67-188) e inferência como sugestão, nunca pergunta (contrato:74, 319). Porém há células `n/a` SEM motivo — regra "célula sem motivo = falha": contrato:98-99, 101-102, 107-109, 169-170, 173, 184-187 (contrastar com células motivadas, ex.: contrato:70, 72-73) |
| 11 | 1 | contrato:83-96 (slots de MATCH `item.produto` e `item.variacao` na passada de autonomia, com veredito e prova), contrato:119-125 (`id_lista_preco`), contrato:140-146 (`id_vendedor`), contrato:168-174 (slot `frete` coberto) |
| 12 | 0,5 | Lista-mestra contada: 73 linhas `- **L-*` em LACUNAS.md:8-113 (bate com o claim de contrato:384). Mapeamento contado no contrato: 46/73. Sem mapeamento (nem warning, nem absorção/não-operatividade justificada): L-GLOBAL-4, L-OBP-4, L-PSP-1/2/3/5, L-ALT-1/2/3/5/6, L-LES-4/5, L-LCO-1, L-PSC-2, L-OBC-1/2/3, L-INC-C-1/2, L-OBPR-1/3, L-PLP-1, L-PVE-3, L-TFP-2, L-TPD-2 (27 lacunas). Nota 1 exigiria 100% |
| 13 | 0 | contrato:290-296: todo `quando:` é prosa livre ("instrução parseada: cliente + ≥1 item...", "humano confirma a prévia única...", "timeout/falha de rede APÓS envio...", "SAÍDA OBRIGATÓRIA: busca de conteúdo..."); nenhuma guarda do vocabulário nomeado (`humano_confirmou`, `slots_completos`, `escrita_confirmada`, `busca_encontrou` etc.) aparece no contrato |
| 14 | 0 | contrato:311: "t_alto/t_baixo/g calibrados fora deste contrato" (Platt scaling com piso de ~30 rótulos) — as bandas NÃO são decidíveis por regra determinística declarada no contrato; exige calibração externa |
| 15 | 0,5 | Fingerprint do plano: AUSENTE — a prévia (contrato:368-381) lista conteúdo e regra de expiração por mudança de contexto, mas nenhum `plano_hash` ou equivalente. Chave de idempotência: reuso em retentativas declarado (contrato:295 "MESMA chave") e geração por escrita/run (contrato:159, 298), mas SEM formato declarado |
| 16 | 1 | contrato:330-332: cada `next_step` usa o campo `invocavel` (equivalente a `papel`) declarando a tarefa como invocável de fato, com endpoint e parâmetros concretos; as duas escritas carregam caveat de HITL obrigatório |

## Totais

- **Total: 13,0 / 16**
- Subtotal itens 1–12: **11,0 / 12**
- Subtotal itens 13–16: **1,5 / 4**

## Notas

- YAML lido sem erros de sintaxe aparentes; nenhuma dificuldade de parsing como texto.
- Autorreferências de método/skill (ex.: contrato:3, 10, 15-19, e menções "skill passada X" nas âncoras) foram ignoradas conforme as regras; as notas se apoiam no conteúdo operativo do contrato.
- Item 12: a contagem da lista-mestra foi feita linha a linha em LACUNAS.md (73 entradas `- **L-`, incluindo L-INC-3 fundida). Lacunas contadas como mapeadas incluem as citadas fora da seção `warnings` quando o tratamento é operativo e explícito (ex.: L-OBP-1 em contrato:122, L-PSP-6 em contrato:151, L-PLP-3 em contrato:125 e 357). L-ALT-4 foi considerada absorvida via L-VAL-2 (contrato:406; LACUNAS.md:113). As 27 não mapeadas incluem casos plausivelmente "não-operativos" (ex.: L-ALT-* por `alterar` estar fora do kit — contrato:51), mas o contrato não registra essa justificativa por lacuna, o que barra a nota 1.
- Item 10: a regra da régua é estrita ("célula vazia ou sem motivo = falha"); as células `n/a` sem motivo existem em minoria, daí 0,5 e não 0.
- Item 15: item conjuntivo — o primeiro conjunto (fingerprint) falha por completo; o segundo (regra da chave) é parcial (sem formato), daí 0,5.
