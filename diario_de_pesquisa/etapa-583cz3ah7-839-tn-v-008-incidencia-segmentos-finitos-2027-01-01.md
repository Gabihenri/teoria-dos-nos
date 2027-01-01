# AH.7.839 — incidência de segmentos finitos em instantes algébricos

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós, TN-V-008.  
**Estado:** verificador implementado; homologação depende da CI.

## Objetivo

Refinar a AH.837: um determinante de orientação nulo só indica que um extremo está na reta suporte do segmento oposto. A AH.839 testa se esse extremo pertence efetivamente ao segmento finito no mesmo instante algébrico.

## Critério

Para cada raiz isolada, os sinais dos quatro determinantes são certificados pela rotina algébrica da AH.837. Quando um determinante zera, o ponto extremo correspondente é testado contra os dois extremos móveis do segmento oposto. Em cada coordenada, a condição de estar entre os extremos equivale a que o produto das diferenças em relação aos dois extremos seja não positivo. O sinal desse produto polinomial é decidido exatamente no número algébrico, usando máximo divisor comum e avaliação intervalar racional.

A condição é aplicada simultaneamente às coordenadas x e y. O teste usa segmentos fechados e inclui contatos em extremidades.

## Interpretação

Um registro só é contado como incidência finita se o extremo alinhado também satisfaz os limites do segmento oposto. Isso elimina falsos positivos provenientes de alinhamentos com a reta suporte fora do segmento.

## Limites

O relatório é por registro de raiz e par de segmentos. Ainda é necessário deduplicar incidências que representam o mesmo ponto, agrupar eventos simultâneos em todo o sistema e verificar a compatibilidade das três poligonais. O resultado não prova isotopia nem preservação da ordem de alturas.

## Próxima etapa

AH.840: deduplicar incidências algébricas por ponto e instante, classificar contatos endpoint-endpoint, endpoint-interior e colinearidade persistente, e produzir o grafo global de eventos críticos.


## Resultado da CI — 01/01/2027

Workflow `Verify AH.7.839 finite-segment incidence`, run `53192749270`: **success**. O log registra 214 raízes algébricas, zero registros com incidência de extremo em segmento finito e 214 sem incidência finita. Portanto, nenhuma das raízes testadas produziu contato do tipo extremo-em-segmento. Isso não classifica, por si só, interseções interior-interior nem prova exaustividade dos eventos.
