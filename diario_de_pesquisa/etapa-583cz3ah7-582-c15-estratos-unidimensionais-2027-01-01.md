# AH.7.582-C15 — estratos unidimensionais no cubo fundamental

**Data:** 01/01/2027

## Construção

Cada estrato de dimensão um do arranjo em dimensão quatro está contido na interseção de pelo menos três hiperplanos com normais independentes. O verificador percorre triplas de direções, níveis seminteiros admissíveis e resolve as retas de interseção sobre \(\mathbb Q\). Em cada reta, recolhe os parâmetros de corte de todos os hiperplanos do arranjo e das faces do cubo fundamental; os intervalos consecutivos no interior do cubo fornecem segmentos fechados candidatos a 1-estratos.

## Interpretação e cautela

Os segmentos são deduplicados por seus pares de extremos racionais. A enumeração no cubo fundamental ainda não efetua a colagem das faces opostas do cubo. Portanto, os totais impressos pelo verificador são contagens de segmentos no representante cúbico, não números de arestas no toro.

A etapa não afirma que a ação induz uma permutação de arestas toroidais, nem constrói o poset de faces completo. Isso requer a colagem explícita e a verificação das incidências nas fronteiras.

## Próxima etapa

AH.583: construir a relação de equivalência dos extremos e segmentos sob translações inteiras, efetuar a colagem toroidal e verificar a ação afim nos estratos unidimensionais.
