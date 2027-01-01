# AH.7.813-C15 — centralizadores integrais das classes de reflexão

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Objetivo

Fechar a análise integral das duas assinaturas da AH.812
cujo centralizador racional tem dimensão 2.

## Argumento

Nas duas classes, os pares extraídos são matrizes integrais
A,B com traço zero, determinante −1 e A²=B²=I.
A dimensão 2 do centralizador racional implica que A e B
comutam: o centralizador de uma matriz não escalar 2×2
é a álgebra Q[A], e B pertence a ela. Como B também é
uma involução não escalar de traço zero, segue B=±A.

Para uma involução integral A com autovalores +1 e −1,
os reticulados integrais L±=ker(A∓I)∩Z² são primitivos
de posto 1 e sua soma tem índice finito em Z². Todo
X∈GL(2,Z) que comuta com A preserva L+ e L−; em cada
reticulado de posto 1, X atua por +1 ou −1. Portanto
\[
C_{GL(2,\mathbb Z)}(A)=\{I,-I,A,-A\}.
\]
Como B=±A, este é também o centralizador simultâneo.

## Verificação

O verificador testa B=±A e as relações de involução
para todas as seções enumeradas em M2/M3, k=1, separadas
pelas assinaturas. Para a terceira assinatura, recupera
o resultado da AH.812: centralizador racional escalar e
centralizador integral {±I}.

## Limites

O resultado fecha os centralizadores integrais dos pares
de matrizes enumerados no quociente livre do centro.
Não classifica as órbitas sob todo Γ(2), nem todos os
automorfismos integrais dos grupos N_v. Não decide a
cisão integral nem Wh(C15).
