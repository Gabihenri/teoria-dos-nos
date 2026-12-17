# Etapa 583-CZ.3-AH.7.234 — obstrução no nível dos conjuntos de 174 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente preparado; aguardando CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
a diferença consecutiva é
\[
D_{174}-D_{173}
=\binom m{174}-\binom m{173}-\sum_{r=2}^{172}\binom mr.
\]

A diferença é estritamente negativa para todo inteiro admissível \(174\le m\le518\), e positiva em \(m=519\). Portanto, o primeiro limiar inteiro positivo é
\[
\boxed{m_{\min}=519}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{173}\), o termo principal é
\[
\frac{m-173}{174},
\]
estritamente crescente. Para cada \(r<173\), a razão
\[
\frac{\binom mr}{\binom m{173}}
\]
é estritamente decrescente. O verificador confere também, por multiplicação cruzada inteira,
\[
\Delta(m+1)\binom m{173}>
\Delta(m)\binom{m+1}{173}
\]
para \(m=519,\ldots,531\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{174},3\cdot2^{m-2}\},\qquad m\ge519.
\]

Em \(m=519\), o limite calculado é
\[
1716199415032651502884894811613145368538064659717557544079100143290052642366251190256943269492344658555373715011669924947461269078913456533462836403050741727.
\]

## Auditoria e limites

Cinco testes cobrem identidades de fronteira, identidade da diferença, exaustão do intervalo anterior ao primeiro limiar, monotonicidade normalizada por aritmética inteira e limite condicional. A CI valida a implementação e a aritmética finita; não prova a extensão dos lemas estruturais a \(k=174\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: `49995489186`
- Job: `154109013916`
- Resultado: `completed / success`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: `ah7234-174set-obstruction` (ID `17089122250`)
- SHA-256: `75e7973aaec1be3af52bf5fc61a56cb7b75a03393be8c9c5b87c620d977b08f1`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
