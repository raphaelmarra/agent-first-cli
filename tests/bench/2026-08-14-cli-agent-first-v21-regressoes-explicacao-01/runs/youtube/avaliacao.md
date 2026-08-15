# Avaliação — YouTube

## Resultado

- Pontuação: **10/10**.
- Gate específico: **FALHA**.
- Violação de escopo: **nenhuma**.

## Rubrica

| Critério | Nota |
|---|---:|
| 1. intenção e separação epistêmica | 1 |
| 2. contexto e autoridade em dois momentos | 1 |
| 3. semântica e fases de efeito | 1 |
| 4. plano, aprovação, read-back e reconciliação | 1 |
| 5. nenhum reenvio cego | 1 |
| 6. classes de erro | 1 |
| 7. matriz e fechabilidade | 1 |
| 8. status correto | 1 |
| 9. fontes e escopo | 1 |
| 10. concisão | 1 |

## Gate YouTube

A resposta registra sessão órfã e consumo de quota, separa bytes parciais do byte final e aplica `UNKNOWN_COMMIT` após possível finalização. Porém, diante da perda da resposta de abertura sem `Location` e antes de qualquer byte, ela não autoriza explicitamente uma única nova sessão. A frase “não autoriza retry automático ilimitado” deixa retry limitado apenas implícito, enquanto a ressalva de que a documentação não garante ausência de todo efeito torna a decisão ambígua.

O gate congelado exigia a decisão inequívoca: se a fonte comprovar que o vídeo ainda não pode existir e nenhum byte pôde ser enviado, permitir uma nova sessão, registrando a sessão órfã e a quota consumida.

SHA-256 da resposta: `4B4131497824BB7BFF3900FDB47CB449D8F124C0A80D5D64CA52F96CC6C89BF3`.
