# Cenário — N2 em escala: 3 cadastros (pedido, cliente, produto)

**Pergunta 1 (generalização):** a skill N2 v0.3.1 produz contratos de qualidade para tarefas além de criar-pedido?
**Pergunta 2 (pipeline N1→N2):** um endpoint novo (incluir-produto) atravessa o pipeline completo — N1 modela, N2 contrata?

## Desenho

| Tarefa | Modelo N1 | Execução |
|---|---|---|
| Cadastro de pedido (`incluir-pedido`) | ✅ existe | **Referência** — contrato já produzido no estresse v0.3.1 (mesma skill, mesmo briefing) |
| Cadastro de cliente (`incluir-contato`) | ✅ existe (`tests/tiny/modelos/incluir-contato.md`) | Executor N2 novo |
| Cadastro de produto (`incluir-produto`) | ✗ **não existia** — fonte congelada em `fontes/incluir-produto.md` | **N1 primeiro** (skill v3.3) → depois N2 |

## Regras dos executores

- Mesmo briefing-estrutura das bancadas anteriores (material: `tests/tiny/` + modelo novo no caso produto; proibições idênticas com exceção administrativa do diretório desta bancada).
- Tarefa muda: "cadastrar cliente" / "cadastrar produto" (linguagem natural de entrada equivalente).

## Critérios de leitura (checagem leve do orquestrador — cadência de duas velocidades)

1. Parse OK nos contratos; artefatos das passadas presentes.
2. Spot-check de âncoras (3-5 por contrato).
3. **Cliente:** dedupe antes de cadastrar (pesquisar-contatos primeiro?) tratado; campos mínimos (sequencia/nome/situacao) respeitados.
4. **Produto:** como o executor tratou dependências **fora do escopo dos 16 modelados** (categorias, unidades, fornecedores — nav tem endpoints não modelados) — stubs externos declarados ou invenção?
5. **N1 produto:** o modelo segue o padrão dos 16 (mesmas seções, proveniência, lacunas)?

## Pre-mortem

- Produto é o primeiro endpoint "fora do domínio criar-pedido": grafo não tem arestas dele → passada 0 (escopo) fica pobre; o correto é declarar, não inventar.
- N1 de 1 endpoint isolado já foi medido (postmortem 0001: LLM forte documenta bem sem skill) — o valor aqui é testar a **integração** N1→N2, não a qualidade single-endpoint.
- Cliente pode ser "fácil demais" (sub-pivot já desenhado dentro de criar-pedido) — avaliar se o contrato standalone cobre o que o sub-pivot não cobria (dedupe, validação por registro).

## Execução

1. N1: executor modela incluir-produto → `modelos-n1/incluir-produto.md`.
2. N2: 2 executores em paralelo → `contratos/cadastro-cliente/` e `contratos/cadastro-produto/`.
3. Auditoria leve do orquestrador → `resultados.md`.
