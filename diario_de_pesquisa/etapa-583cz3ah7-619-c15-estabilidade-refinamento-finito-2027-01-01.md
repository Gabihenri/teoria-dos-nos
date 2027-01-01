# AH.7.619-C15 — estabilidade monotônica sob refinamento finito

**Data:** 01/01/2027  
**Estado:** homologada após correção, CI 53073609863 (success). A propriedade certificada é não-divisão das componentes antigas; novas componentes disjuntas podem surgir.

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


## Correção após CI 53073480464

A primeira formulação falhou: o log exibiu uma classe cujo prefixo tinha uma componente `[1/6, 1/4]`, enquanto o prefixo seguinte acrescentou uma componente disjunta `[-1/3, -1/4]`. Portanto, a afirmação de que o número de componentes não aumenta é falsa.

A propriedade preservada é somente: cada componente do prefixo anterior permanece contida em exatamente uma componente da união ampliada. Novas componentes disjuntas podem aparecer; componentes existentes também podem se fundir. O verificador foi corrigido para testar apenas a propriedade não-divisão. A homologação permanece pendente de nova CI bem-sucedida.
