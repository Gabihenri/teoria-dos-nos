# AH.7.827-C15 — classes de reflexão das testemunhas D8

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Objetivo

Comparar a classe de conjugação em Γ(2) do bloco de reflexão
da fibra malsucedida AH.802 com a classe da testemunha integral
bem-sucedida AH.825.

## Método

Para uma involução não central X∈Γ(2), a AH.826 associa
a matriz P cujas colunas são vetores primitivos dos
autoespaços +1 e −1. A classe sob conjugação Γ(2) é
determinada por P mod 2 ∈ GL(2,F₂).

Na testemunha AH.825, calculamos X_good=U_s U_r⁻¹.
Na fibra AH.802, usamos X_bad=[[3,2],[-4,-3]].
O verificador recupera os autovetores primitivos, comprova
det(P)=±1 e verifica P diag(1,−1)P⁻¹=X.

## Limites

Se os resíduos forem distintos, as duas reflexões não são
conjugadas por Γ(2), portanto a obstrução da AH.802 não
pode ser transportada à testemunha AH.825 usando somente
o núcleo residual C₀=Γ(2). Isso não classifica as outras
quatro classes nem as fibras de twists correspondentes.
