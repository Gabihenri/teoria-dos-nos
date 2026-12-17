# Etapa 583-CZ.3-AH.7.241 — obstrução no nível dos conjuntos de 181 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente preparado; aguardando CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{181}-D_{180}
=\binom m{181}-\binom m{180}-\sum_{r=2}^{179}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(181\le m\le539\), e positiva em \(m=540\). Portanto,
\[
\boxed{m_{\min}=540}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{180}\), o termo principal \((m-180)/181\) é estritamente crescente, enquanto cada razão \(\binom mr/\binom m{180}\), para \(r<180\), é estritamente decrescente. A auditoria verifica por multiplicação cruzada inteira as transições de \(m=540\) a \(552\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{181},3\cdot2^{m-2}\},\qquad m\ge540.
\]
Em \(m=540\), o limite calculado é
\[
3599131035634556547442175792461439799064675564521558226014036850180202755672470288298663418452326799667427889988484458473581033743707364081650834340737381587927736.
\]

## Escopo

Os testes e a CI validam a aritmética inteira implementada e o certificado finito. Não demonstram a extensão dos lemas estruturais a \(k=181\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Homologação CI

Execução [49996461913](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49996461913) — **success**. Job audit-ah7-241 (ID 154112211567), cinco testes aprovados e certificado ah7241-181set-obstruction (artifact ID 17088824565; SHA-256 a8655a8af0b8cfafd8857be17dfaf6595f35fb59de14849acb9461e68db00381). A CI valida a implementação aritmética; não substitui a demonstração dos lemas estruturais herdados.
