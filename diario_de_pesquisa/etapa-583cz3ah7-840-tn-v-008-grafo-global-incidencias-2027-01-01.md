# AH.7.840 — grafo global de incidências finitas

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós, TN-V-008.  
**Estado:** verificador implementado; CI pendente.

## Objetivo

Combinar os resultados de AH.837–839 para agrupar incidências efetivas por instante algébrico e classificar contatos endpoint-endpoint e endpoint-interior.

## Método

O verificador reconstrói os segmentos móveis, identifica raízes de determinantes, aplica o teste exato de inclusão em segmento finito e agrupa registros por igualdade algébrica de instante, usando fator polinomial comum e raiz isolada compartilhada. Para incidências registradas, compara exatamente as coordenadas algébricas do extremo incidente com os extremos do segmento oposto, distinguindo endpoint-endpoint de endpoint-interior.

## Limites

A saída é um grafo de incidências derivado dos registros de extremos alinhados. Ela não cobre por si só eventos de interseção interior-interior que não sejam detectados como incidência de extremo, nem prova ausência de eventos não registrados. A compatibilidade topológica global, a ordem de alturas e a isotopia ambiente continuam em aberto.

## Próxima etapa

AH.841: completar o inventário de eventos interior-interior e provar a exaustividade da decomposição semialgébrica, antes de qualquer conclusão sobre isotopia.


## Resultado da CI — 01/01/2027

Workflow `Verify AH.7.840 global finite-incidence event graph`, run `53192885161`: **success**. Resultado: zero registros de incidência finita, zero agrupamentos de instantes e zero contatos classificados. O grafo vazio é consistente com AH.839; não é uma prova de ausência de todas as interseções durante a interpolação. A etapa seguinte deve classificar a condição completa de interseção de segmentos finitos em cada raiz candidata.
