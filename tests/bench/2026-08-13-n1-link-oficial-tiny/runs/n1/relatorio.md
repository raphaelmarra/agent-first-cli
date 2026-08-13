# Relatório de modelagem — cadastrar pedido

## Veredito

O fecho funcional está modelado para montar um pedido, resolver cliente/produto/vendedor/lista de preços, consultar possíveis duplicatas por número e-commerce e obter o pedido criado pelo ID retornado. O endpoint de escrita possui risco, semântica, erros, constraints e exemplo JSON concreto da fonte. A serialização externa é mostrada pela fonte, mas o request completo permanece em lacuna porque o exemplo oficial usa `<pedido>...</pedido>`.

Há três efeitos colaterais importantes documentados apenas na prosa: inclusão automática de cliente ausente, criação de marcador por descrição inexistente e criação de intermediador pelo par nome+CNPJ ausente. Todos foram registrados como arestas `writes` com confiança 0,5 e permanecem lacunas até validação dinâmica.

## Bloqueios para operação totalmente determinística

- A API não documenta idempotência nem a unicidade de `numero_pedido_ecommerce`.
- O exemplo diverge da tabela em `frete_por_conta` (`E` versus `R`/`D`).
- Ações corretivas por código de erro e o `Content-Type` exato não são documentados.
- O corpo form-encoded completo com o JSON escapado não é fornecido pela documentação.
- Resolução de e-commerce, natureza de operação, depósito, marcador e intermediador não tem endpoint diretamente referenciado no manual de inclusão.
- O vocabulário de municípios está fora da documentação local, e `forma_frete` depende do cadastro da conta.

## QA

Checklist do endpoint de escrita: aprovado. Releitura de estabilidade em três rodadas: estável para as notas de prosa. Amostra relida: `pedidos.incluir`, `contatos.pesquisar` e `produtos.pesquisar`. Auditoria adversarial: pendente externa.

O `odg.yaml` é a fonte única; os documentos em `renders/` são derivados e não devem ser editados à mão.
