# Etapa 583-CZ.3-AH.7.196 — obstrução no nível dos conjuntos de 136 elementos

**Data:** 17/12/2026  
**Estado:** análise inteira independente concluída; submissão à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
vale
\[
D_{136}-D_{135}
=\binom m{136}-\binom m{135}-\sum_{r=2}^{133}\binom mr.
\]

A aritmética inteira dá sinal negativo em (m=402,403,404) e positivo em (m=405). Logo, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=405}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{135}\), o termo principal é \((m-135)/136\), crescente; as razões \(\binom mr/\binom m{135}\), (r<135), decrescem. A verificação por multiplicação cruzada inteira cobre (m=405,\ldots,417).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{136},3\cdot2^{m-2}\},\qquad m\ge405.
\]
Em (m=405), o limite é
\[
82631996098740857546399995931258201763638460756715513164017447501327617188967299826627480748009102486564119613198021832977.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica o cálculo, não prova os lemas estruturais, atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.
