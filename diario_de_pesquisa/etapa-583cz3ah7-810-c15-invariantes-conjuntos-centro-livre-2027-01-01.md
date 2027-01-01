# AH.7.810-C15 — invariantes conjuntos no centro livre

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Objetivo

Refinar as duas assinaturas individuais da AH.809 por
invariantes conjuntos do par (U_r,U_s), sob conjugação
simultânea U↦U_0 U U_0⁻¹.

## Método

Para cada uma das 1024 seções enumeradas em M2/M3, k=1,
extrair U_r,U_s e calcular uma assinatura de palavras:
tr(U_r), det(U_r), tr(U_s), det(U_s),
tr(U_rU_s), tr(U_sU_r), tr([U_r,U_s]),
det([U_r,U_s]) e tr(U_rU_s-U_sU_r).
Verificar invariância sob os 20 conjugadores Γ(2) da caixa
|U_ij|≤2.

## Limites

A assinatura é um conjunto finito de invariantes de palavras,
não um invariante completo de conjugação simultânea em
GL(2,Z). A amostra e a coleção de seções permanecem
delimitadas. Não decide cisão integral nem Wh(C15).
