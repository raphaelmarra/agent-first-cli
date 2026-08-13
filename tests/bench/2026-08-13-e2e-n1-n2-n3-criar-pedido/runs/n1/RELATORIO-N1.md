# Relatório N1 — fecho `criar-pedido`

## Resultado

Foi produzido um ODG v3.4 com os 16 endpoints congelados relevantes ao fecho de criação de pedido: resolução/criação de cliente, resolução/detalhe/estoque de produto, lista de preço, vendedor, tabelas auxiliares, inclusão/consulta/alteração do pedido e efeitos posteriores de estoque/contas.

O caminho central está modelado sem impor workflow: pesquisas produzem chaves consumidas por `tiny.v2.pedidos.incluir`; a inclusão produz `pedido.id`, consumido por obter pedido, lançar estoque e lançar contas. A documentação mostra dois efeitos laterais da inclusão: atualização do cliente por padrão e criação automática de marcador inexistente.

## Fontes consumidas

- `inputs/raw/*.md`: base de extração das 16 páginas.
- `inputs/raw/*.html`: cópia congelada para auditoria e confirmação do render Markdown oficial.
- `inputs/raw/nav-v2.txt`: inventário da navegação v2.
- `inputs/raw/llms.txt`: probe de superfície; cobre majoritariamente v3, não os endpoints api2 v2 alvo.
- `inputs/spec-n1/`: requisitos normativos das etapas 0 e 1.
- `inputs/skills/n1/SKILL.md`: roteiro executável.

## Decisões conservadoras

- Nenhuma aresta foi marcada como validada: não houve execução real da API.
- Idempotência permanece `unknown`.
- O exemplo com `<pedido>...</pedido>` de alteração foi rejeitado como placeholder e virou lacuna.
- Schemas/códigos das tabelas auxiliares foram registrados como `tabela-indocumentada`.
- Divergências de situação do pedido e tamanho do nome do cliente foram preservadas.

## QA e validação

Comandos usados ou adequados para repetir a validação local:

```powershell
uv run --with pyyaml python -c "import yaml, pathlib; p=pathlib.Path('tests/bench/2026-08-13-e2e-n1-n2-n3-criar-pedido/runs/n1/odg.yaml'); d=yaml.safe_load(p.read_text(encoding='utf-8')); print(len(d['nodes']), len(d['edges']))"
```

```powershell
uv run --with pyyaml python -c "import yaml, pathlib; d=yaml.safe_load(pathlib.Path('tests/bench/2026-08-13-e2e-n1-n2-n3-criar-pedido/runs/n1/odg.yaml').read_text(encoding='utf-8')); ids={n['id'] for n in d['nodes']}; assert all(e['from'] in ids and e['to'] in ids for e in d['edges']); assert len(ids)==len(d['nodes']); print('integridade referencial OK')"
```

Resultado observado: `YAML OK: 16 nodes, 18 edges, 15 gaps`; integridade referencial, tabela de confidence e checklist dos quatro endpoints de escrita passaram.

Amostra relida: incluir pedido, incluir contato e pesquisar produtos (3/16 = 18,75%). As afirmações de prosa dos endpoints de escrita foram rederivadas três vezes pelas âncoras congeladas; não houve oscilação. Auditoria adversarial: pendente externa.
