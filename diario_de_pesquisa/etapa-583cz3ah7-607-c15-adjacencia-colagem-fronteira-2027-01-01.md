# AH.7.607-C15 — incidência e adjacência sob colagem da fronteira

**Data:** 01/01/2027

## Objetivo

Auditar a relação entre pedaços de segmentos que encontram faces opostas do cubo fundamental e podem tornar-se incidentes após a identificação toroidal.

## Método

Cada segmento enumerado é mantido como registro independente, com extremos, vetor de deslocamento levantado e direção primitiva. Os extremos são projetados módulo \(\mathbb Z^4\). Preservam-se duas posições de incidência por segmento, inclusive quando os extremos representam a mesma classe toroidal.

Para pares distintos de segmentos, enumeram-se encontros de extremos na mesma classe toroidal quando pelo menos um representante está na fronteira do cubo. Exigem-se direções primitivas não orientadas coincidentes; assim obtêm-se candidatos a adjacência colinear na colagem. A ação afim é testada sobre o conjunto de classes de extremos.

## Interpretação

O resultado é um grafo de candidatos a adjacência entre pedaços enumerados. Um encontro de extremos no toro e alinhamento colinear são condições necessárias para concatenar, mas não suficientes para declarar uma aresta maximal: é preciso verificar continuidade do suporte levantado, ausência de cruzamento/interseção intermediária e cobertura exata dos intervalos.

## Limites

A etapa não concatena automaticamente os pedaços nem prova que a lista finita contém todos os pedaços do arranjo. Não constrói um 1-esqueleto CW global nem um poset completo. A preservação afim das classes de extremos não substitui a verificação da ação sobre cada candidato de adjacência.

## Próximo passo

AH.608: verificar a compatibilidade da relação de adjacência com a involução afim, preservando os slots de incidência e distinguindo adjacências genuínas de coincidências de extremos com deslocamentos incompatíveis.
