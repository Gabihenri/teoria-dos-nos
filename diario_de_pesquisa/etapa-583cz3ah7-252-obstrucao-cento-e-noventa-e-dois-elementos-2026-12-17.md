# Etapa 583-CZ.3-AH.7.252 — obstrução no nível dos conjuntos de 192 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro preparado; aguardando CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{192}-D_{191}
=\binom m{192}-\binom m{191}-\sum_{r=2}^{190}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(192\le m\le572\), e positiva em \(m=573\). Portanto,
\[
\boxed{m_{\min}=573}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{191}\), o termo principal \((m-191)/192\) cresce estritamente, enquanto cada razão \(\binom mr/\binom m{191}\), para \(r<191\), decresce estritamente. A auditoria verifica por multiplicação cruzada inteira as transições de \(m=573\) a \(585\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{192},3\cdot2^{m-2}\},\qquad m\ge573.
\]
Em \(m=573\), o limite calculado é
\[
30916300184138066076783560466479465319447774765108371875107013387751302301599872841691946986627893201832703976812577705443442722637227140378315976805175735837639778564483619.
\]

## Escopo

Os testes e a CI verificam a aritmética inteira implementada e o certificado finito. Não demonstram a extensão dos lemas estruturais a \(k=192\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.
