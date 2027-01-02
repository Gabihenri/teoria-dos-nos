# AH.7.890 — comparação exata dos predicados de incidência

**Data:** 02/01/2027  
**Escopo:** comparar, nos mesmos eventos algébricos e segmentos, o critério por produto escalar de AH.856 com o critério coordenado de AH.841.  
**Estado:** diagnóstico executado; 214 comparações, 10 divergências reproduzíveis; nova CI pendente após atualização do teste.

## Motivação

A versão inicial da AH.856 identificava cinco pontos geométricos; após a correção, AH.856 valida quatro pontos geométricos de incidência finita, enquanto AH.841 classifica 214 registros de raízes sem interseção em segmentos finitos. A AH.889 anterior falhou por manter expectativas numéricas obsoletas; o commit `d819381` atualizou as expectativas, ainda aguardando nova CI.

## Método

O novo verificador reutiliza a enumeração algébrica comum e, em cada incidência colinear, avalia os dois predicados no mesmo intervalo isolador e com os mesmos índices de segmentos:
- produto escalar $(P-U)\cdot(P-V)\leq 0$;
- teste coordenado de AH.841, com produto das diferenças não positivo em cada coordenada.

Os resultados são impressos por par de fios, índices, intervalo e rótulo do extremo. Nenhum dos verificadores-fonte é alterado. Resultado da execução anterior: 214 incidências examinadas; o produto escalar aceitou 10, o teste coordenado aceitou zero; 10 divergências. Isso identifica o critério escalar como insuficiente, mas não resolve a reconciliação dos livros.

## Limites

A equivalência dos predicados, se confirmada, não reconcilia por si só a enumeração das raízes nem a agregação dos registros. A AH.854 permanece aberta; não se afirma nascimento/desaparecimento de cruzamentos nem isotopia ambiente adicional.
