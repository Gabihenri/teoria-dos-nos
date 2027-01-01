# AH.7.628-C15 — estrutura de emparelhamento dos candidatos locais

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após CI 53074175658 (success), no escopo finito declarado.

## Questão

A relação finita de pares de germes em raios opostos define um emparelhamento parcial em cada vértice do quociente, ou pode apresentar incidências com múltiplos parceiros?

## Definição operacional

Em cada classe de vértice, os germes são identificados por (aresta, slot). Dois germes distintos são ligados quando seus vetores tangentes orientados para o interior são colineares e de sentidos opostos. Obtém-se um grafo simples não direcionado sobre as incidências locais.

O grafo é um **emparelhamento parcial** precisamente quando todo vértice do grafo tem grau no máximo um. Caso contrário, há ambiguidade combinatória. Componentes conexas e histogramas de graus são registrados sem descartar incidências.

## Verificações

- unicidade das identidades (aresta, slot) por classe de vértice;
- simetria e irreflexividade da relação de candidatos;
- contagem de graus e componentes conexas;
- classificação de cada grafo local como emparelhamento parcial ou ambíguo.

## Limites

A relação de raios opostos é apenas um critério geométrico combinatório. Mesmo quando forma um emparelhamento parcial, não prova que o par corresponda a uma única aresta topológica ou a uma continuação no link completo do vértice. A enumeração continua limitada ao conjunto finito AH.583.

## Classificação

**Em verificação computacional:** estrutura de grafo e condição de emparelhamento parcial na enumeração finita.  
**Em aberto:** critérios topológicos para validar continuações e completar links locais.
