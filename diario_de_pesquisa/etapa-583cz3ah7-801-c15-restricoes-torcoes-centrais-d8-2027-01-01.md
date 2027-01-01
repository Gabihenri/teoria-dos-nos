# AH.7.801-C15 — restrições dos twists centrais em D8

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Objetivo

Fixar um par de blocos livres U_r=U_s=T, com
T=[[1,0],[1,1]], e calcular exatamente quais pares de twists
centrais τ_r,τ_s∈F₂⁶ satisfazem a relação acoplada
SRSR=1, mantendo os blocos finitos B_r,B_s determinados
pelos geradores do quociente nos modelos M2/M3, k=1.

## Método

Para cada um dos 64 twists de r e 64 twists de s, construir
os levantamentos integrais pela fórmula exact_lift e testar
a igualdade de automorfismos em todos os geradores da
apresentação integral. O conjunto de soluções é então
testado para verificar se, após translação por uma solução
base, forma um subespaço afim de F₂¹².

## Limites

O cálculo fixa apenas U_r=U_s=T, isto é, X=U_sU_r=I.
Não classifica outras involuções X nem os demais U_r no coset.
O resultado é uma fibra específica do espaço de seções, não
uma classificação global nem decisão da cisão integral.
