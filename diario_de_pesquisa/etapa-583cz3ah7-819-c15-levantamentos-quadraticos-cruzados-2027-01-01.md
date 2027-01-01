# AH.7.819-C15 — levantamentos cruzados dos dados quadráticos

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Objetivo

Testar se as isometrias de emparelhamento (A,B) entre
M2 e M3, observadas na AH.818 no quociente livre do centro,
preservam também os dados de quadrados q que classificam
a extensão central de classe dois.

## Critério

Para cada isometria (A,B) de β, procurar U∈GL(2,F₂) e
F∈M₂(F₂) tais que, na decomposição centro = T⊕F₂²,
C(t,f)=(Bt+Ff,Uf) satisfaça

q_M3(Au)=C(q_M2(u)) para todo u∈F₂³.

Para cada solução, formar o cochain h a partir de
Δ(u,v)=f_M3(Au,Av)+C f_M2(u,v), e verificar a identidade
de homomorfismo em todos os pares dos grupos finitos
de classe dois, cada um com 2^7 elementos.

## Limites

O teste é feito para k=1,2,3 e para os modelos codificados.
Mesmo uma isomorfia dos quocientes finitos não estabelece
isomorfia integral dos normalizadores N_v, nem cisão da
extensão integral, nem identificação topológica com C15.
