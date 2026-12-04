# Padrões observados em CLIs reais

Este método nasceu do estudo de cerca de 25 CLIs de integração em produção, todos operados por agentes LLM. Eles cobrem ERP, banco, e-mail, anúncios, analytics, marketplace, redes sociais e hospedagem. Os números abaixo vêm dos manifests desses CLIs.

## Copiar

| CLI | O que copiar | Números |
|---|---|---|
| **ERP** | Nome `<dominio>.<acao>.raw`: o `.raw` é marcador, não nível. Schemas JSON 2020-12 com `additionalProperties: false`. Catálogo de erros com exit, retryable, remédio e evidência. Resolver de produto em etapas (apelido → identificador exato → nome exato → SKU parcial) que devolve `nenhum` com perguntas. | 231 operações, 51 domínios, 99% com 2 níveis |
| **Anúncios** | Agrupamento semântico limpo: `anuncios`, `campanhas`, `consulta`, `conta`, `conversoes`, `relatorios`, `segmentacao`, `sistema`. | 185 operações, 10 domínios, 100% com 2 níveis |
| **Catálogo de produtos (shopping)** | Fachadas nascidas de pedidos reais, cada uma resolvida em ≤3 chamadas. Plano selado → aprovar → reler. Help ≤2 KB. Autoteste. | 372 operações |
| **Banco** | Envelope completo com `ok`, `classe`, `dados`, `plano`, `releitura`, `paginacao`, `proximo` e `erro` (code, causa, retryable, proximo, campo). Idempotência e resolvers. | 96 operações, 2 níveis |
| **E-mail** | O catálogo e a fachada têm schema próprio: o catálogo é um comando. | 2 níveis |

## Evitar

| CLI | Defeito | Por que é ruim para LLM |
|---|---|---|
| **Marketplace** | até 10 níveis | espelha o caminho da API; o LLM se perde na árvore |
| **Analytics / tag manager** | até 6 níveis | idem |
| **Perfil de empresa em mapas** | até 7 níveis | idem |
| **Catálogo de produtos** | até 6 níveis, apesar das boas fachadas | profundidade herdada da API, não do negócio |
| **Rede social de vídeo** | 57 domínios com sufixo de verbo (`-plan`, `-apply`, `-recover`, `-verify`) | o verbo vira domínio, e o catálogo explode |
| **E-mail (versão antiga)** | intenções coladas (`encontrareler`) | nome ilegível; o LLM não infere a ação |
| **ERP (CLI paralelo)** | 2ª superfície marcada "não é para agentes" | 2 superfícies para a mesma API; mantenha 1 |

## Lição geral

- Os melhores CLIs (ERP, banco e catálogo) juntam 3 coisas: contrato de erros, plano com releitura e resolver com estados.
- Nenhum deles junta essas 3 coisas com ≤2 níveis e cobertura nativa total ao mesmo tempo. Este método junta tudo.
