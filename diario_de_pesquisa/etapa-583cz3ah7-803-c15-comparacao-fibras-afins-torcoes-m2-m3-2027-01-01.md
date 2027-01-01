# AH.7.803-C15 — comparação das fibras afins de twists M2/M3

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53141627443, job verify, etapa Verify affine twist fiber comparison.

## Resultado

Para a reflexão X e U_r=T fixados em AH.802, os conjuntos
válidos de twists são subespaços afins A₂,A₃⊂F₂¹² com:
- |A₂|=|A₃|=512, dimensão afim 9;
- direções V₂,V₃ distintas (V₂≠V₃);
- dim(V₂+V₃)=12, logo V₂+V₃=F₂¹²;
- |A₂∩A₃|=64=2⁶, interseção afim de dimensão 6;
- as projeções de cada V_i sobre os blocos τ_r e τ_s têm
  dimensão 6 (ambas são sobrejetivas em cada fator F₂⁶).

Origens afins:
- M2: (0,0,0,0,0,0,0,0,0,1,0,0);
- M3: (0,0,0,0,0,0,0,0,0,0,0,0).

CI 53141627443: sucesso. As dimensões e interseção foram
calculadas por enumeração exata dos conjuntos de 4096 pares.

## Interpretação

As fibras têm a mesma cardinalidade e projeções completas
em cada conjunto de seis coordenadas, mas não são o mesmo
subespaço afim. Suas direções geram todo F₂¹² e se intersectam
em dimensão 6. Isso evidencia uma diferença estrutural entre
as condições de levantamento nos modelos M2 e M3, mesmo
para os mesmos blocos livres.

## Limites

Tudo permanece restrito à reflexão e U_r escolhidos em AH.802.
Não se generaliza para outras reflexões, outros U_r, ou todas
as seções integrais. A cisão global e Wh(C15) permanecem
sem decisão.


## Errata metodológica — AH.824

As fibras A₂,A₃ comparadas nesta etapa são conjuntos
de soluções apenas da relação SRSR=1, não conjuntos de
seções D8. AH.824 verificou que, nos blocos fixos de
AH.802, não há levantamentos individuais satisfazendo
R⁴=1 ou S²=1. As contagens, dimensões, projeções e
interseção afins continuam corretas para a equação
isolada, mas a interpretação como comparação de
seções é retirada. CI 53152377342.
