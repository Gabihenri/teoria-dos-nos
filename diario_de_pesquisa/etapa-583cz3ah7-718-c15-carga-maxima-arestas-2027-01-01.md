# AH.7.718-C15 — carga geodésica máxima das arestas

**Data:** 2027-01-01  
**Status:** homologada por CI  
**Execução:** 53116764382

## Objetivo
Classificar, em cada árvore geradora, a carga geodésica máxima de uma aresta e a quantidade de arestas que atingem esse máximo.

## Resultado
- Carga máxima 8 em seis árvores; em cada uma, duas arestas atingem o máximo.
- Carga máxima 9 em nove árvores; em cada uma, uma única aresta atinge o máximo.

Os multiconjuntos de cargas por árvore formam três classes:
- (5:2, 8:2, 9:1): oito árvores;
- (5:3, 8:2): seis árvores;
- (5:4, 9:1): uma árvore.

A involução preserva a carga máxima, sua multiplicidade e os multiconjuntos de cargas.

## Verificação
Enumeração das 15 árvores e cálculo das componentes após a remoção de cada aresta. CI 53116764382 aprovada.

## Limites
Resultados métricos e combinatórios do grafo quociente finito; não estabelecem equivalência topológica.
