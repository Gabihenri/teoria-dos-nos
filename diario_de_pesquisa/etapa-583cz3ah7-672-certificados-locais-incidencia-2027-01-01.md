# AH.7.672-C15 — certificados locais de componentes e vizinhanças de incidência

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente.  
**Verificador:** `verificadores/ah7672_c15_local_incidence_certificates.py`  
**CI:** `53090591572` — sucesso.

## Objetivo

Refinar a distinção combinatória de AH.671 por meio de certificados locais: composição das componentes conexas, hiperplanos isolados, perfis de vizinhanças compartilhadas e ciclos de comprimento quatro.

## Resultados exatos

| Estrutura | Transportada | Padrão |
|---|---:|---:|
| Componente não trivial | 18 planos + 126 vértices | 28 planos + 155 vértices |
| Arestas na componente | 581 | 768 |
| Hiperplanos isolados | 38 | 8 |
| Vértices isolados | 0 | 0 |
| Componentes totais | 39 | 9 |
| Ciclos de comprimento 4 | 5.114 | 8.171 |

O perfil de vizinhanças compartilhadas também difere. Para cada par de hiperplanos, contou-se exatamente o número de vértices incidentes a ambos. Os histogramas completos foram registrados pelo verificador.

## Interpretação

A diferença local não se restringe à contagem global de nós e arestas: a decomposição em componentes e o número de 4-ciclos também separam os grafos. Um 4-ciclo corresponde a dois hiperplanos que compartilham dois vértices distintos.

A componente não trivial transportada contém 18 dos 56 hiperplanos; na estrutura padrão, contém 28 dos 36. Os restantes são hiperplanos isolados no grafo de incidência restrito aos vértices de posto quatro considerados.

## Limites

“Isolado” significa ausência de incidência com os vértices da lista finita usada na construção, não ausência de interseção geométrica com o domínio: AH.662–663 já mostraram que há hiperplanos excluídos do domínio. Os 4-ciclos contam incidências nesse grafo finito e não representam, por si, células ou ciclos topológicos do complemento do arranjo.

**Conclusão:** AH.672-C15 homologada computacionalmente. Os certificados locais reforçam a não isomorfia dos grafos de incidência de AH.671, sem extrapolação para equivalência topológica global.

**Registro editorial:** esta etapa também está listada no `indice-mestre.md` (commit `21a87fe2fa2a698b037d1ae270828cfbd5835883`).
