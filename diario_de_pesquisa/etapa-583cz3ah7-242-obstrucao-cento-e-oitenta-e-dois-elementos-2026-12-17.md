# Etapa 583-CZ.3-AH.7.242 — obstrução no nível dos conjuntos de 182 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente preparado; aguardando CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{182}-D_{181}
=\binom m{182}-\binom m{181}-\sum_{r=2}^{180}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(182\le m\le542\), e positiva em \(m=543\). Portanto,
\[
\boxed{m_{\min}=543}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{181}\), o termo principal \((m-181)/182\) é estritamente crescente, enquanto cada razão \(\binom mr/\binom m{181}\), para \(r<181\), é estritamente decrescente. A auditoria verifica por multiplicação cruzada inteira as transições de \(m=543\) a \(555\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{182},3\cdot2^{m-2}\},\qquad m\ge543.
\]
Em \(m=543\), o limite calculado é
\[
28793048285076453107576072600165321483264690965009391128987864764554411344440640830356393659673978181897999110952459282506709216183378677062626772112988184779091167.
\]

## Escopo

Os testes e a CI validam a aritmética inteira implementada e o certificado finito. Não demonstram a extensão dos lemas estruturais a \(k=182\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.
