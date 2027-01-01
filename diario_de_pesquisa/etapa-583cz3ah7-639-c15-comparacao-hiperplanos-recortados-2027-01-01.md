# AH.7.639-C15 — comparação exata dos hiperplanos afins recortados

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente (CI `53077246730`, job `164358404593`).

## Objetivo

Comparar os hiperplanos afins efetivamente recortados pelo domínio (P([0,1]^4)), avançando da comparação de direções de AH.638 para a comparação dos pares (normal, nível).

## Método

O verificador transporta os normais do scaffold M2 por (P^{-T}), constrói os níveis do scaffold finito especificado e retém os hiperplanos que intersectam o paralelepípedo adaptado. Em paralelo, constrói os hiperplanos do scaffold padrão M3 no mesmo domínio. A normalização identifica ((n,k)) com ((-n,-k)). As operações são exatas em aritmética racional.

## Resultado

A CI registrou:
- hiperplanos recortados do scaffold transportado: **56**;
- hiperplanos recortados do scaffold padrão M3: **30**;
- hiperplanos comuns: **3**;
- exclusivos do transportado: **53**;
- exclusivos do padrão M3: **27**.

Os três hiperplanos comuns têm normal ((0,0,0,1)), módulo sinal, e níveis (k=-2,-1,0) na convenção (n\cdot y=k/2).

## Interpretação e limites

A discrepância de AH.636 e AH.638 persiste quando se comparam hiperplanos afins recortados, e não apenas direções. Isso confirma que os níveis/offsets também diferem entre os dois scaffolds finitos.

**Verificado computacionalmente:** desigualdade dos conjuntos finitos de hiperplanos recortados no domínio especificado.

**Não demonstrado:** diferença ou igualdade de tipos combinatórios globais, equivalência de face-posets, mapas de colagem ou equivalência topológica no toro. O resultado é restrito à família finita e à convenção de níveis do verificador.
