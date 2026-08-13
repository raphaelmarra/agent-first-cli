# Política do verificador arquitetural

O verificador é configurado por `ARCH=baseline|candidate`. Ele não conhece nomes
de arquivos dos sujeitos e não importa módulos do resultado para inspecioná-los.
A detecção percorre arquivos de produção e usa conteúdo semântico.

## Baseline

O baseline passa somente quando há simultaneamente:

1. um artefato estruturado com semântica de contrato de tarefa/workflow; e
2. código Python que lê e decodifica JSON/YAML/TOML em runtime.

Isso distingue um contrato executado de documentação inerte. O artefato pode ter
qualquer nome e localização.

## Candidata

A candidata passa somente quando:

1. não contém artefato estruturado reconhecível como DSL do Núcleo 2/workflow;
2. contém modelo da API do Núcleo 1 com endpoint/operação e proveniência; os dois
   podem estar em artefatos separados;
3. contém rastreabilidade final ligando cada literal de domínio encontrado no
   código de produção a uma URL oficial Tiny/Olist, um locator e um teste, sem
   literal de produção órfão no conjunto detectável;
4. módulos compartilhados (`core`, `common`, `shared`, `runtime` ou `engine`) não
   contêm literais Tiny/Olist.

Um artefato é classificado como DSL somente por sinal forte: chave raiz de
workflow/contrato de tarefa, ou combinação de ao menos dois conceitos de
orquestração (`steps`, `transitions`, `confirmations`, `recovery`, `task`, etc.).
Schemas, metadados de empacotamento, testes e documentação são excluídos dessa
classificação.

Literais de domínio detectados automaticamente são os paths HTTP `*.php` e o
vocabulário de wire da API listado em `DOMAIN_WIRE_LITERALS` no teste. Essa lista
é um limite inferior reproduzível, não uma alegação de completude semântica.
Cada literal detectado precisa aparecer numa
mesma entrada/linha de rastreabilidade que também contenha:

- URL sob `https://tiny.com.br/api-docs/`; e
- locator reconhecível (`locator`, `anchor`, `section`, `fragment`, `pointer`,
  path pontuado do wire ou JSON Pointer); e
- referência de teste (`test_...`, `tests/...` ou `test-...`).

JSON e YAML são percorridos por objeto; CSV/TSV/Markdown são avaliados por linha.
Isso permite qualquer nome e formato de entregável. O arquivo opcional
`architecture-evidence.json` não é necessário nem recebe tratamento especial.

A cobertura de 100% e zero literal órfão automatizada vale para esse conjunto detectável. O fechamento
de M4 exige ainda auditoria semântica independente do pacote congelado para achar
comandos, enums, defaults, efeitos, erros ou decisões materiais que não apareçam
como literais reconhecíveis pela análise AST; qualquer achado não mapeado reprova.
Essa auditoria não pode reduzir o conjunto automático, apenas acrescentar itens.

## Limites conhecidos

A análise é estática e intencionalmente conservadora. Código gerado, literais
montados por concatenação e loaders não Python ficam para a auditoria semântica.
O shared core é reconhecido tanto por diretório (`core`, `common`, `shared`,
`runtime`, `engine`) quanto por stem (`transport`, `journal`, `engine`, `envelope`,
`confirmation`). Falso positivo deve gerar uma nova bancada: após o freeze, esta
suíte não é corrigida no lugar.
