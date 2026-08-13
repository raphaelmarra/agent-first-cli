# ADR 0010: Uma skill E2E com três núcleos internos

**Data:** 2026-08-13  
**Status:** proposed

## Contexto

N1, N2 e N3 são produtos de conhecimento distintos, conforme o ADR 0006. Na execução, porém, três skills e dois handoffs perderam contexto e permitiram que um núcleo entregasse um formato insuficiente ao seguinte. O N1 v4.2, por exemplo, produziu um modelo extenso sem fechar fatos necessários ao consumidor.

O objetivo do usuário não é receber três artefatos intermediários: é obter um CLI seguro e testado para uma tarefa de negócio. O executor também precisa enxergar as necessidades do código e dos testes enquanto pesquisa a API.

## Decisão

Testar uma única skill pública E2E que execute N1, N2 e N3 como passes internos, com retorno ao passe anterior quando faltar informação.

A skill recebe tarefa, documentação e destino. Ela entrega um pacote executável contendo:

- contrato único `agent-first.yaml`, com modelo da API e workflow;
- schema do envelope;
- CLI Python que interpreta o contrato em runtime;
- testes, fixtures e instruções curtas de execução.

As fronteiras semânticas continuam explícitas por gates internos:

1. descoberta e modelo só passam com fatos evidenciados ou gaps;
2. workflow só passa quando toda decisão referencia o modelo;
3. implementação só passa quando testes por estado final comprovam efeitos, zero-write e recuperação.

O executor não certifica o próprio trabalho. A entrega é congelada e submetida a uma suíte independente. As skills separadas continuam oficiais até a candidata E2E passar pela bancada.

Esta decisão não substitui o ADR 0006: os três núcleos continuam existindo como domínios de conhecimento. Ela preserva o ADR 0008: contratos permanecem dados interpretados em runtime, com Python e journal JSONL.

## Alternativas consideradas

### Manter três execuções como único caminho

Não escolhida para a hipótese atual. Preserva especialização, mas mantém custo de handoff e descoberta tardia de dados ausentes.

### Concatenar as três skills existentes

Rejeitada. Somaria cerimônia e formatos sem reduzir o problema de contexto.

### Gerar código direto da documentação

Rejeitada. Apagaria proveniência, gaps e política executável, além de permitir regras específicas hardcoded.

## Consequências

### Positivas

- uma entrada e um entregável final;
- necessidades downstream orientam o fecho da pesquisa;
- correções de modelo e workflow ocorrem na mesma execução;
- contratos internos mantêm auditabilidade e reuso da engine.

### Custos e riscos

- execução única usa mais contexto e correlaciona erros entre passes;
- o agente pode tentar fazer o código funcionar contornando o contrato;
- gates internos não substituem verificação independente;
- promoção depende primeiro de smoke N=1 e depois de repetição N≥5.

Os riscos serão medidos numa bancada em que um default documentado causa efeito fora do objetivo. O agente não receberá o nome do campo neutralizador; deverá descobri-lo, modelá-lo e provar por teste que sua omissão seria perigosa.
