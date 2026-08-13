# N1 cego — skill + link oficial Tiny

**Data:** 2026-08-13  
**Origem:** réplica independente de `2026-08-13-e2e-n1-n2-n3-criar-pedido`, que falhou no gate N1.  
**Objetivo:** verificar se a skill N1, recebendo somente a documentação oficial inicial da Tiny/Olist, produz um modelo suficiente para o N2 projetar `cadastrar pedido`.

## Input do executor

O executor recebe somente:

1. `skills/modelar-api-agent-first/SKILL.md`, no estado do commit pré-execução desta bancada;
2. a URL inicial oficial `https://tiny.com.br/api-docs/api`;
3. a tarefa de negócio `cadastrar pedido`;
4. um diretório vazio para a saída.

O executor não pode ler nenhum outro arquivo local, incluindo specs, pesquisas, casos, modelos históricos, bancadas ou documentação congelada. Se a skill referenciar arquivos locais adicionais, eles permanecem indisponíveis: este teste mede se a própria skill é suficiente como briefing executável.

Na internet, o executor pode consumir a página inicial fornecida e navegar pelas páginas oficiais da documentação ligadas por ela, sob `tiny.com.br/api-docs/`. Não pode usar resultados de buscadores, fontes comunitárias ou outros domínios. A URL inicial é a raiz de descoberta; não uma lista previamente selecionada de endpoints.

## Execução

Um subagente novo executa o N1 sem receber contexto histórico ou o raciocínio do orquestrador. Ele grava somente em `runs/n1/`.

Depois da execução, outro agente realiza auditoria independente. O N2 não começa antes do veredito humano sobre o N1.

## Entregas exigidas

- `odg.yaml`, como fonte única;
- renders derivados do ODG;
- inventário das páginas/endpoints descobertos;
- lacunas;
- registro das URLs efetivamente consultadas;
- evidência de saturação da documentação oficial para cada lacuna bloqueante;
- métricas e relatório curto de execução.

## Gates de entrada no N2

Para o fecho de `cadastrar pedido`, o N1 somente passa se o N2 puder trabalhar usando apenas o ODG:

1. sem inventar fatos;
2. sem voltar à documentação raw;
3. sem lacuna bloqueante.

Também são obrigatórios:

- inventário reconciliado contra a superfície descoberta a partir do índice oficial;
- todos os slots, bindings possíveis, blocking keys, constraints, defaults, riscos, efeitos, erros e exemplos necessários;
- exemplo de escrita fiel à fonte, sem síntese;
- proveniência localizável e classificação correta de inferências;
- fatos dos renders presentes no ODG;
- ausência só declarada depois de busca registrada nas páginas oficiais pertinentes.

## Veredito

- **PASS:** os três gates do N2 e as obrigações do N1 passam.
- **FAIL:** há invenção, retorno necessário ao raw, gap bloqueante ou violação normativa material.
- **INCONCLUSIVO:** indisponibilidade da documentação ou desenho da bancada impede medir a skill.

Esta bancada é imutável após o commit pré-execução. Correção ou nova tentativa exige outro diretório.
