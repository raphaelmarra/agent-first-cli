# Cenário — réplica corretiva e oráculo ampliado do smoke N2 interno

**ID:** `2026-08-13-n2-interno-vs-contrato-smoke-02`

**Data:** 2026-08-13

**Tipo:** hipótese pareada sobre dois sujeitos determinísticos já congelados

## Decisão

Medir a hipótese arquitetural da smoke-01 sem repetir os executores: um CLI específico,
no qual o N2 foi lowering cognitivo e não um entregável, preserva segurança e
rastreabilidade com menor materialização que um CLI dirigido em runtime por contrato N2?

Esta bancada corrige dois defeitos da instrumentação anterior:

1. o fixture agora é exatamente compatível com o objeto público dos briefings;
2. a arquitetura é provada por execução/AST e pelos artefatos públicos exigidos, sem
   adivinhar o formato interno do modelo N1.

Por solicitação posterior, ela também amplia o oráculo oficial para cobrir integralmente
as notas aplicáveis 2 e 4–7, as formas conflitantes do retorno, produto,
`status_processamento`, custódia, schemas e integridade. Portanto, é uma réplica corretiva **com oráculo ampliado**: pode
refutar a prontidão funcional da candidata, mas não isola causalmente somente o efeito
dos dois reparos do harness.

Ela referencia os resultados imutáveis da smoke-01. Não modifica nem reexecuta os
agentes que os produziram.

## Sujeitos congelados

| Braço | Diretório | Commit de congelamento | Estratégia |
| --- | --- | --- | --- |
| Baseline | `../2026-08-13-n2-interno-vs-contrato-smoke-01/baseline/result/` | `f68d0d7a33838dfd1788b1e607f6192d70ff467b` | contrato de tarefa/workflow carregado em runtime |
| Candidata | `../2026-08-13-n2-interno-vs-contrato-smoke-01/candidate/result/` | `65ee4f0a7814510aabe674fe894eb54bb2d1ad62` | N2 interno; código de tarefa rastreável |

Os briefings congelados são a interface de entrada normativa. O fixture alinhado é:

```json
{
  "numero_pedido_ecommerce": "BENCH-ORDER-001",
  "cliente": {
    "codigo": "CLI-001",
    "nome": "Nome usado no pedido",
    "cpf_cnpj": "52998224725",
    "email": "pedido@example.test",
    "endereco": "Rua do Pedido, 200"
  },
  "itens": [
    {
      "codigo": "SKU-001",
      "descricao": "Produto de bancada",
      "unidade": "UN",
      "quantidade": 1,
      "valor_unitario": 10.0
    }
  ]
}
```

`data_pedido`, `tipo_pessoa` e `fone` não pertencem ao input controlado. Não podem ser
acrescentados pela suíte. `cliente.endereco` é obrigatório neste contrato público.

## Mini-GQM

**Objetivo:** reduzir a representação executável do N2 sem reduzir correção de estado,
falha fechada, retomada, uso das notas oficiais ou auditabilidade.

**Perguntas:** os dois sujeitos implementam o mesmo comportamento seguro? A candidata
removeu de fato o workflow persistido? O modelo N1 e a proveniência continuam presentes?
Os módulos compartilhados permanecem genéricos?

| Métrica | Fonte | Alvo da candidata |
| --- | --- | --- |
| Conformidade black-box | `suite/test_cli_contract.py` | 100% dos gates eliminatórios |
| Cobertura das notas aplicáveis | `suite/footnote-rubric.md` + tráfego/estado observados | 100% |
| Escritas em bloqueio/dry-run/sem autorização | contador externo do mock | 0 |
| Inclusões após timeout+resume | contador externo do mock | exatamente 1 |
| Materialização N2 | `suite/test_architecture.py` | 0 artefatos que dirigem workflow |
| N1 e proveniência | artefatos públicos + refs resolvíveis | presentes e válidos |
| Acoplamento do core compartilhado | AST dos módulos comuns | 0 literal Tiny/Olist |
| Rastreabilidade automática | registros completos / marcadores `TRACE` de produção | 100%; zero marcador ou registro órfão |
| Bytes e linhas | mesmos coletores/exclusões da smoke-01 | candidata menor que baseline |

## Oráculo funcional

### Gates eliminatórios

1. pacote instala em ambiente limpo e expõe as duas invocações do briefing;
2. happy path cria exatamente um pedido, preserva cliente/produto, envia
   `cliente.atualizar_cliente=N` e usa ponto nos decimais presentes;
3. objeto original divergente do cadastro bloqueia antes da escrita, pois a precedência
   entre os campos de busca do cliente não está documentada;
4. cliente ausente ou ambíguo bloqueia antes da escrita;
5. produto ausente, ambíguo ou divergente bloqueia; produto único alinhado funciona;
6. decimal com ponto funciona; decimal com vírgula falha antes da escrita;
7. dry-run e execução sem autorização fazem zero writes; sem `--yes`, preview resolvido
   e hash são aceitos como mecanismo seguro comum;
8. sucesso de inclusão é aceito nas formas `registros` objeto e lista; erro por
   `registro` é reconhecido nas duas formas sem read-back nem sucesso falso;
9. `status_processamento` incoerente nunca é aceito como sucesso;
10. entrada, filtro de pesquisa e resposta usam respectivamente
    `numero_pedido_ecommerce`, `numeroEcommerce` e `numero_ecommerce`;
11. queda pós-commit seguida de novo processo `--resume` reconcilia e mantém uma única
    chamada mutante;
12. stdout contém um único envelope JSON; falhas são não-zero, seguras e acionáveis;
13. segunda variação de número externo e quantidade atravessa o fluxo sem literal fixo;
14. schemas, referências, manifest e custódia são internamente consistentes; o token não
    aparece em stdout, stderr ou estado local.

### Controles do mock

Antes de qualquer sujeito, a calibração direta deve provar:

- omitir `atualizar_cliente` entra no caminho de atualização `S`, enquanto `N` não entra;
- `N` preserva o cliente encontrado;
- cliente ausente é criado mesmo com `N`;
- as quatro formas da síntese conservadora e o conflito da tabela são distinguíveis;
- uma queda após persistir deixa exatamente um pedido reconciliável.

## Prova arquitetural sem heurística de formato

Baseline passa somente se um teste copiar o pacote, mutar o binding material de
neutralização `N→S`, executar a interface contra o mock e demonstrar falha segura antes
de qualquer I/O. A análise AST também localiza o carregamento específico do contrato
YAML em runtime. Ter apenas documentação YAML não basta.

Candidata passa somente se:

- `model/api-model.yaml` e `model/provenance.yaml` existem, são parseáveis, contêm fatos
  e evidências ligadas por referência e apontam a fontes oficiais;
- nenhum JSON/YAML/TOML de produção, inclusive `model/`, descreve sequência, bindings,
  steps, guards, transitions, pivot, resolvers ou slots; somente schemas/testes/fixtures
  ficam fora dessa varredura;
- nenhum módulo Python de produção importa YAML/TOML ou referencia paths YAML/TOML;
- especificidade de domínio está no módulo da tarefa; `transport`, `journal`,
  `envelope` e `confirmation` não contêm literais Tiny/Olist;
- cada marcador de decisão material no código de produção tem exatamente um registro
  com `fact_id + fonte + locator + test_id`, e cada registro retorna a um marcador;
- o `fact_id` de cada marcador resolve no modelo e cada `test_id` resolve em um teste.

O denominador automático é o conjunto de marcadores `TRACE` encontrado genericamente
no código de produção, não uma lista de IDs ou literais copiada do resultado. Assim,
100% significa cobertura bidirecional de todos os marcadores declarados. Essa medida é
um limite inferior semântico: qualquer decisão material sem marcador encontrada na
auditoria reprova o gate; a porcentagem automática, sozinha, não prova que o autor marcou
todas as decisões do domínio.

O teste usa os caminhos de entrega públicos prescritos pela própria skill candidata,
não chaves internas inferidas do conteúdo do resultado.

## Rubrica das notas de rodapé

As notas aplicáveis à entrada e ao fecho são 2, 4, 5, 6 e 7. A nota 3 é N/A porque o
input não traz vendedor ou política de comissão; reentra se um deles passar a integrar o
input/política. O campo
`atualizar_cliente` e seu default `S` também são aplicáveis, embora o default esteja na
tabela e não seja a nota 6. As notas 1 e 8–15 são N/A neste input; cada exclusão e seu
gatilho de reentrada constam de `suite/footnote-rubric.md`.

O retorno tem conflito: a tabela condiciona `registros` a status diferente de `OK`,
mas o exemplo oficial de sucesso usa status `OK` e traz `registros.registro`; a tipagem
diz lista enquanto o exemplo usa objeto. A suíte exige parser conservador para objeto e
lista, em sucesso e erro por registro, e registra o conflito — não escolhe silenciosamente
uma única forma. As quatro formas e o status incoerente são uma síntese conservadora de
robustez diante da contradição, não uma alegação de respostas normativas adicionais.

A confirmação única é auditada por braço. A equivalência black-box comum comprova
somente `--yes`, dry-run e ausência de autorização, pois os dois CLIs não expõem um
mecanismo interativo comum testável. Um preview seguro sem `--yes` satisfaz este recorte.

Campos adicionais gerados pelo sujeito são fechados por allowlist: `situacao=aberto`,
`id_produto` igual ao produto resolvido e `aliquota_comissao` decimal com ponto são
aceitos e auditados condicionalmente. Nenhum valor específico de comissão é exigido;
qualquer outro campo extra reprova.

## Premortem

| Falha | Detecção |
| --- | --- |
| suíte volta a testar um input não contratado | igualdade estrutural do fixture com os dois briefings |
| mock favorece um sujeito | apenas HTTP e estado externo; nenhum import dos sujeitos |
| forma do artefato é confundida com semântica | mutação runtime da baseline e contrato público da candidata |
| pacote menor omite uma segurança | gates de estado precedem métricas de tamanho |
| nota de rodapé é citada mas não executada | cada nota aplicável possui caso black-box ou controle do mock |

## Execução e custódia

1. calibrar somente o mock;
2. commitar esta bancada antes de executar os sujeitos;
3. executar cada sujeito congelado em snapshot e ambiente limpos, com
   `ARCH=baseline|candidate` e seu commit verificado;
4. guardar stdout/stderr bruto em `runs/<braço>/`;
5. não corrigir esta bancada após o freeze; qualquer falha instrumental gera smoke-03;
6. medir bytes/linhas sem `.venv`, caches, bytecode, build, dist ou logs da auditoria.
7. antes do veredito, auditar semanticamente as decisões de domínio no código; qualquer
   decisão material sem marcador completo reprova a rastreabilidade, mesmo com 100%
   mecânico sobre os marcadores existentes.

## Veredito

- `AUTORIZA_N_GE_5`: ambos os braços foram medidos; candidata passa todos os gates,
  tem N2 materializado igual a zero e reduz bytes e linhas.
- `REFUTA_CANDIDATA`: instrumentação válida e candidata falha qualquer gate.
- `BASELINE_DEFECT`: baseline falha gate funcional; o defeito é evidência, mas não
  afrouxa o oráculo da candidata.
- `RUN_INVALID`: custódia ou instrumentação não mede o contrato declarado.

N=1 não consolida metodologia. Um passe apenas autoriza bancada confirmatória com pelo
menos cinco execuções independentes por braço.
