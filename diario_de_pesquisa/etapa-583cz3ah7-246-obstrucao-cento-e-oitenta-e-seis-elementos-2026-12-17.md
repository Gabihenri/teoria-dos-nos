# Etapa 583-CZ.3-AH.7.246 — obstrução no nível dos conjuntos de 186 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente preparado; aguardando CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
vale
\[
D_{186}-D_{185}
=\binom m{186}-\binom m{185}-\sum_{r=2}^{184}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(186\le m\le554\), e positiva em \(m=555\). Assim,
\[
\boxed{m_{\min}=555}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{185}\), o termo principal \((m-185)/186\) é estritamente crescente, enquanto cada razão \(\binom mr/\binom m{185}\), para \(r<185\), é estritamente decrescente. A auditoria verifica por multiplicação cruzada inteira as transições de \(m=555\) a \(567\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{186},3\cdot2^{m-2}\},\qquad m\ge555.
\]
Em \(m=555\), o limite calculado é
\[
117936325775673159725913430321250216457865042724354034006208589670945803439441090188635050743700588844396704905939446315659179177878142626914529714575847973395022149663.
\]

## Escopo

Os testes e a CI validam a aritmética inteira implementada e o certificado finito. Não demonstram a extensão dos lemas estruturais a \(k=186\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.
