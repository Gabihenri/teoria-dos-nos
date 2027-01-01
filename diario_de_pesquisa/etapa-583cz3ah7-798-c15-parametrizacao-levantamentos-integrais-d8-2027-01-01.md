# AH.7.798-C15 — parametrização integral dos levantamentos individuais D8

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Objetivo

Substituir a busca |U_ij|≤2 da AH.796 por uma descrição
paramétrica dos levantamentos individuais dos geradores r,s
do quociente D8 nos modelos M2/M3, k=1.

## Resultado estrutural a verificar

Para cada gerador g∈{r,s}, a compatibilidade quadrática
modulo 2 determina um único dado central residual (B,U₂,F),
com U₂=I e F=0. A elevação integral do bloco livre é uma
matriz U∈GL(2,Z) que reduz a I módulo 2, isto é, U∈Gamma(2).
Os seis parâmetros τ∈F₂⁶ representam os twists centrais
discretos. A fórmula exact_lift constrói a elevação a partir
de (U,τ), incluindo as correções de meio-quadrado necessárias.

Assim, o espaço de levantamentos individuais é parametrizado
por Gamma(2)×F₂⁶ para cada gerador. As relações de seção
acoplam os parâmetros de r e s e ainda precisam ser resolvidas.

## Limites

A parametrização de levantamentos individuais não classifica
os pares (R,S) que satisfazem R⁴=S²=(SR)²=1. Não conclui
cisão nem não-cisão da extensão integral. O estudo permanece
nos modelos auxiliares, sem identificação com a colagem
topológica original C15.
