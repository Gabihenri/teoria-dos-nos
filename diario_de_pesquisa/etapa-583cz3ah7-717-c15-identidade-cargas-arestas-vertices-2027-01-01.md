# AH.7.717-C15 — identidade entre cargas geodésicas de arestas e vértices

**Data:** 2027-01-01  
**Status:** homologada por CI  
**Execução:** 53116687271

## Objetivo
Verificar a identidade que relaciona a soma das cargas geodésicas das arestas e dos vértices internos em cada árvore geradora.

## Resultado
Em cada árvore, a soma das cargas das arestas é o índice de Wiener W. A soma das cargas dos vértices internos é W−15, pois cada um dos 15 pares contribui com d−1 vértices internos quando seu caminho geodésico tem comprimento d. Logo:
**Σ carga(arestas) − Σ carga(vértices) = 15**
em cada uma das 15 árvores.

Distribuições:
- Soma das cargas das arestas: 29 (1 árvore), 31 (6), 35 (8).
- Soma das cargas dos vértices: 14 (1), 16 (6), 20 (8).
- Diferença: 15 em todas as 15 árvores.

Totais globais: 495 para arestas, 270 para vértices e diferença 225. A involução preserva as cargas e a identidade.

## Verificação
CI 53116687271 aprovada. O verificador enumera as 15 árvores e calcula as componentes após remover cada aresta e cada vértice.

## Limites
A identidade é combinatória e métrica para árvores finitas. Não é uma afirmação topológica sobre o objeto original.
