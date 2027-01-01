# AH.7.805-C15 — equivalência afim abstrata das fibras de twists

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Pergunta

As fibras A₂,A₃ de AH.802, embora diferentes nas coordenadas
originais, são equivalentes sob mudanças independentes de
coordenadas em τ_r e τ_s?

## Método

Cada direção V_i≤F₂⁶⊕F₂⁶ tem projeções sobrejetivas
nos dois fatores e dimensão 9. Seus núcleos laterais
K_r={(x,0)∈V_i} e K_s={(0,y)∈V_i} têm dimensão 3.
Escolher bases desses núcleos e três pares complementares
(x_j,y_j) constrói bases dos dois F₂⁶. Mapear as bases de
M2 nas de M3 define F,G∈GL(6,F₂), com
(F×G)(V₂)=V₃. Translações enviam a origem afim de A₂
à origem de A₃.

O verificador constrói explicitamente F,G e as translações,
e confirma a igualdade das fibras de 512 pontos.

## Interpretação

Se aprovado, isso prova equivalência afim abstrata sob
GL(6,2)×GL(6,2), mas não prova que F,G venham de mudanças
admissíveis de geradores, automorfismos dos grupos ou
equivalências topológicas.

## Limites

O resultado se restringe à reflexão e U_r fixados em AH.802.
A equivalência abstrata não decide cisão integral nem Wh(C15).
