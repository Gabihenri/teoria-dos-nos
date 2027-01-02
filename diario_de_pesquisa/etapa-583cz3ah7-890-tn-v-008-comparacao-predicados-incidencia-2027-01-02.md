# AH.7.890 — comparação exata dos predicados de incidência

**Data:** 02/01/2027  
**Escopo:** comparar, nos mesmos eventos algébricos e segmentos, o critério por produto escalar de AH.856 com o critério coordenado de AH.841.  
**Estado:** verificação implementada; homologação condicionada à CI.

## Motivação

AH.856 identifica cinco pontos geométricos de incidência finita, enquanto AH.841 classifica 214 registros de raízes sem interseção em segmentos finitos. A AH.889 confirmou a reprodução dos dois resultados, sem resolver a divergência.

## Método

O novo verificador reutiliza a enumeração algébrica comum e, em cada incidência colinear, avalia os dois predicados no mesmo intervalo isolador e com os mesmos índices de segmentos:
- produto escalar $(P-U)\cdot(P-V)\leq 0$;
- teste coordenado de AH.841, com produto das diferenças não positivo em cada coordenada.

Os resultados são impressos por par de fios, índices, intervalo e rótulo do extremo. Nenhum dos verificadores-fonte é alterado.

## Limites

A equivalência dos predicados, se confirmada, não reconcilia por si só a enumeração das raízes nem a agregação dos registros. A AH.854 permanece aberta; não se afirma nascimento/desaparecimento de cruzamentos nem isotopia ambiente adicional.
