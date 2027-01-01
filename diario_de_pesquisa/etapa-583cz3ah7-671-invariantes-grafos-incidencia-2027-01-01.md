# AH.7.671-C15 — invariantes dos grafos bipartidos de incidência

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente.  
**Verificador:** `verificadores/ah7671_c15_incidence_graph_invariants.py`  
**CI:** `53089985463` — sucesso.

## Construção

Foram construídos grafos bipartidos simples, com uma parte formada pelos hiperplanos geométricos deduplicados e a outra pelos vértices de posto quatro. Uma aresta liga um hiperplano a um vértice exatamente quando a equação racional do hiperplano é satisfeita pelo vértice.

## Resultados

| Invariante | Transportada | Padrão |
|---|---:|---:|
| Nós de hiperplano | 56 | 36 |
| Nós de vértice | 126 | 155 |
| Nós totais | 182 | 191 |
| Arestas de incidência | 581 | 768 |
| Componentes conexas | 39 | 9 |
| Maior componente | 144 | 183 |
| Hiperplanos isolados | 38 | 8 |

Os histogramas de graus também diferem. A refinamento conjunto de cores 1-WL estabilizou em seis rodadas e produziu histogramas de cores distintos.

## Consequência

Os grafos bipartidos de incidência construídos **não são isomorfos**, pois já diferem no número total de vértices e de arestas. A discrepância de componentes, graus e refinamento 1-WL fornece diagnósticos adicionais, mas não é necessária para essa conclusão.

## Ressalvas

A conclusão refere-se exatamente aos grafos finitos definidos nesta etapa: hiperplanos deduplicados e vértices de posto quatro do domínio adaptado. Não demonstra, por si só, não equivalência topológica de arranjos geométricos completos, nem classifica o comportamento fora do domínio recortado. O refinamento 1-WL é um invariante de grafo útil, mas a igualdade desse refinamento, em geral, não provaria isomorfismo.

**Conclusão:** AH.671-C15 homologada computacionalmente. As duas estruturas finitas de incidência examinadas são combinatoriamente não isomorfas.
