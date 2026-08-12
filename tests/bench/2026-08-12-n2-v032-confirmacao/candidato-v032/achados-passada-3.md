# Achados — Passada 3 (estresse adversarial) + resoluções da Passada 4

Contrato atacado: `candidato-v032/contrato-cadastrar-produto.v032.yaml`
Método: pré-mortem (Klein) — "este workflow falhou em produção — por quê?" — seguido de tentativa de quebra contra os modelos (erro documentado não mapeado? código polissêmico? ramo sem saída operacional?).

## Pré-mortem — os 3 motivos mais prováveis de falha

1. **Dedupe às cegas → duplicata ou erro 30 sem recuperação.** A natural key do erro 30 é desconhecida (L-INPR-1, crítica) e a busca é parcial sem filtro exato (L-PSPR-3): a dedupe pode não encontrar o produto existente, o pivot grava duplicata (irreversível — L-INPR-4) ou devolve 30 sem o id do original.
   Cobertura: dedupe em duas chaves (codigo + nome, gtin se houver), cod 30 mapeado `produtos.DUPLICIDADE` (needs_confirmation), estado `incerto` com busca de conteúdo, warning `DEDUPE_HEURISTICA` permanente no envelope. **Residual:** ver achado A1.
2. **Slot obrigatório `origem` com tabela indocumentada → fluxo trava ou grava valor errado irreversível.** L-INPR-3 (crítica): obrigatório, sem vocab.
   Cobertura: fonte (c) — vocab observado via profiling de produtos existentes (campo legível em obter-produto) + confirmação explícita com candidato; esgotamento → pergunta aberta com prova. **Residual:** ver achado A2.
3. **Sucesso parcial lido como total (retorno por registro sob status global OK).** L-INPR-6 + padrão documentado em incluir-contato (registro.status "Erro" com status global "OK").
   Cobertura: parser de 2 camadas obrigatório + lote N=1 (decisão de desenho) + read-after-write (P5). Residual baixo.

## Tentativa de quebra contra os modelos

| # | Ataque | Resultado |
|---|---|---|
| 1 | Erro documentado não mapeado? | Varredura dos 6 modelos do fecho: cod 2 (todos), 20 (2 pesquisas), 32 (obter/obter-estoque), 30 (incluir-produto), 6 por registro + id_vendedor inexistente (incluir-contato). **cod 6 estava NÃO mapeado → achado A2** (id_vendedor inexistente: não-operativo, o payload mínimo do sub-pivot não envia id_vendedor — registrado). |
| 2 | Código polissêmico? | cod 30 = "duplicidade" em incluir-produto vs "Cliente não encontrado" em pedidos.incluir (GRAFO.md:Arestas 0.5). Coberto: mapeamento por (endpoint, código, padrão de mensagem) — `saida.canais_erro.negocio.codigo_polissenico`. |
| 3 | Ramo sem saída operacional? | **Achado A1** (abaixo). |
| 4 | Retry cego de escrita após timeout? | Coberto: pivot 0 retries automáticos + estado `incerto` + busca de conteúdo (L-INPR-1 impede prova negativa → HITL). |
| 5 | Erro em prosa para o 0.8B? | Todos os erros de negócio carregam `codigo/campo/esperado/recebido/sugestao/retentar_com.aplicabilidade`; desconhecido → HITL com payload bruto, nunca prosa. |

## Achados (todos ancorados) e resoluções (Passada 4)

- **A1 — Ramo sem saída: erro 30 com dedupe negativa.**
  Âncora: `saida.canais_erro.negocio` (versão inicial) mandava "rodar dedupe e oferecer id existente" — mas a dedupe (P1) JÁ rodou no fluxo; se ela não achou candidato (natural key fora das chaves buscadas, L-INPR-1), o loop não tem saída.
  **Resolução aplicada:** novo código `produtos.DUPLICIDADE_SEM_CANDIDATO` (needs_confirmation → HITL com payload bruto + evidências da dedupe); `produtos.DUPLICIDADE` passa a apontar o ramo. Parse gate re-executado: OK.
- **A2 — Vocab observado é legível mas não enumerável.**
  Âncora: pesquisar-produtos.md:Parâmetros — `pesquisa` é **obrigatório**; não há listagem sem critério. O profiling de unidade/origem/categoria (fonte c da autonomia) depende de conseguir instâncias — bootstrap por termo genérico é heurística sem evidência documental.
  **Resolução aplicada:** lacuna nova do workflow **L-WF-1** registrada (não consta no N1 — declarada como tal), warning `VOCAB_NAO_ENUMERAVEL`, heurística de bootstrap declarada em `decisoes_sem_evidencia`, limitação anotada em `autonomia.origem`. A saída operacional já existia (confirmação explícita → pergunta aberta com esgotamento). Parse gate re-executado: OK.
- **A3 — Erro documentado não mapeado: cod 6 de incluir-contato.**
  Âncora: incluir-contato.md:Metadados — errors ("Campo obrigatório não informado: <campo>", nível do registro, possível sob status global OK).
  **Resolução aplicada:** novo código `contatos.CAMPO_OBRIGATORIO` (machine_applicable: preencher campo nomeado, reenviar só o registro falho). Parse gate re-executado: OK.
- **A4 — Incoerência FSM: DUPLICIDADE_PREVIA ia direto a `verificado`.**
  Âncora: `fsm.transicoes` (versão inicial) — envelope marcado needs_confirmation não pode terminar sem humano.
  **Resolução aplicada:** auto_match vai a `aguardando_hitl`; nova transição `aguardando_hitl → verificado` para "reutilizar id existente" (sem pivot). Parse gate re-executado: OK.

## Passada 4 — Coerência (re-leitura integral)

Contrato re-lido por completo após as 4 correções. Verificações cruzadas:
- A1 × `retries.pivot` ("negócio corrigível needs_confirmation → humano decide"): coerente — DUPLICIDADE_SEM_CANDIDATO é needs_confirmation.
- A2 × `hitl.pergunta_aberta`: coerente — o único caso de pergunta aberta previsto continua sendo origem sem vocab, agora com a causa nomeada (L-WF-1).
- A3 × `retries.modelo` ("retenta só com correção machine_applicable"): coerente.
- A4 × `er.bandas.auto_match` × envelope DUPLICIDADE_PREVIA: coerente — disposição "reutilizar/abortar é decisão humana" agora tem estado FSM correspondente.
- Nenhuma correção alterou contagens da Passada 2 (lista-mestra intacta, 89 linhas; L-WF-1 registrada como adendum).

**Convergência: loop 2→4 executado; ciclo final sem achados novos com âncora.**

## Gate externo

`verificacao_adversarial: pendente externa` — registrado no contrato. Quem dispara é o orquestrador; este executor não se auto-verifica.
