# AH.7.625-C15 — reconstrução de incidências de extremidade no quociente finito

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após CI 53073904739 (success), no escopo finito declarado.

## Questão

AH.624 mostrou que extremos, orientação e multiplicidade recuperam a família de intervalos orientados. Esta etapa testa se, preservando também a identidade da aresta de origem e o slot de extremidade, é possível reconstruir a incidência de extremidades no quociente toroidal finito.

## Dados

Cada registro enriquecido contém:
- identificador da aresta enumerada;
- slot de extremidade (0 para o primeiro extremo, 1 para o segundo);
- coordenada racional do ponto extremo;
- direção canônica da classe de suporte.

A classe de vértice no quociente é obtida pela aplicação `torus_point` já utilizada na auditoria AH.611. As incidências são agrupadas por essa classe, preservando o par (aresta, slot).

## Critérios

O verificador compara a reconstrução com a tabela de incidências independente produzida a partir da enumeração de arestas. Exige igualdade exata dos multiconjuntos por vértice e retenção dos dois slots quando uma aresta tem ambos os extremos na mesma classe de vértice (laço no quociente).

## Limites

A igualdade certifica a reconstrução das incidências para a enumeração finita AH.583. Não demonstra que a enumeração contém todas as arestas geométricas possíveis, nem determina links de vértices completos ou mapas de colagem CW globais.

## Classificação

**Em verificação computacional:** reconstrução exata do multiconjunto finito de incidências de extremidade no quociente.  
**Em aberto:** completude global do conjunto de arestas e reconstrução da estrutura topológica completa.
