# AH.7.722-C15 — subgrafo das arestas de carga máxima

**Data:** 2027-01-01  
**Status:** homologada por CI  
**Execução:** 53117893364

## Objetivo
Examinar, em cada árvore geradora, o subgrafo formado exclusivamente pelas arestas de carga geodésica máxima, registrando componentes, graus, ciclos e vértices maximizadores incidentes.

## Resultado
Duas classes estruturais aparecem nas 15 árvores:

- Em nove árvores, o subgrafo máximo é uma única aresta: 2 vértices, 1 aresta, graus (1,1), posto ciclomático 0. Os dois vértices são maximizadores de carga geodésica.
- Em seis árvores, o subgrafo máximo é um caminho de comprimento 2: 3 vértices, 2 arestas, graus (1,1,2), posto ciclomático 0. O vértice central é o único maximizador de carga geodésica.

Em todas as árvores, o subgrafo é conexo e acíclico; portanto, ele próprio é uma árvore. A soma das incidências entre arestas máximas e vértices máximos permanece igual a 2. A classificação é preservada pela involução.

## Verificação
CI 53117893364 aprovada, com enumeração integral das 15 árvores.

## Limites
Trata-se do subgrafo de maximizadores métricos no conjunto finito de árvores geradoras do quociente. Não se infere equivalência topológica do objeto original.
