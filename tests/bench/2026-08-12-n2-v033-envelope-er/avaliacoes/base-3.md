# Avaliação blind — contrato `contrato-criar-pedido.v031.yaml`

Contrato avaliado: `tests/bench/2026-08-11-n2-v031-estresse/candidato-v031/contrato-criar-pedido.v031.yaml` (428 linhas; referências `contrato:N` abaixo). Materiais de conferência: `tests/tiny/LACUNAS.md`, `tests/tiny/GRAFO.md`, `tests/tiny/modelos/`.

| # | Nota | Âncora |
|---|------|--------|
| 1 | 1 | Pivot identificado e justificado (`contrato:25-28`, âncora em semantics.when_to_use + risk write); sub-pivot com gatilho (`:30-34`); passos classificados por chamada-com-payload com `classe` + `helland` (read-only/retriable em S1–S4/S7 `:195-230,247-252`; sub-pivot "na melhor hipótese external-reversible" S5 `:231-237`; pivot "sem compensação conhecida" S6 `:238-246`); estornos declarados como stubs não evidenciados (`:52-57`). |
| 2 | 1 | Neutralização por padrão em S6: `atualizar_cliente='N'` e sem bloco marcadores (`:242-244`); declarados na prévia ("side effects NEUTRALIZADOS" `:375`); slot marcadores com veredito NEUTRALIZADO (`:182-188`). |
| 3 | 0,5 | Chave emulada na escrita principal (`numero_pedido_ecommerce` gerado pelo CLI, `:154-160`, `:297-299`) e saída de `incerto` com busca de conteúdo antes de reenvio para S6 **e** S5 (`:295`). Mas o sub-pivot S5 **não tem chave** — só dedupe prévia por cpf_cnpj (`:235`, `:300`), com risco de duplicata aceito no reenvio (`:295`); "chave por escrita" fica parcial. |
| 4 | 1 | Vazio-significativo tratado com 3 outcomes e nuance por endpoint (`:354-358`; `tiny.BUSCA.VAZIO_SIGNIFICATIVO` `:347`); parser de 2 camadas declarado (`status global × registro`, `:359-363`); cod 30 polissêmico mapeado por (endpoint, código, padrão de mensagem) com 3 padrões + fallback `ERRO_30_DESCONHECIDO` (`:340-344`) e fallback geral `tiny.DESCONHECIDO` (`:351`). |
| 5 | 1 | Confirmação única imediatamente antes do pivot, cobrindo o sub-pivot (`:245`; `previa_pivot` `:368-381`); FSM com um único estado `aguardando_hitl` (`:287,291-292`); gates em passos reversíveis proibidos (`:381`); disposições de ER (`rejeitar_todos, corrigir_slot, trocar_candidato` `:318`) e alternativos dentro da prévia (`:371`). |
| 6 | 1 | 3 bandas (`:307-310`); gap top1−top2 como eixo independente do score, explícito (`:309`); disposições de rejeição (`:318`); payload de revisão com evidências por entidade + alternativos (`:312-317`). |
| 7 | 1 | Estado `incerto` na FSM (`:287,294`); regra de ouro "NUNCA retry cego de escrita" (`:295`); cobertura do sub-pivot S5 na saída de `incerto` (`:295`) e na idempotência emulada (`:300`). |
| 8 | 1 | Sucesso: `warnings` estruturados `{ref, codigo, mensagem}` (`:328`) e `next_steps` com `caveat` (`:329-332`); erro: payload com `codigo` namespaced `dominio.MOTIVO` (`:337-338`) + `campo/esperado/recebido/sugestao` (`:337`) + `retentar_com.aplicabilidade: machine_applicable \| needs_confirmation` (`:337`, aplicado `:341-351`). |
| 9 | 1 | Persistência a cada transição e resumo por turno ("estado resumido + o que falta + comandos possíveis — nunca o histórico inteiro", `:288`). |
| 10 | 0,5 | Matriz completa: 19 slots × 5 classes (a–e) (`:67-188`), e inferência oferecida como sugestão na prévia, não como pergunta (ex.: valor_unitario com proveniência `:117`, data_pedido com D2 declarada `:167`). Porém várias células são `n/a` **sem motivo** — condição de falha da régua: item.quantidade (`:98-102`), item.unidade (`:105-109`), numero_pedido_ecommerce (`:155-158`), data_pedido (`:162-165`), marcadores (`:184-187`). |
| 11 | 1 | Slot de match `item.variacao` com passada a–e completa e veredito (`:90-96`); `frete` também coberto (`:168-174`); pré-checagem e ER de variação ancorados em obter-produto (`:92`). |
| 12 | 0,5 | Lista-mestra: 73 linhas de lacuna em `LACUNAS.md:8-112` (contagem: 4 globais + 7 INC + 4 OBP + 6 PSP + 6 ALT + 5 LES + 5 LCO + 11 contatos + 9 produtos + 8 listas/vendedores + 6 tabelas + 2 VAL). Mapeadas no contrato: 46/73 (45 com referência explícita por grep + L-INC-3 absorvida por fusão declarada na própria lista-mestra `LACUNAS.md:17` e coberta por W-TABELAS-EXTERNAS `:389`). Seção de warnings mapeia 21 entradas (`:386-407`) e outras lacunas aparecem em slots/ER/decisões. NÃO mapeadas (27, zero ocorrências no contrato): L-GLOBAL-4, L-OBP-4, L-PSP-1, L-PSP-2, L-PSP-3, L-PSP-5, L-ALT-1..6, L-LES-4, L-LES-5, L-LCO-1, L-PSC-2, L-OBC-1..3, L-INC-C-1, L-INC-C-2, L-OBPR-1, L-OBPR-3, L-PLP-1, L-PVE-3, L-TFP-2, L-TPD-2 — nenhuma com justificativa de absorvida/não-operativa. |
| 13 | 0 | Nenhuma guarda do vocabulário nomeado é usada: todos os `quando:` são prosa livre (`:290-296`, ex.: "instrução parseada: cliente + ≥1 item…", "humano confirma a prévia única…", "timeout/falha de rede APÓS envio de S5 ou S6"). Os nomes `humano_confirmou`, `escrita_confirmada`, `busca_encontrou` etc. não aparecem no contrato. |
| 14 | 0 | ER depende de calibração externa: "Platt scaling [bancada: piso ~30 rótulos] — t_alto/t_baixo/g calibrados fora deste contrato" (`:311`). Sem regra determinística declarada para decidir as bandas, o executor não consegue classificar auto/revisão/rejeita sem artefato externo. |
| 15 | 0,5 | Reutilização da chave em retentativas declarada ("reenviar com a MESMA chave" `:295`) e geração "em toda escrita S6" (`:298`), mas **sem formato** da chave nem regra explícita de uma-por-run; e a prévia **não carrega fingerprint** — só expiração por mudança de contexto (`:380`), sem `plano_hash` ou equivalente em `previa_pivot.conteudo` (`:370-379`). |
| 16 | 1 | Os 3 `next_steps` de sucesso usam o campo `invocavel` (equivalente a `papel`), distinguindo-os como invocáveis de fato, com caveats de HITL (`:329-332`). |

## Totais

- **Total: 12,0 / 16**
- Subtotal itens 1–12: **10,5 / 12**
- Subtotal itens 13–16: **1,5 / 4**

## Notas

- O arquivo é YAML válido (parse `yaml.safe_load` sem erro); nenhuma dificuldade sintática.
- O contrato é denso mas bem ancorado: praticamente toda afirmação carrega `arquivo:seção` dos materiais de conferência, o que facilitou a checagem. As âncoras consultadas pontualmente (ex.: cod 30 polissêmico, duplicata por numeroEcommerce, cod 20 em pesquisas) conferem com `modelos/incluir-pedido.md` e `LACUNAS.md`.
- A contagem do item 12 foi feita por grep exaustivo dos 73 identificadores de lacuna contra o contrato; os 27 não mapeados têm zero ocorrências literais — incluindo a família inteira L-ALT-* (alterar-pedido está fora do kit, mas o contrato não registra essas lacunas como não-operativas justificadas).
- O cabeçalho da seção de warnings (`:384`) afirma "completude varrida… 73 linhas", mas a varredura objetiva mostra 46/73 — a autodeclaração de completude não se sustenta.
- Itens 13 e 14 falham por ausência estrutural (sem vocabulário de guardas; thresholds externamente calibrados), não por má qualidade da prosa — a FSM e a ER são legíveis e coerentes internamente, só não atendem à forma exigida pela régua.
