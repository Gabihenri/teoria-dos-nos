# AH.7.636-C15 — enumeração independente de M3 no paralelepípedo adaptado

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente como auditoria negativa (CI `53076753497`, job `164356807051`).

## Objetivo

Comparar a família finita de segmentos M2 transportada por P com uma enumeração independente das retas e segmentos de M3 recortados no domínio P([0,1]^4). Esta etapa responde à lacuna explicitada em AH.635: o transporte de uma família não certifica que a enumeração adaptada independente recupere exatamente a mesma família.

## Método

O domínio é descrito pelas desigualdades 0 ≤ P^-1 x ≤ 1, coordenada a coordenada. O verificador constrói as famílias de hiperplanos do arranjo de M3, intersecta triplas independentes para obter retas candidatas, recorta cada reta pelas oito faces do paralelepípedo e subdivide nos hiperplanos do arranjo e nas faces de fronteira. Toda a aritmética é racional exata.

A saída é comparada segmento a segmento com a imagem por P da enumeração de M2 no cubo padrão, sem reduzir previamente os segmentos a descritores toroidais que poderiam ocultar diferenças de levantamento.

## Resultado da CI

A execução com aritmética racional exata produziu:
- segmentos M2 no cubo de origem: **1.086**;
- segmentos M2 transportados por P: **1.086**;
- segmentos M3 enumerados independentemente e recortados no paralelepípedo adaptado: **992**;
- igualdade exata das listas: **falsa**;
- segmentos transportados ausentes da lista M3: **960**;
- segmentos adicionais na lista M3: **866**.

A discrepância é reproduzida intencionalmente pelo verificador. A interpretação registrada no log é que o *scaffold* padrão de direções de M3 (eixos coordenados mais linhas de H3) não é a imagem por P do *scaffold* de M2. Trata-se de diferença de representação/arranjo finito, não de evidência de não-equivalência dos sistemas afins no toro nem de suas realizações topológicas globais.

## Limites

O cálculo cobre a família finita de direções e níveis definida pelo enumerador AH.583 e o domínio fundamental especificado. Não certifica, por si só, a completude de todos os estratos do arranjo infinito no toro, a estrutura de faces de dimensão superior, os mapas de colagem nem equivalência topológica global. A conclusão depende da aprovação da CI e deve ser interpretada estritamente no recorte finito.

## Classificação

**Verificado computacionalmente:** não igualdade entre as duas listas finitas de segmentos no recorte especificado; a auditoria negativa é reproduzida pela CI `53076753497`.

**Em aberto:** enumeração com o *scaffold* de direções efetivamente transportado por P, completude global do arranjo no toro e certificação da estrutura de colagem.
