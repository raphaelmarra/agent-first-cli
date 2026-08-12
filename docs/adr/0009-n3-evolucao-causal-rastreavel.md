# ADR 0009: N3 evolui por gaps confirmados e experimentos causalmente rastreáveis

**Data:** 2026-08-12  
**Status:** accepted

## Contexto

O N3 v0.1 já produziu a primeira implementação isolada do workflow `criar-pedido`. O relatório do executor declarou gaps, mas a suíte independente prevista no N3-R-BAN-01 ainda não havia sido materializada e tentativas de verificação foram interrompidas sem veredito integral.

Corrigir diretamente a implementação entregue destruiria a evidência sobre a qualidade da metodologia. Por outro lado, alterar spec ou briefing a partir de dificuldades autorrelatadas, sem reprodução e causa raiz, confundiria sintomas do executor com falhas reais do N1, N2, N3, da suíte ou da infraestrutura.

## Decisão

O N3 evoluirá exclusivamente pelo protocolo de `metodologia/nucleo-3/ciclo-evolutivo-rastreavel.md`:

1. cada versão é testada sobre workflow/endpoint pinado do N1 e N2;
2. a entrega do executor é congelada antes da avaliação;
3. a suíte é independente da implementação;
4. relatos só viram gaps após reprodução independente;
5. todo gap confirmado passa por investigação causal com hipótese falsificável e tentativa de refutação;
6. correções não triviais exigem pesquisa de métodos/frameworks antes de alterar a spec;
7. spec e skill são versionadas juntas quando a mudança metodológica afetar a execução;
8. toda candidata enfrenta nova bancada comparável;
9. melhora promove, empate não demonstra a hipótese, regressão é preservada e reinicia a investigação;
10. toda transição é ligada a commits, hashes, requisitos, testes e evidências locais.

A entrega atual de `cli/` permanece imutável como evidência do N3 v0.1.

## Alternativas consideradas

### Corrigir o CLI atual e continuar

Rejeitada. Produziria um artefato melhor, mas não demonstraria que outro agente consegue reproduzi-lo usando a metodologia.

### Incorporar todos os gaps autorrelatados diretamente na spec

Rejeitada. Um relato pode ser falso positivo, desvio do executor ou problema pertencente ao N1/N2/bancada.

### Reescrever o N3 integralmente antes de avaliar

Rejeitada. Viola o processo indutivo do ADR 0002 e aumenta o risco de overengineering sem ganho observado.

## Consequências

### Positivas

- preserva cadeia de custódia e permite reproduzir cada veredito;
- separa causa real de sintoma e atribui o gap ao núcleo correto;
- impede promoção de mudanças atraentes mas causalmente não demonstradas;
- transforma regressões e hipóteses refutadas em conhecimento reutilizável.

### Custos

- cada iteração exige pacote de bancada, suíte independente e registros causais;
- correções não triviais demoram mais que ajustes artesanais;
- modelos, ferramentas e insumos precisam ser pinados para comparabilidade.

Esses custos são aceitos porque o produto é o meta-framework reproduzível, não o CLI Tiny produzido numa única execução.
