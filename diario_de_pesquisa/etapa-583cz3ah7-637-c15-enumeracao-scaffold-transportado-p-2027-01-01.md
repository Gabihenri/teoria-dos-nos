# AH.7.637-C15 — enumeração com o *scaffold* de hiperplanos transportado por P

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente (CI `53077039992`, job `164357734066`).

## Objetivo

Separar a discrepância de AH.636 de uma possível falha do transporte afim, construindo a enumeração independente no domínio (P([0,1]^4)) com a família de hiperplanos efetivamente transportada por P.

## Construção

Um hiperplano de origem (n\cdot x=k/2), sob (y=Px), transforma-se em ((P^{-T}n)\cdot y=k/2). O verificador:
1. recupera o *scaffold* finito de M2 (eixos coordenados e normais das linhas de H2);
2. aplica (P^{-T}) aos normais, mantendo os níveis correspondentes;
3. acrescenta as oito faces do paralelepípedo (P([0,1]^4));
4. enumera retas e subdivide os segmentos com aritmética racional exata;
5. compara a enumeração independente com a imagem por P dos segmentos de M2.

## Resultado

A CI confirmou:
- (det(P)=-1) e (P^{-T}) integral;
- 6 famílias de normais transportados;
- 1.086 segmentos na enumeração M2 de origem;
- 1.086 segmentos transportados;
- 1.086 segmentos na enumeração independente com o *scaffold* transportado;
- igualdade exata: **sim**, com 0 ausentes e 0 adicionais.

## Interpretação e limites

A igualdade confirma a covariância exata da enumeração finita quando o *scaffold* de hiperplanos é transportado corretamente por (P^{-T}). Em conjunto com AH.636, explica a discrepância anterior: o *scaffold* padrão de M3 não coincide com o *scaffold* transportado de M2.

**Verificado computacionalmente:** igualdade das listas finitas de segmentos levantados no paralelepípedo adaptado, para o *scaffold* transportado.

**Não demonstrado:** equivalência topológica global dos sistemas no toro, completude de todos os estratos, estrutura de faces de dimensão superior e mapas de colagem.
