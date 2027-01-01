# AH.7.805-C15 — equivalência afim abstrata das fibras de twists

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53142206795, job verify, etapa Verify affine coordinate equivalence.

## Resultado

Foram construídas explicitamente matrizes invertíveis
F,G∈GL(6,F₂) que enviam a direção V₂ à direção V₃:
\[
(F\times G)(V_2)=V_3.
\]
Os núcleos das projeções laterais têm dimensão 3 em ambos
os modelos. As translações afins que levam A₂ a A₃ são:
\[
\delta_r=(0,0,0,0,0,0),\quad
\delta_s=(0,0,1,0,0,1).
\]
Assim, a transformação
\[
(\tau_r,\tau_s)\mapsto
(F\tau_r+\delta_r,\;G\tau_s+\delta_s)
\]
leva exatamente os 512 pontos de A₂ aos 512 pontos de A₃.

CI 53142206795: sucesso; foram verificados F,G invertíveis,
a igualdade das direções transformadas e a igualdade exata
das fibras afins.

## Interpretação

A diferença observada na AH.803 não é um invariante sob
mudanças independentes arbitrárias de coordenadas GL(6,2)
nos dois blocos de twists. As fibras são abstratamente
equivalentes como espaços afins com decomposição em dois
fatores de dimensão seis.

## Limites

Não se demonstrou que F,G sejam induzidas por mudanças
admissíveis de geradores, automorfismos dos grupos, nem por
equivalências topológicas. Logo, a equivalência é apenas
linear-afim abstrata no espaço de parâmetros da fibra
específica da AH.802. Não classifica outras fibras e não
decide cisão integral nem Wh(C15).
