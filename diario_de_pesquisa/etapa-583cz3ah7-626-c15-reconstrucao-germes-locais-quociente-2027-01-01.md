# AH.7.626-C15 — reconstrução dos germes locais no quociente finito

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após CI 53073970138 (success), no escopo finito declarado.

## Questão

A partir dos registros enriquecidos de extremidade (identidade da aresta, slot, classe de vértice e vetor tangente orientado para o interior da aresta), é possível reconstruir a classificação local dos pares de germes em cada vértice do quociente?

## Método

Cada aresta enumerada gera dois registros:
- slot 0: classe toroidal do primeiro extremo e vetor tangente para o interior;
- slot 1: classe toroidal do segundo extremo e vetor tangente para o interior, com sinal invertido em relação ao vetor da aresta.

Os registros são agrupados por classe de vértice. Para cada par não ordenado de germes, a classificação racional distingue:
- raios opostos;
- mesmo raio;
- direções não colineares.

O resultado é comparado, vértice a vértice, com a construção direta dos germes usada em AH.613.

## Critério

A reconstrução deve reproduzir exatamente, em cada classe de vértice, a contagem dos três tipos de pares. A identidade (aresta, slot) deve permanecer única, inclusive para laços do quociente.

## Limites

O teste reconstrói os germes locais apenas da enumeração finita AH.583. Não prova que todos os segmentos incidentes possíveis foram enumerados, nem que a classificação de pares determina o link completo do vértice, a vizinhança embutida ou a estrutura CW global.

## Classificação

**Em verificação computacional:** reprodução exata das assinaturas locais por vértice a partir dos registros enriquecidos.  
**Em aberto:** completude dos links locais e reconstrução topológica global.
