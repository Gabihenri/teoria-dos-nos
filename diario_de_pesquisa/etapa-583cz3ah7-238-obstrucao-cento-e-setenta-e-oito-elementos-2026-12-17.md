# Etapa 583-CZ.3-AH.7.238 — obstrução no nível dos conjuntos de 178 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente preparado; aguardando CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{178}-D_{177}
=\binom m{178}-\binom m{177}-\sum_{r=2}^{176}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(178\le m\le530\), e positiva em \(m=531\). Portanto,
\[
\boxed{m_{\min}=531}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{177}\), o termo principal
\[
\frac{m-177}{178}
\]
é estritamente crescente, enquanto cada razão
\[
\frac{\binom mr}{\binom m{177}},\quad r<177,
\]
é estritamente decrescente. A implementação verifica por multiplicação cruzada inteira
\[
\Delta(m+1)\binom m{177}>
\Delta(m)\binom{m+1}{177}
\]
para \(m=531,\ldots,543\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{178},3\cdot2^{m-2}\},\qquad m\ge531.
\]

Em \(m=531\), o limite calculado é
\[
7029552803973742487342346801644969397744011848184188298832744565427115857888687074269190255276558036573086213670713435588437566957806218171134177553769216597215.
\]

## Auditoria e limites

Cinco testes cobrem identidades de fronteira, identidade da diferença, exaustão do intervalo anterior ao primeiro limiar, monotonicidade normalizada por aritmética inteira e limite condicional. A CI valida código e aritmética finita; não demonstra que os lemas estruturais se estendem a \(k=178\), nem prova atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.
