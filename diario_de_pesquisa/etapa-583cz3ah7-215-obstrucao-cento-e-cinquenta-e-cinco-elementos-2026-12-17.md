# Etapa 583-CZ.3-AH.7.215 — obstrução no nível dos conjuntos de 155 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; verificação automatizada submetida.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
a diferença é
\[
D_{155}-D_{154}
=\binom m{155}-\binom m{154}-\sum_{r=2}^{152}\binom mr.
\]

O valor é negativo em \(m=459,460,461\) e positivo em \(m=462\). Assim, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=462}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{154}\), o termo principal é \((m-154)/155\), crescente; as razões \(\binom mr/\binom m{154}\), para \(r<154\), decrescem. O programa verifica a desigualdade por multiplicação cruzada inteira para \(m=462,\ldots,474\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{155},3\cdot2^{m-2}\},\qquad m\ge462.
\]
Em \(m=462\), o limite calculado é
\[
11908525658859032278418996230542312986247158522460506419857973777065664469927440391027750622687860453514038183737226664768690418361891447832.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida implementação e aritmética, não prova a extensão dos lemas estruturais a \(k=155\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.
