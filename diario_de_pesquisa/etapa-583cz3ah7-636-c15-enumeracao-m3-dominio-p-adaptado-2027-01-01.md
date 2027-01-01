# AH.7.636-C15 — enumeração independente de M3 no paralelepípedo adaptado

**Data:** 01/01/2027  
**Estado:** implementação registrada; aguardando CI.

## Objetivo

Comparar a família finita de segmentos M2 transportada por P com uma enumeração independente das retas e segmentos de M3 recortados no domínio P([0,1]^4). Esta etapa responde à lacuna explicitada em AH.635: o transporte de uma família não certifica que a enumeração adaptada independente recupere exatamente a mesma família.

## Método

O domínio é descrito pelas desigualdades 0 ≤ P^-1 x ≤ 1, coordenada a coordenada. O verificador constrói as famílias de hiperplanos do arranjo de M3, intersecta triplas independentes para obter retas candidatas, recorta cada reta pelas oito faces do paralelepípedo e subdivide nos hiperplanos do arranjo e nas faces de fronteira. Toda a aritmética é racional exata.

A saída é comparada segmento a segmento com a imagem por P da enumeração de M2 no cubo padrão, sem reduzir previamente os segmentos a descritores toroidais que poderiam ocultar diferenças de levantamento.

## Limites

O cálculo cobre a família finita de direções e níveis definida pelo enumerador AH.583 e o domínio fundamental especificado. Não certifica, por si só, a completude de todos os estratos do arranjo infinito no toro, a estrutura de faces de dimensão superior, os mapas de colagem nem equivalência topológica global. A conclusão depende da aprovação da CI e deve ser interpretada estritamente no recorte finito.

## Classificação

**Em verificação computacional:** igualdade exata entre a enumeração independente de M3 no paralelepípedo e o transporte da enumeração de M2.

**Em aberto:** completude global do arranjo no toro e certificação da estrutura de colagem.
