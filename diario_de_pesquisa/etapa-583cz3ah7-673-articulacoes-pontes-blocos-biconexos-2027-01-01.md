# AH.7.673-C15 — pontos de articulação, pontes e blocos biconexos

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente.  
**Verificador:** `verificadores/ah7673_c15_articulation_block_decomposition.py`  
**CI:** `53091651442` — sucesso.

## Objetivo

Examinar a estrutura interna da componente conexa principal dos grafos bipartidos de incidência de AH.671, por meio de pontos de articulação, pontes e decomposição em blocos biconexos.

## Resultados

| Invariante da componente principal | Transportada | Padrão |
|---|---:|---:|
| Nós | 144 | 183 |
| Arestas | 581 | 768 |
| Pontos de articulação | 0 | 1 |
| Pontes | 0 | 1 |
| Blocos biconexos | 1 | 2 |

Na família padrão, o único ponto de articulação é um nó do tipo vértice, de grau 7. A decomposição apresenta um bloco de 182 nós e 767 arestas, além de um bloco de 2 nós e uma aresta, correspondente à ponte.

Na família transportada, a componente principal é biconexa: não há pontos de articulação nem pontes, e todo o grafo principal constitui um único bloco biconexo.

## Consequência

A diferença estrutural é mais forte do que a diferença de tamanho: a componente principal transportada é biconexa, enquanto a componente principal padrão possui uma separação por articulação e uma ponte. Isso fornece um certificado combinatório explícito de não isomorfia entre as componentes principais.

## Limites

A análise incide sobre o grafo bipartido finito de incidência definido em AH.671, construído com hiperplanos deduplicados e vértices de posto quatro. Biconexidade do grafo de incidência não deve ser confundida com conexidade ou propriedades topológicas do complemento do arranjo geométrico.

**Conclusão:** AH.673-C15 homologada computacionalmente. A componente principal transportada é biconexa; a padrão contém um ponto de articulação e uma ponte.
