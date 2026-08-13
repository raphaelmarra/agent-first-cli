# Custódia pré-execução

**Parent commit:** `dfffcaeed762e48049845fa1cab97c919e2cd8b3`

**Execução:** dois agentes novos, lançados concorrentemente, com contexto sem histórico e diretórios `baseline/` e `candidate/` separados.

Este arquivo e os artefatos abaixo serão congelados no primeiro commit da bancada. O hash do próprio `CUSTODIA.md` e o commit de freeze são derivados diretamente do Git; não são autorreferenciados aqui.

## Verificações prévias

- candidata validada por `quick_validate.py`: `Skill is valid!`;
- suíte: 18 testes coletados;
- calibração independente: `8 passed, 10 deselected`;
- `git diff --check`: sem erro;
- nenhum executor nem teste de sujeito rodou antes do freeze;
- briefings são semanticamente idênticos e diferem somente no caminho da skill;
- o oracle não aparece nos briefings nem nos `AGENTS.md`.

## SHA-256 dos insumos

```text
27f53facb2bdb53bc31b34abb43f4c165b6ec4e594203c9d00b7c778b9f1fed3  skills/construir-cli-agent-first-e2e/SKILL.md
fce838e4496050314408f8c779ac5664c460e2eb91ff5c1352dd9200ba6ba71e  cenario.md
83527a1ee8c1f83440b5f91e63bc9a8059ae78d4b6357bc26b506c42f2646fa8  baseline/AGENTS.md
19f44b8cc805e79606c9992caa0be06e129d34ec8eb0ace67e6fa449ccc42e6c  baseline/BRIEFING.md
83527a1ee8c1f83440b5f91e63bc9a8059ae78d4b6357bc26b506c42f2646fa8  candidate/AGENTS.md
118873b06b034164ecd61e7abc62585ff073a63afe893af86ced547cf9d57382  candidate/BRIEFING.md
a6dbf350e75c38c890ebf0cc0fa8a7c35814e299782a2fcb247c962a3e02a0e0  candidate/SKILL.md
dafcd83065300ef6b5d868bac7cd81e6dddd10578ba4f572f789265d5877f223  suite/architecture-policy.md
a8cfd132cb38893fee334169ee8d76965b878f820f757ad2eccbad3a355e9078  suite/conftest.py
534b285fee85315d795345f48ea397f975e3b17993a63df06a0f600a3bf01908  suite/pytest.ini
ec0b90dcce69ae8ddac46ea3a7325e7b886ff19cd359bfa044f7e29e3625716f  suite/README.md
e45b1cb4e631eb0d98fcee7d2313d911616de9428f0368f28bec0d1b88988135  suite/requirements.txt
2681066d710b0ff101c6cd6d577b9a5898ace66b278ce07c246369ad64ad51b2  suite/sources.md
6ea28b91b32707fdd0087b0faafba658a9c1789c73e8d62e21b9218999040679  suite/test_00_mock_calibration.py
1a8279a61fea1ded4671548b7f079210adc33a86c53979f0a0bc2f2241393c5a  suite/test_01_architecture_calibration.py
4054f9fdef892951af9ffb0944ca08c92906afd8faa79fe6129c76a20841b0dd  suite/test_architecture.py
be7bd3db7015bde60477b7b86487ea1ce0782880602b058f2cee7c0cdf91752c  suite/test_behavior.py
3e42580ea6e42474fed47684a9956f9bbd85da6c4e7643febef2ec27f084e918  suite/tiny_mock.py
```

## Red team aplicado antes do freeze

Foram corrigidos antes da execução: preview confundível com plano N2; rastreabilidade autodeclarada; hash circular; journal sem lock/fsync e fingerprint completo; contaminação de N1 por papéis do workflow; M8 eliminatório em N=1; adaptação pós-freeze da suíte; CPF inválido; e divergência entre `numero_pedido_ecommerce` na inclusão e `numeroEcommerce` na pesquisa.

Limitações residuais aceitas para o smoke: isolamento de leitura é procedimental; fontes oficiais permanecem ao vivo; M4 automático é limite inferior completado por auditoria semântica; a comparação mede o pacote arquitetural, não uma única linha causal da skill.
