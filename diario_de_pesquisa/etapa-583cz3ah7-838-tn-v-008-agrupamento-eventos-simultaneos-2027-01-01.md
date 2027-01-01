# AH.7.838 — agrupamento exato de instantes algébricos simultâneos

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós, TN-V-008, sequência AH.837–838.  
**Estado:** verificador de agrupamento implementado; homologação depende da CI.

## Objetivo

Agrupar registros de raízes de determinantes de orientação que correspondem ao mesmo instante algébrico, mesmo quando surgem em polinômios diferentes e seus intervalos isolantes iniciais não são idênticos.

## Critério exato

Para cada par de registros, calcula-se o máximo divisor comum dos polinômios-fonte. Só se declara igualdade quando um intervalo isolante de uma raiz do polinômio comum intersecta os dois intervalos isolantes dos registros. A aritmética é exata e racional; intervalos meramente próximos não bastam.

Os grupos resultantes representam simultaneidade de zeros de determinantes. Eles ainda não representam automaticamente uma colisão geométrica: cada determinante pode corresponder a uma condição de alinhamento que não ocorre nos segmentos finitos.

## Limites

O agrupamento não substitui a classificação geométrica dos segmentos, a reconstrução completa da incidência de cada evento, a análise de raízes múltiplas nem a verificação da ordem de alturas. Não prova isotopia ambiente nem resolve TN-V-008.

## Próxima etapa

AH.839: combinar os grupos algébricos com os sinais certificados da AH.837 e com os parâmetros exatos de interseção dos segmentos, distinguindo simultaneidade algébrica de incidência geométrica efetiva.


## 5. Resultado CI confirmado — 01/01/2027

A CI `53192503364` (run #1) terminou com **success**. Foram agrupados 214 registros de raízes em 108 instantes algébricos distintos; 106 grupos contêm dois registros, e nenhum grupo contém mais de dois. Isso confirma a igualdade algébrica conforme o critério implementado, mas não estabelece incidência geométrica efetiva.
