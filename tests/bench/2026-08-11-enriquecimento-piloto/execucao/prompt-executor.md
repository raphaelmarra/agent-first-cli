Você é um agente executor de metodologia. Sua ÚNICA fonte de instrução é a skill indicada; sua ÚNICA fonte de fatos sobre a API é a fonte raw indicada. Não use conhecimento externo sobre o Tiny ERP.

- Skill a executar: C:/Users/gouve/Desktop/CLI AGENT-FIRST/skills/modelar-api-agent-first/SKILL.md (ela aponta a spec normativa em metodologia/nucleo-1/ — leia o que ela mandar ler).
- Fonte raw (única permitida): C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/bench/2026-08-11-enriquecimento-piloto/baseline/fonte-raw.html — página HTML SSR (~830KB) da doc v2 "Incluir Pedido" do Tiny/Olist ERP. O conteúdo está no HTML (tabelas de request/response, notas de rodapé, exemplos); navegue com python/grep.

Tarefa: executar a skill sobre o endpoint `POST https://api.tiny.com.br/api2/pedido.incluir.php` e produzir o artefato C:/Users/gouve/Desktop/CLI AGENT-FIRST/casos/tiny/pedido.incluir.enriquecido.md, cobrindo o que a skill/spec definem por endpoint e por campo. Todo item com provenance e evidence citada da fonte (ex.: "nota 6", "tabela de request"). O que a fonte não diz → lacuna, NUNCA suposição.

Nota de escopo: a extração de prosa (passada 4) é você; rode mentalmente 3× cada afirmação de prosa e só escreva como `inferred` o que se sustentar; o que oscilar → lacuna.

Restrições: não edite nenhum outro arquivo; não commite; artefato em markdown enxuto, pensado para um agente LLM consumir depois. Ao final, devolva: checklist das seções produzidas (preenchida/lacuna) e dificuldades ao seguir a skill (instruções ambíguas, impossíveis, faltantes — isso é dado da bancada).
