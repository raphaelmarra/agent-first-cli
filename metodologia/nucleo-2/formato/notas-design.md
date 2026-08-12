# Notas de design — formato canônico do contrato da tarefa (N2) v0.1

> Destilação do artefato em prosa da bancada v0.2 (`tests/bench/2026-08-11-n2-v02-igual-v01/candidato-v02/workflow-pedido-criar.md`, 271 linhas) para YAML máquina-legível — o equivalente N2 do `odg.yaml` do N1 (ADR 0004: YAML fonte única, Markdown é render, editar à mão é proibido).
> Entregáveis deste diretório: `contrato-pedido-criar.v0.1.yaml`, `envelope.schema.json`, estas notas.

---

## 1. Decisões-chave

### D-F1 — Estrutura do YAML espelha as seções da skill, não as do artefato
O artefato v0.2 tem 9 seções; o YAML organiza por **chaves nomeadas estáveis** (`slots`, `passos`, `fsm`, `entity_resolution`, `mapa_erros`, `previa`, `idempotencia`, `lacunas`, `decisoes_bancada`) que correspondem 1:1 aos itens do roteiro da skill (`SKILL.md` §§1–6). Motivo: o contrato deve poder **re-renderizar o que a skill exige** — se a skill pede "passada de autonomia com prova de esgotamento MECE", o YAML tem a chave `passada_autonomia` com as 5 classes como subcampos obrigatórios. A tabela da skill vira schema; a prosa vira instância.

### D-F2 — Âncora em todo campo, com abreviatura de fonte controlada
Cada campo carrega `fonte` com `arquivo:seção`. Para não repetir caminhos longos em centenas de linhas, o cabeçalho do YAML declara um **vocabulário de abreviaturas fechado** (`WF02`, `SKILL`, `M:<arquivo>`, `PESQ-F`, `PESQ-D`). Isso preserva a regra-mãe ("toda afirmação com âncora localizável") sem inflar o arquivo — e é lintável: um linter pode verificar que toda entrada de `fonte` resolve para um arquivo existente. Herda diretamente o padrão do `odg.yaml` do N1 (ADR 0004: arestas com `evidence` estilo CycloneDX).

### D-F3 — Decisões de bancada e lacunas são cidadãos de primeira classe, não notas de rodapé
No artefato v0.2, D-1..D-7 e L-WF-1..4 são seções finais de prosa. No YAML viram **listas tipadas** (`decisoes_bancada[]` com `id`/`decisao`/`motivo`; `lacunas.novas` com `id`/`descricao`/`fonte`; `lacunas.herdadas_operativas` como enum de referências). Motivo: a regra "lacuna se registra, nunca se inventa" só é verificável por máquina se a lacuna for dado. O campo `lacuna`/`lacunas` aparece **inline nos slots afetados** (ex.: `valor_unitario.lacuna: L-INC-4`) — a referência fica no ponto de uso, não só num apêndice.

### D-F4 — O mapa de erros é tabela de decisão do CLI, separada do envelope
O artefato §4.2 mistura formato do envelope (exemplo JSON) e política (código polissêmico cod 30 → 3 condições, quem retenta, quando vira HITL). No formato canônico isso se separa em dois artefatos normativos:
- `envelope.schema.json` — a **forma** (o que é um erro válido: quíntupla + `retentar_com.aplicabilidade` enum `[machine_applicable, needs_confirmation]`, precedente rustc — pesquisa D §7);
- `mapa_erros[]` no contrato — a **política desta tarefa** (cada linha: `endpoint` + `codigo_api` + `padrao_mensagem` → `codigo_n2` + `retentar_com` concreto ou `null`).

A separação é o que permite a regra "quem decide retry é o CLI por tabela, nunca o modelo" (SKILL §4; pesquisa D §5.2): a tabela existe como dado, não como parágrafo.

### D-F5 — FSM e recuperação de `incerto` como dados executáveis, não diagrama
O artefato §2 tem um diagrama ASCII + prosa. No YAML: `fsm.estados` (mapa nome→papel), `fsm.transicoes` (lista `de/para/condicao`) e `recuperacao_incerto[]` (por pivot: `busca_conteudo` com endpoint+parâmetro ancorados, `regra` como lista ordenada de ramos). O estado `incerto` dos pivots P10/P11 tem `busca_conteudo.status: nao_modelada` + escalação HITL (D-5) — a **ausência** de saída automatizada é registrada como valor explícito, não como silêncio.

---

## 2. O que a prosa tinha que o YAML perdeu (e o veredito)

Perdas honestas da destilação:

1. **O texto da prévia exemplo (§5 do artefato).** A prévia renderizada ("PRÉVIA — criar pedido (plano completo) / Cliente: Fabiana Souza (cod F0001...)") é um artefato didático de bancada, com formatação para humano. No YAML ela virou `previa.conteudo_obrigatorio` (checklist) + o envelope `previa` no schema. **Perde-se o exemplo concreto pronto; aceita-se** — o exemplo renderizado volta como *render* gerado a partir de uma instância de teste, não como fonte. Risco registrado: sem o exemplo, o render ainda não existe — o template da prévia humano-legível é trabalho pendente (ver §4).

2. **A voz argumentativa da passada de autonomia.** No artefato, cada reprovação tem retórica ("Podem **sugerir**, não **resolver** a intenção atual") e os guidewords HAZOP aparecem com o ✅. No YAML ficam `veredito` + `motivo` + `fonte` — suficiente para lint e re-render, mas a **força pedagógica** do texto (que treina o executor a não aceitar "não achei") dilui. **Aceita-se com ressalva:** o render Markdown deve regenerar frases completas a partir de `veredito`+`motivo`; se o render ficar telegráfico, a perda é real e o template precisa de ganchos de prosa.

3. **O fluxo nominal narrativo (§6 do artefato).** Os 9 passos em prosa com a entrada NL concreta viraram `passos[]` + `fsm` + `ordem_lancamentos` — toda a informação operacional está lá, mas a **narrativa sequencial legível** ("2. resolvendo / cliente — ... Depois contato.obter para defaults") se fragmenta em chaves. **Aceita-se:** é exatamente a troca que o ADR 0004 fez no N1 (grafo YAML + render por domínio). O render §6 é derivável de `passos` + `fsm.transicoes`.

4. **Os exemplos JSON de saída (§4.1/§4.2).** Viraram schema (`envelope.schema.json`) + `saidas.exemplos_*` resumidos no contrato. O exemplo concreto completo (`pedido.CLIENTE_NAO_ENCONTRADO` com `retentar_com.patch.executar`) existe agora **só** como linha do `mapa_erros` — fiel, mas menos imediato para um leitor humano. **Aceita-se:** exemplos completos devem ser gerados como instâncias validadas contra o schema (teste de conformidade), não mantidos à mão.

5. **Nada se perdeu de normativo.** Toda regra operativa do artefato (gates, neutralização de side effects, 3 outcomes de busca, parser 2 camadas, retry 2–3× por tabela, D-1..D-7, L-WF-1..4, lacunas herdadas) tem campo correspondente. Conferi seção a seção (§§1–9) contra as chaves do YAML.

## 3. O que o YAML ganha

- **Lint de integridade referencial:** toda `fonte` resolve para arquivo existente? todo `lacuna` referenciado inline existe em `lacunas.novas` ou no LACUNAS.md? todo `pivot_campo` existe no `payload_pivot`? todo endpoint citado é um dos 16 modelos? — nada disso é verificável na prosa.
- **Diff de versões:** bancada v0.3 muda a regra de gate → diff de 3 linhas no YAML, não re-leitura de 271 linhas de prosa.
- **Geração:** export Arazzo 1.1 + `x-n2-*` (pesquisa F §6.2), SKILL.md da tarefa, comando `schema`, log JSONL e o próprio render Markdown saem todos **do mesmo arquivo** — a fonte única que o ADR 0004 instituiu e que a bancada v0.2 ainda não tinha no N2.
- **Contrato com a skill:** a skill exige "tabela de autonomia completa, célula vazia = não concluído" (gate de conclusão, postmortem 0002). No YAML isso é verificável: toda entrada de `passada_autonomia` sem `classes` preenchidas falha no lint.
- **Validação do envelope:** `envelope.schema.json` é draft 2020-12 padrão — qualquer saída do CLI pode ser validada com ajv/check-jsonschema (mesma stack do N1, ADR 0004 item 4).

## 4. Proposta: como o render Markdown sai do YAML

Pipeline análogo ao N1 (templates Nunjucks, ADR 0004):

1. **`contrato.md` (o sucessor do artefato v0.2):** template por seção — `slots[]` → tabela §1.2; `passada_autonomia[]` → blocos §1.3 com frase gerada por `veredito` (`reprovada` → "**Reprovada.**", `aprovada_com_ressalva` → "**Decisão:** ..."); `passos[]` → tabela §1.4; `fsm` → diagrama + bullets §2; `mapa_erros[]` → §4.2; `previa.conteudo_obrigatorio` → §5 com exemplo instanciado de um caso de teste; `lacunas`/`decisoes_bancada` → §§7–8 verbatim. Cabeçalho do render: "GERADO de `contrato-*.yaml` — não editar".
2. **`envelope.md`:** gerado do schema (tabela de campos por `oneOf` branch) — hoje essa documentação só existe como prosa na pesquisa D.
3. **Export Arazzo:** projeção (pesquisa F §6.2): `passos[]` → `steps` com `operationId`; `fsm.transicoes` → `onSuccess`/`criteria`; gates/pivots/ER → `x-n2-*` conforme `saidas_n2.export_arazzo.extensoes_x_n2`.
4. **Gates de qualidade do render:** (a) lint do YAML (âncoras, referências de lacuna, cobertura da passada de autonomia); (b) validação de exemplos contra `envelope.schema.json`; (c) diff render×artefato-v0.2 na primeira geração, como prova de fidelidade da destilação.

## 5. Pendências declaradas

- **Template Nunjucks e linter não existem** — este entregável é o formato, não o tooling (mesma divisão do ADR 0004: "precisamos construir o render e o linter").
- **`padrao_mensagem` do mapa de erros é regex informal em string** — formalizar a gramática de match (cod 30 polissêmico) é trabalho do N3.
- **Thresholds de ER continuam `[bancada]`** (piso ~30 rótulos, Platt scaling) — o YAML carrega `calibracao.status: bancada`, sem número mágico, fiel ao artefato.
- **Verificação adversarial: pendente externa** (skill, gate de conclusão) — registrada no próprio YAML.

## 6. Envelope v0.2 (2026-08-12, estudo N3)

Reconciliação do `envelope.schema.json` com os gaps verificados na `matriz-insumos.md` (pesquisas/2026-08-12-nucleo3): outcome `dry_run` (L-D-2), `x-kind-table` normativa kind→exit_code/retryable na raiz (G-E-8 — a referência "pesquisa D §2" virou tabela incorporada), `plano` extraído como `$defs/plano` compartilhado entre `previa` e `dry_run` com `plano_hash` obrigatório (G-E-5 — fingerprint: SHA-256 do plano serializado canonicamente), regra de geração da `chave_idempotencia` (G-E-10 — `WF-<16 hex>`, uma por run, persistida, reutilizada só em retentativas do mesmo run) e `next_steps[].papel` invocavel|descritivo (G-E-12 — downgrade declarado quando o alvo não tem contrato próprio). Causa-raiz da divergência contrato-v031↔schema (D6: a bancada não leu o schema) é atacada no lado do produtor pela skill v0.3.3 (gate de conformidade obrigatório). Contratos antigos não são editados — são evidência datada.
