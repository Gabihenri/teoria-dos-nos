# Etapa 583-CZ.3-AH.7.240 — obstrução no nível dos conjuntos de 180 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente preparado; aguardando CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{180}-D_{179}
=\binom m{180}-\binom m{179}-\sum_{r=2}^{178}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(180\le m\le536\), e positiva em \(m=537\). Assim,
\[
\boxed{m_{\min}=537}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{179}\), o termo principal \((m-179)/180\) é estritamente crescente, enquanto cada razão \(\binom mr/\binom m{179}\), para \(r<179\), é estritamente decrescente. A auditoria verifica por multiplicação cruzada inteira as transições de \(m=537\) a \(549\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{180},3\cdot2^{m-2}\},\qquad m\ge537.
\]
Em \(m=537\), o limite calculado é
\[
449891379454319554838221717881020329475912136314916045373406304943319378210487183629176515617247641720335756364403729028728707036161815108069920171785344250015387.
\]

## Escopo

Os testes e a CI validam a aritmética inteira implementada e o certificado finito. Não demonstram a extensão dos lemas estruturais a \(k=180\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Homologação CI

Execução [49996359236](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49996359236) — **success**. Job audit-ah7-240 (ID 154111869818), cinco testes aprovados e certificado ah7240-180set-obstruction (artifact ID 17089606090; SHA-256 6f2f7ac499f0b79b55647f82743327977e8782bfabbfeced271d11974c732380). A CI valida os testes e o certificado; a extensão dos lemas estruturais continua sendo uma obrigação de prova separada.
