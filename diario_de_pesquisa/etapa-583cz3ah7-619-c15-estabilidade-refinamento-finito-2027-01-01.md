# AH.7.619-C15 — estabilidade monotônica sob refinamento finito

**Data:** 01/01/2027  
**Estado:** implementação registrada; CI pendente.

## Objetivo

Investigar como a decomposição em componentes da união de intervalos muda quando se acrescentam segmentos à família finita de uma classe de suporte.

## Método

Para cada classe, fixa-se a primeira representação como âncora e constroem-se famílias encaixadas usando prefixos de tamanho 1, 1/4, 1/2, 3/4 e total (removendo checkpoints repetidos). Cada prefixo produz uma união finita de intervalos racionais.

Em cada refinamento, verifica-se:
1. cada componente anterior está contida em exatamente uma componente nova;
2. o número de componentes não aumenta;
3. a adição de intervalos pode manter componentes ou fundi-las, mas não dividir uma componente anterior.

## Interpretação

Essas propriedades são consequências esperadas da inclusão de uniões: \(U_k\subseteq U_{k+1}\). O verificador audita que a implementação concreta de alinhamento e união preserva essa monotonicidade nos dados dos modelos.

## Limites

Os prefixos são apenas uma sequência de subfamílias da enumeração disponível. A estabilidade ao atingir o último prefixo não prova que a enumeração esteja completa, nem que a partição estabilize sob a inclusão de todos os segmentos geométricos possíveis no toro.

## Classificação

**Verificado computacionalmente, condicionado à CI:** monotonicidade das componentes sob os refinamentos finitos selecionados.  
**Em aberto:** critério independente que prove completude da enumeração e eventual estabilização global.
