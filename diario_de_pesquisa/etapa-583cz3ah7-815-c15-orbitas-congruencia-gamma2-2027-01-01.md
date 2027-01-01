# AH.7.815-C15 — órbitas de congruência para Γ(2)

**Data:** 2027-01-01  
**Estado:** corrigida e homologada por CI dedicada; run 53146889088, job verify, etapa Verify Gamma(2) congruence orbit invariants.

## Correção metodológica

A primeira versão gerava apenas o subgrupo de determinante
+1, omitindo a componente de determinante −1 de
Γ(2)⊂GL(2,Z). Essa omissão superestimava o número de
órbitas modulares e o limite inferior de órbitas integrais.
A versão corrigida inclui também diag(−1,1), que, junto
com −I, E12(2) e E21(2), gera a imagem completa de Γ(2)
nos módulos considerados.

## Resultado corrigido

Ordens das imagens:
- módulo 4: 16;
- módulo 8: 128.

Em cada modelo M2/M3, k=1, os 16 pares ordenados distintos
são divididos em exatamente 4 órbitas modulares, cada uma
com tamanho 4, tanto módulo 4 quanto módulo 8.

CI 53146889088 aprovada para os 4096 pares (2048 por nível).

## Consequência rigorosa

Órbitas modulares distintas impedem conjugação integral
por Γ(2). Assim, há pelo menos 4 classes de conjugação
integral distintas entre os 16 pares enumerados em cada
modelo. Pares na mesma órbita modular não estão provados
conjugados integralmente; o número de órbitas integrais
na coleção está entre 4 e 16.

## Limites

A estabilidade entre módulos 4 e 8 não prova estabilidade
em todos os níveis. O resultado cobre somente os 16 pares
distintos da busca finita em M2/M3, k=1. Não classifica
todas as seções, não decide a cisão integral e não determina
Wh(C15).
