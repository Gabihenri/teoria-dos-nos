# AH.7.667 — convenção compartilhada de sinal orientado e leis de transformação

**Data:** 18/12/2026  
**Branch:** \`main\`

## Objetivo

Centralizar o sinal orientado de um cruzamento usado pelos verificadores geométricos R1, R2 e R3, e provar por testes exatos como esse sinal se comporta sob reversões de orientação e transformações do plano.

## Definição comum

Para vetores tangentes orientados \(v_o\) da strand over e \(v_u\) da strand under:
\[
\varepsilon=\operatorname{sgn}\det(v_o,v_u).
\]

Implementação única:
- \`scripts/oriented_crossing.py\`
- função \`determinant_sign(over_start, over_end, under_start, under_end)\`.

Os três módulos geométricos passaram a chamar essa função:
- \`verify_reidemeister_r1_geometry.py\`;
- \`verify_reidemeister_r2_geometry.py\`;
- \`verify_reidemeister_r3_geometry.py\`.

A função conserva a aritmética exata dos argumentos, incluindo \`Fraction\`; não introduz tolerâncias numéricas.

## Leis de transformação

Se \(R\) reverte somente a orientação de uma strand, um dos vetores muda de sinal:
\[
\det(-v_o,v_u)=-\det(v_o,v_u),\qquad
\det(v_o,-v_u)=-\det(v_o,v_u).
\]
Reverter ambas preserva o sinal:
\[
\det(-v_o,-v_u)=\det(v_o,v_u).
\]

Para uma transformação linear \(T\) do plano:
\[
\det(Tv_o,Tv_u)=\det(T)\det(v_o,v_u).
\]
Logo:
- \(\det(T)>0\): preserva o sinal;
- \(\det(T)<0\): inverte o sinal;
- \(\det(T)=0\): degenera o cruzamento e produz determinante zero.

Uma rotação de quarto de volta e uma escala positiva preservam o sinal. Uma reflexão troca o sinal.

## Testes adicionados

\`scripts/tests/test_oriented_crossing.py\` cobre oito casos:
1. sinal inicial positivo;
2. reversão apenas da strand over;
3. reversão apenas da strand under;
4. reversão das duas strands;
5. rotação de quarto de volta;
6. reflexão;
7. escala positiva;
8. tangentes paralelas, com determinante zero.

Os testes usam coordenadas racionais exatas.

## Escopo e interpretação

A convenção é agora centralizada e os três verificadores a compartilham. A lei de transformação decorre da identidade determinantal acima. O sinal não é um invariante absoluto sob qualquer mudança de representação: depende da orientação das duas strands e da orientação do plano. Em particular, uma reflexão ou reversão isolada troca o sinal; isso não é falha do verificador, mas comportamento matemático esperado.

A etapa não altera os certificados geométricos específicos, não produz isotopia ambiente parametrizada e não decide equivalência de tangles arbitrários.

## CI

A suíte compartilhada foi incorporada ao workflow \`verify-oriented-tangle-transcription.yml\`, incluindo os paths de push/pull request e a execução dos oito testes novos. **CI aprovada:** workflow **Verify oriented tangle transcription #58**, execução `50208251923`, job `154846026269`; log confirma `Ran 72 tests` e `OK`, job concluído com `success`.
