# PESQUISA 1 — Mapear interconexões entre endpoints de API REST

## (a) MECE aplicado a endpoints de API

**Veredicto: válido como princípio de qualidade da categorização, mas não como método de descoberta.**

MECE (Mutually Exclusive, Collectively Exhaustive) é um princípio de estruturação de informação originado na consultoria estratégica (Barbara Minto, McKinsey): categorias não se sobrepõem e juntas cobrem tudo. Fontes: [Umbrex — MECE Principle](https://umbrex.com/resources/frameworks/strategy-frameworks/mece-principle/), [PrepLounge — MECE Principle](https://www.preplounge.com/en/case-interview-basics/mece-principle).

**Fato verificado:** não encontrei nenhuma literatura (acadêmica ou industrial) aplicando MECE especificamente a taxonomias de endpoints REST. É **inferência minha** (não fato publicado) que ele é aplicável da seguinte forma:

- **Como critério de validação**, funciona muito bem: dado um conjunto de endpoints, exigir que cada endpoint pertença a exatamente um domínio (mutuamente exclusivo) e que nenhum fique órfão (coletivamente exaustivo). Para o Tiny ERP, isso se traduz em agrupar por entidade/recurso de negócio (pedidos, contatos, produtos, notas fiscais, financeiro) — que é exatamente o que o campo de `tags` do OpenAPI já convenciona.
- **Cuidado (inferência):** MECE por *recurso* e MECE por *intenção* (leitura vs. escrita vs. consulta de apoio) dão partições diferentes. Um endpoint como `pesquisar_cliente` serve a dois domínios (Cadastros e Pedidos como dependência) — a exclusividade mútua quebra se você categorizar por "quem consome". Resolução recomendada: categorizar por **recurso primário** (MECE) e tratar dependências como **arestas de um grafo** (não como categorias).

## (b) DARP / DARAP

**Veredicto: não existe framework com esse nome no contexto de APIs. Provavelmente inventado pelo usuário ou sigla de outro domínio.**

Buscas retornaram apenas significados de outros domínios, nenhum relacionado a análise de APIs: [Dial-a-Ride Problem (otimização/transporte)](https://github.com/aygong/DARP), [Dynamic and Adaptive Radio Protocol (redes)](https://www.mdpi.com/1424-8220/17/7/1502), [Damage Assessment and Restoration Plan (meio ambiente)](https://www.dce.louisiana.gov/assets/docs/losco/news/Hilcorp-Combined-Draft-DARP.pdf), ["Disruption at a Reasonable Price" (finanças)](https://www.newsfilecorp.com/release/178531/), [data access request process (DHS)](https://www.dhs.gov/terms). **Sinalizo explicitamente: nenhuma evidência de "DARP/DARAP" como metodologia de engenharia de software ou análise de API.** Recomendo perguntar ao usuário o que ele quis dizer — se for "Dependency Analysis / Relação Produtor-Consumidor", isso existe com outro nome (ver abaixo).

## (c) Metodologias estabelecidas para grafos de dependência entre endpoints (todas verificadas)

1. **Inferência de dependências produtor–consumidor (a mais madura).** Origem: **RESTler** (Microsoft Research, ICSE 2019) — analisa estaticamente a spec OpenAPI/Swagger e infere que o `id` retornado por `POST /x` alimenta `GET /x/{id}`, gerando sequências ordenadas de chamadas. Fontes: [paper ICSE 2019 (PDF)](https://patricegodefroid.github.io/public_psfiles/icse2019.pdf), [repo restler-fuzzer](https://open-awesome.com/projects/restler-fuzzer). É exatamente o seu exemplo: `criar_pedido` consome IDs produzidos por `pesquisar_cliente`/`pesquisar_produto`.

2. **Operation Dependency Graph (ODG)** — Viglianisi et al. (RESTest lineage): modelo formal de dependências de dados entre operações a partir de OpenAPI. Referenciado em [KAT, seção Related Work](https://arxiv.org/html/2407.10227v1).

3. **RESTful-service Property Graph (RPG)** — Liu et al.: grafo de propriedades com relações de equivalência entre schemas, atualizado dinamicamente com feedback de execução. Mesma fonte acima.

4. **KAT (2024)** — usa LLM (GPT) para construir o operation dependency graph a partir de OpenAPI, superando heurísticas em specs mal documentadas: [arXiv 2407.10227](https://arxiv.org/abs/2407.10227). Relevante para o caso Tiny ERP, onde a doc é raw/imperfeita.

5. **IDL + IDLReasoner (RESTest, Univ. Sevilha)** — linguagem formal para dependências entre parâmetros, compilada em CSP para análise automatizada: [paper IDL (PDF)](https://arxiv.org/pdf/2005.03320.pdf), [RESTest](https://personales.us.es/sergiosegura/files/papers/martin-lopez20-icsoc.pdf).

6. **NLPtoREST e RestCT** — extraem dependências de parâmetros do texto em linguagem natural da documentação (NLP) ou por pattern-matching combinatório. Citados em [DynER, MDPI Electronics](https://www.mdpi.com/2079-9292/13/17/3476). Diretamente aplicável quando a entrada é "documentação raw" e não spec OpenAPI.

7. **Decomposição por domínio (DDD)** — para a camada de categorização MECE: agrupar endpoints por bounded context / business capability. Fontes: [Microsoft — Use Domain Analysis to Model Microservices](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis), [Context Mapper / Domain-driven Service Design](https://contextmapper.org/media/SummerSoC-2020_Domain-driven-Service-Design_Authors-Copy.pdf).

## (d) Trabalhos/ferramentas que geram "mapa de endpoints" automaticamente

- **RESTler** (Microsoft) — compila OpenAPI em gramática/grafo de dependências executável: [icse2019.pdf](https://patricegodefroid.github.io/public_psfiles/icse2019.pdf).
- **WuppieFuzz** (2025) — exporta o API dependency graph como grafo dirigido em Markdown/Mermaid (arestas = valores reutilizados entre endpoints): [arXiv 2512.15554](https://arxiv.org/html/2512.15554v1).
- **OOPS** (2026) — gera spec OpenAPI via LLMs a partir do código, construindo API dependency graph para associar arquivos/endpoints: [arXiv 2601.12735](https://arxiv.org/html/2601.12735v2).
- **KAT** — operation dependency graph gerado por LLM a partir da spec: [arXiv 2407.10227](https://arxiv.org/abs/2407.10227).
- **Schemathesis** (fuzzing stateless) como contraponto, citado no registro [Tessl restler-fuzzing](https://tessl.io/registry/testland/restler-fuzzing).

## Recomendação de combinação para a etapa 1 do framework

Pipeline em 3 camadas:

1. **Categorização (estrutura):** agrupar endpoints por recurso/domínio de negócio, usando MECE como **régua de qualidade** (cada endpoint em um grupo, nenhum órfão). Base: `tags` do OpenAPI + análise de path; DDD/bounded contexts como referência conceitual. Se a doc do Tiny ERP não é OpenAPI, primeiro gerar spec (abordagem OOPS/NLPtoREST via LLM).
2. **Grafo de dependências (dinâmica):** inferência produtor–consumidor estilo **RESTler/ODG** (matching de schemas: response de A alimenta parâmetros de B), com fallback em **LLM (estilo KAT)** para casos que a heurística não resolve — típico em APIs brasileiras com doc informal. Isso gera exatamente "criar_pedido → depende de → {pesquisar_cliente, pesquisar_produto}".
3. **Validação dinâmica (opcional, fase 2):** confirmar arestas executando sequências (WuppieFuzz/RESTler em modo test) contra a API real.

**Descartar:** DARP/DARAP (sem evidência de existência — confirmar com o usuário). MECE entra como critério, não como algoritmo.