# AH.7.630-C15 — invariância sob mudanças lineares racionais de coordenadas

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após CI aprovada (run `53074847241`, job `164350639636`).

## Questão

A relação de candidatos definida por raios opostos permanece inalterada quando os vetores tangentes são submetidos a mudanças lineares racionais invertíveis?

## Método

Para cada modelo finito AH.583, o grafo local de AH.628 é construído e comparado após aplicar à componente vetorial de cada germe cinco matrizes racionais invertíveis: a identidade e quatro cisalhamentos inteiros elementares de determinante 1. Os rótulos de vértice e as identidades (aresta, slot) são mantidos fixos. A igualdade das assinaturas rotuladas dos grafos é exigida exatamente.

## Justificativa

Uma transformação linear invertível preserva colinearidade e o sinal da proporcionalidade entre vetores: se v=c u, então A v=c A u. Portanto, a distinção entre raios iguais, opostos e não colineares deve ser preservada. O teste computacional verifica a implementação para a família explícita de matrizes listada.

## Limites

O teste não cobre mudanças não lineares, não verifica a ação sobre o espaço quociente nem estabelece equivalência topológica dos grafos imersos. Os rótulos dos vértices são mantidos fixos; a conclusão é restrita à representação racional de dimensão quatro e às matrizes ensaiadas.

## Classificação

**Verificado computacionalmente:** invariância sob a família finita de mapas lineares racionais invertíveis especificada (CI `53074847241`).  
**Demonstrável algebricamente:** preservação da relação de proporcionalidade e do sinal do fator por qualquer transformação linear invertível, desde que aplicada aos vetores no mesmo espaço.  
**Em aberto:** compatibilidade com transformações induzidas no quociente e com equivalências topológicas globais.
