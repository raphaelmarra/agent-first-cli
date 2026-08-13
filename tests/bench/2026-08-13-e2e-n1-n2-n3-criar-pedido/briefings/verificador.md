# Briefing do verificador independente

Verifique o candidato congelado sem usar os autotestes do executor como oráculo.

Leia somente o `cenario.md`, os inputs congelados e as entregas N1/N2/N3. Derive as asserções da spec e dos contratos, implemente a suíte em `verificacao/suite/` e preserve toda saída bruta em `verificacao/runs/`.

Execute os cenários obrigatórios do `cenario.md`, valide todos os envelopes, compare o estado completo do mock e audite a engine por hardcode do caso Tiny. Registre cada gate como PASS/FAIL/INCONCLUSIVO e produza `resultado.md` sem corrigir o candidato.
