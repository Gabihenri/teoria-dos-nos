# AH.7.704-C15 — contagem de árvores geradoras do quociente

**Data:** 2027-01-01  
**Status:** homologada por CI  
**Execução:** 53110837351

## Objetivo
Calcular exatamente o número de árvores geradoras do grafo quociente de AH.702, usando o Teorema da Árvore de Kirchhoff.

## Dados e resultado
O quociente tem 6 vértices e 7 arestas, com diagonal da matriz laplaciana [3,2,2,2,2,3]. O determinante de um cofator laplaciano, calculado por eliminação de Bareiss (aritmética inteira sem frações intermediárias), é **15**. Portanto, o quociente possui exatamente 15 árvores geradoras.

## Limites
A contagem é um invariante combinatório do grafo finito quociente. Não constitui invariante topológico do objeto original e não resolve equivalência topológica ou torção de Whitehead.
