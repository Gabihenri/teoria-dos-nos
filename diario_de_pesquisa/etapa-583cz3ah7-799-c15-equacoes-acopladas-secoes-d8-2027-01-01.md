# AH.7.799-C15 — equações acopladas das seções D8

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Objetivo

Combinar os levantamentos individuais da AH.798 e impor
simultaneamente as relações do grupo diedral D8 nos casos
M2/M3, k=1.

## Equações

Escolhemos geradores r,s do quociente com
r⁴=s²=1 e srs=r⁻¹. Para levantamentos integrais R,S,
uma seção é equivalente a satisfazer:
\[
R^4=1,\qquad S^2=1,\qquad SRSR=1.
\]
A última equação é a forma multiplicativa de SRS=R⁻¹,
dado S²=1. Assim, depois de gerar todos os levantamentos
individuais da janela integral |U_ij|≤2, o verificador
testa o acoplamento exato dos parâmetros de R e S.

## Escopo

A enumeração usa as 16 matrizes U admissíveis na janela
|U_ij|≤2 em cada coset residual, combinadas com os 64 twists
τ∈F₂⁶. Logo, é uma verificação finita do sistema acoplado,
não uma solução da equação diofantina sobre o coset integral
infinito. Não permite concluir o número total de seções nem
a cisão global da extensão.

Wh(C15) permanece em aberto.
