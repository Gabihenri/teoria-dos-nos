# Etapa 583-CZ.3-AH.7.248 — obstrução no nível dos conjuntos de 188 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro preparado; aguardando CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{188}-D_{187}
=\binom m{188}-\binom m{187}-\sum_{r=2}^{186}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(188\le m\le560\), e positiva em \(m=561\). Portanto,
\[
\boxed{m_{\min}=561}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{187}\), o termo principal \((m-187)/188\) cresce estritamente, enquanto cada razão \(\binom mr/\binom m{187}\), para \(r<187\), decresce estritamente. A auditoria verifica por multiplicação cruzada inteira as transições de \(m=561\) a \(573\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{188},3\cdot2^{m-2}\},\qquad m\ge561.
\]
Em \(m=561\), o limite calculado é
\[
7547924849643082366525972698615068136815106888730878429604174414015499450578241420705122856300080772134667721383419362695744199974961607064971441785584307848721402255819.
\]

## Escopo

Os testes e a CI verificam a aritmética inteira implementada e o certificado finito. Não demonstram a extensão dos lemas estruturais a \(k=188\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.
