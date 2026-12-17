# Etapa 583-CZ.3-AH.7.239 — obstrução no nível dos conjuntos de 179 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente preparado; aguardando CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{179}-D_{178}
=\binom m{179}-\binom m{178}-\sum_{r=2}^{177}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(179\le m\le533\), e positiva em \(m=534\). Assim, o primeiro limiar inteiro positivo é
\[
\boxed{m_{\min}=534}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{178}\), o termo principal \((m-178)/179\) é estritamente crescente, enquanto as razões \(\binom mr/\binom m{178}\), para \(r<178\), são estritamente decrescentes. A auditoria verifica por multiplicação cruzada inteira as transições de \(m=534\) a \(546\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{179},3\cdot2^{m-2}\},\qquad m\ge534.
\]
Em \(m=534\), o limite é
\[
56236422431789942324643807539085632607116765543637098830188347871947398050270629094120336258949744495057124853096688606186885070706414834264329171588565355756888.
\]

## Escopo

Os testes e a CI validam a aritmética inteira implementada e o certificado finito. Não demonstram a extensão dos lemas estruturais a \(k=179\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Homologação CI

Execução [49996235667](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49996235667) — **success**. Job audit-ah7-239 (ID 154111460343), cinco testes aprovados e certificado ah7239-179set-obstruction (artifact ID 17089396641; SHA-256 1a7a86ca8d3e729443f36ced3a455582a2ad044905f65145622e77e8534a3dd4). A CI valida os testes e o certificado, sem substituir a demonstração dos lemas estruturais.
