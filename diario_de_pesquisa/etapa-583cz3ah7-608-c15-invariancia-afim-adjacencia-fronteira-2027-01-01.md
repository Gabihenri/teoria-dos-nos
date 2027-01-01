# AH.7.608-C15 — invariância afim da adjacência de fronteira

**Data:** 01/01/2027

## Objetivo

Verificar se a involução afim preserva os candidatos de adjacência colinear produzidos pela colagem da fronteira, mantendo a informação dos slots de incidência.

## Método

Os registros de segmentos são identificados por extremos módulo \(\mathbb Z^4\), direção primitiva não orientada e deslocamento levantado a menos de sinal. A transformação afim induz uma correspondência entre os registros. Para cada segmento, determina-se se a orientação dos extremos é preservada ou invertida; essa decisão induz a permutação dos slots 0 e 1.

A relação de adjacência é reconstruída a partir de encontros de extremos na mesma classe toroidal, com pelo menos um representante na fronteira e direções primitivas coincidentes. Compara-se a relação original com sua imagem afim, tratando cada adjacência como par não ordenado de incidências (registro, slot).

## Critério

A correspondência de segmentos deve ser bijetiva e a relação de adjacência, incluindo slots de incidência e classe do vértice de junção, deve coincidir com sua imagem.

## Limites

O teste é restrito aos segmentos e candidatos enumerados. Preservar a adjacência candidata não prova que a concatenação seja geometricamente válida em toda a vizinhança, nem certifica arestas maximais ou a completude do 1-esqueleto toroidal.

## Próximo passo

AH.609: distinguir encontros de extremos com deslocamentos levantados compatíveis de encontros que coincidem apenas módulo \(\mathbb Z^4\), e filtrar candidatos falsos de concatenação.
