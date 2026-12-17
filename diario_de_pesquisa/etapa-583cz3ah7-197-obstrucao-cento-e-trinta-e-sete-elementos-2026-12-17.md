# Etapa 583-CZ.3-AH.7.197 — obstrução no nível dos conjuntos de 137 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; aguardando auditoria CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{137}-D_{136}
=\binom m{137}-\binom m{136}-\sum_{r=2}^{134}\binom mr.
\]

A avaliação exata é negativa em \(m=405,406,407\) e positiva em \(m=408\). O primeiro limiar positivo na faixa auditada é
\[
\boxed{m=408}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{136}\), o termo principal é \((m-136)/137\), crescente; as razões \(\binom mr/\binom m{136}\), \(r<136\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=408,\ldots,420\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{137},3\cdot2^{m-2}\},\qquad m\ge408.
\]
Em \(m=408\), o limite é
\[
661055968789979913495528986247153061280598592762856527602711899101450224951578514051771924456053102162307602017625767313520.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=137\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.
