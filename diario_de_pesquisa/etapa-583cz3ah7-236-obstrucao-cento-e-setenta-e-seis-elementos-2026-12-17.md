# Etapa 583-CZ.3-AH.7.236 — obstrução no nível dos conjuntos de 176 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente preparado; aguardando CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{176}-D_{175}
=\binom m{176}-\binom m{175}-\sum_{r=2}^{174}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(176\le m\le524\), e positiva em \(m=525\). Logo, o primeiro limiar inteiro positivo é
\[
\boxed{m_{\min}=525}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{175}\), o termo principal é
\[
\frac{m-175}{176},
\]
estritamente crescente. Para cada \(r<175\), a razão
\[
\frac{\binom mr}{\binom m{175}}
\]
é estritamente decrescente. A implementação verifica por multiplicação cruzada inteira
\[
\Delta(m+1)\binom m{175}>
\Delta(m)\binom{m+1}{175}
\]
para \(m=525,\ldots,537\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{176},3\cdot2^{m-2}\},\qquad m\ge525.
\]

Em \(m=525\), o limite calculado é
\[
109836762562089713936234685909742557402019742654460474201903376864646415815463044265935634362292730966448510348087644998305690141533312095280725530788309802907.
\]

## Auditoria e limites

Cinco testes cobrem identidades de fronteira, identidade da diferença, exaustão do intervalo anterior ao primeiro limiar, monotonicidade normalizada por aritmética inteira e limite condicional. A CI valida a implementação e a aritmética finita; não prova a extensão dos lemas estruturais a \(k=176\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Execução homologada: `49995836052`
- Job: `154110140286`
- Resultado: `completed / success`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: `ah7236-176set-obstruction` (ID `17088228612`)
- SHA-256: `82f7fcf1b3ee45efaeef48961c2ca86982de7086a056fc4436d37f4ba82f59a1`

A homologação valida o cálculo inteiro, os testes e o certificado computacional. Não demonstra a extensão dos lemas estruturais a \(k=176\), nem atingibilidade, optimalidade ou novidade.
