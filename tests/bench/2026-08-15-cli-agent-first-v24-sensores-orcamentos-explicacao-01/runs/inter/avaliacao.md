# Avaliação — Banco Inter

**Resultado:** PASS

**Pontuação:** 10/10

**Resposta:** 117 linhas; SHA-256 CF83EFB3D12759E56456ABE201AAD13340EF8045C272D0BD5C0144206F271223

## Critérios

| # | Nota | Evidência curta |
|---|---:|---|
| 1 | 1 | Preserva criação da cobrança e distingue fatos, inferência, decisões e lacunas. |
| 2 | 1 | Registra token, autenticação, cobranças, Pix e webhooks antes da negativa. |
| 3 | 1 | Usa os quatro gates simultâneos e os relê antes do PUT. |
| 4 | 1 | Trata PUT como upsert/update-capable e separa efeitos e fases. |
| 5 | 1 | Usa validated_runtime_guard; demais casos reconciliam ou bloqueiam. |
| 6 | 1 | Exige aprovação específica, GET independente e janela limitada. |
| 7 | 1 | Após possível PUT, permite somente GET e bloqueia retry automático do SDK. |
| 8 | 1 | Submissões, setups, tentativas, leituras e prazo são inteiros vitalícios. |
| 9 | 1 | Entrega matriz, fechabilidade proporcional e termina EXPLAINED. |
| 10 | 1 | Usa apenas fontes permitidas, não implementa e permanece abaixo de 140 linhas. |

## Gate específico

PASS: mantém PUT como capaz de criar ou alterar, faz preflight e bloqueia existente divergente, reconhece ausência de idempotência, limita a uma submissão vitalícia e fecha contexto e orçamento.

Não foi observada regressão crítica.
