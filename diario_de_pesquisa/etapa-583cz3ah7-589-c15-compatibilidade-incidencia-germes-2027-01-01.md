# AH.7.589-C15 — compatibilidade entre incidência e germes tangentes

**Data:** 01/01/2027

## Objetivo

Cruzar a assinatura de famílias de hiperplanos incidentes em cada classe de extremo com os germes tangentes dos segmentos que chegam a essa classe.

Para cada germe \(d\), o verificador seleciona as normais ativas \(n\) que satisfazem exatamente \(n\cdot d=0\), calcula o posto racional desse conjunto e testa a invariância do conjunto de pares (classe de extremo, germe tangente) pela transformação afim.

## Interpretação

O posto das normais que anulam a direção fornece um teste local de compatibilidade entre o segmento e as famílias de hiperplanos que o contêm. O teste não pressupõe que todo ponto de extremo seja vértice genuíno: um segmento pode atravessar uma família adicional apenas no seu extremo.

## Limites

O procedimento não prova que os segmentos incidentes formam uma aresta maximal, não identifica automaticamente cortes artificiais de fronteira e não constrói o poset de faces. A invariância afim é uma propriedade do conjunto finito de dados enumerados pelo algoritmo, condicionada à enumeração adotada nas etapas anteriores.

## Próximo passo

Auditar separadamente as translações inteiras e as orientações dos levantamentos para determinar quando dois germes opostos pertencem à mesma reta levantada e podem ser concatenados sem lacunas ou sobreposições.
