# AH.7.813-C15 — centralizadores integrais das classes de reflexão

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53145306172, job verify, etapa Verify integral centralizers of reflection classes.

## Resultado

Para M2 e M3, k=1, as 1024 seções enumeradas foram
classificadas por assinatura conjunta. Nas duas classes
de dimensão racional 2 (256 pares em cada classe), todas
as matrizes satisfazem:
\[
A^2=B^2=I,\quad \operatorname{tr}A=\operatorname{tr}B=0,
\quad \det A=\det B=-1,\quad B=\pm A.
\]
Logo, o centralizador simultâneo integral é exatamente
\[
C_{GL(2,\mathbb Z)}(A,B)=\{I,-I,A,-A\}.
\]

Prova: A é uma involução integral com autovalores +1 e −1.
Os reticulados L_±=ker(A∓I)∩Z² são de posto 1 e primitivos.
Todo X∈GL(2,Z) que comuta com A preserva cada L_±;
como X e X⁻¹ são integrais, sua restrição a cada reticulado
de posto 1 é multiplicação por ±1. As quatro escolhas
correspondem a ±I,±A.

Na terceira classe (512 pares), a dimensão racional do
centralizador é 1; portanto o centralizador integral é
{±I}. O resultado é idêntico em M2 e M3.

CI 53145306172: sucesso para todos os 2048 pares.

## Limites

O resultado classifica os centralizadores integrais dos
pares de matrizes enumerados no quociente livre do centro,
M2/M3, k=1. Não classifica as órbitas sob todo Γ(2), nem
todos os automorfismos integrais dos grupos N_v. Não decide
a cisão integral nem Wh(C15).
