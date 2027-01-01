# AH.7.586-C15 — relação de incidência entre extremos e segmentos no toro

**Data:** 01/01/2027

## Construção

A partir dos descritores de segmentos de AH.583, construímos uma relação de incidência entre as classes toroidais dos extremos e os descritores de segmentos. Cada segmento contribui com duas incidências de extremidade. Se os dois extremos coincidem no toro, as duas incidências são preservadas como slots distintos, evitando apagar a multiplicidade de um laço.

O verificador forma o conjunto de classes de extremos, o conjunto de descritores de segmentos e a relação de incidência. Em seguida aplica a transformação afim aos extremos e aos segmentos levantados e compara os conjuntos resultantes.

## Interpretação

O teste verifica que a relação de incidência codificada é compatível com a involução afim. A contagem de laços é reportada separadamente, pois segmentos com extremos coincidentes no toro não devem ser descartados.

## Limite

Os descritores de AH.583 representam segmentos retos levantados e identificados por translação, mas ainda não fundem automaticamente segmentos consecutivos que se tornam uma única aresta após colagem de fronteira. Assim, esta etapa constrói um grafo de incidência dos descritores enumerados, não uma decomposição celular maximal do toro. Não se afirma regularidade CW nem completude do poset de faces.

## Próxima etapa

AH.587: auditar a continuidade geométrica entre segmentos incidentes em classes de fronteira, distinguindo junções colineares que devem ser concatenadas de vértices reais do arranjo.
