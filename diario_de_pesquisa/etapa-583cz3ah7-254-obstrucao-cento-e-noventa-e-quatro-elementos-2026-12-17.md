# Etapa 583-CZ.3-AH.7.254 — obstrução no nível dos conjuntos de 194 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro preparado; aguardando CI.

## Comparação dos déficits

D194(m)-D193(m) = C(m,194)-C(m,193)-soma de C(m,r), para r=2,...,192.

A diferença é negativa para todo inteiro admissível 194<=m<=578 e positiva em m=579. Portanto, o primeiro limiar positivo é 579.

## Monotonicidade normalizada

Após dividir por C(m,193), o termo principal (m-193)/194 cresce, enquanto as razões C(m,r)/C(m,193), para r<193, decrescem. A implementação verifica por multiplicação cruzada inteira as transições de m=579 a 591.

## Limite condicional

Sob validade dos lemas estruturais herdados:
mu(G) <= max{2^m-D194, 3*2^(m-2)}, para m>=579.

Em m=579, o limite calculado é:
1978643211784836241922426245027389202661446374039369186483234120179998724430368265167615267410390401862885672563038667832732464448748806735616428029759978719947804639148993703

## Escopo

A auditoria computacional verifica aritmética inteira e propriedades finitas codificadas. Não demonstra a extensão dos lemas estruturais a k=194, nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.
