# Etapa 583-CZ.3-AH.7.251 — obstrução no nível dos conjuntos de 191 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro preparado; aguardando CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{191}-D_{190}
=\binom m{191}-\binom m{190}-\sum_{r=2}^{189}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(191\le m\le569\), e positiva em \(m=570\). Portanto,
\[
\boxed{m_{\min}=570}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{190}\), o termo principal \((m-190)/191\) cresce estritamente, enquanto cada razão \(\binom mr/\binom m{190}\), para \(r<190\), decresce estritamente. A auditoria verifica por multiplicação cruzada inteira as transições de \(m=570\) a \(582\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{191},3\cdot2^{m-2}\},\qquad m\ge570.
\]
Em \(m=570\), o limite calculado é
\[
3864537523017258243083220663729853512817305189607076619717541760036958547345534121728104172281677050734259321259741753543594069874323973579517967320859056190001868967000944.
\]

## Escopo

Os testes e a CI verificam a aritmética inteira implementada e o certificado finito. Não demonstram a extensão dos lemas estruturais a \(k=191\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.
