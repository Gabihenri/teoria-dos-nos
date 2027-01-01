# AH.7.817-C15 — busca limitada de conjugação integral por Γ(2)

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Objetivo

Testar explicitamente conjugadores integrais entre os
16 pares distintos de matrizes encontrados em cada modelo
M2/M3, k=1, respeitando X≡I (mod 2).

## Método

Enumerar todas as matrizes 2×2 com entradas no intervalo
[-8,8], determinante ±1 e congruência X≡I (mod 2).
Para cada X, testar simultaneamente X A X⁻¹=A' e
X B X⁻¹=B'. Construir componentes conexas da relação
de conjugação testemunhada.

## Interpretação

Cada fusão encontrada é uma conjugação integral real,
pois o verificador apresenta um X unimodular explícito.
A ausência de conjugador dentro da caixa [-8,8]^4 não
prova não conjugação: pode haver testemunha com entradas
maiores.

## Limites

Busca limitada a entradas de módulo ≤8, à coleção de
16 pares por modelo e ao quociente livre do centro.
Não classifica órbitas integrais completas nem decide
cisão da extensão ou Wh(C15).
