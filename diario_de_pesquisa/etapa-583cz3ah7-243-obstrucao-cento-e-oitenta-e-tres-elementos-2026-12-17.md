# Etapa 583-CZ.3-AH.7.243 — obstrução no nível dos conjuntos de 183 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão matemática estrutural permanece condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
vale
\[
D_{183}-D_{182}
=\binom m{183}-\binom m{182}-\sum_{r=2}^{181}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(183\le m\le545\), e positiva em \(m=546\). Assim,
\[
\boxed{m_{\min}=546}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{182}\), o termo principal \((m-182)/183\) é estritamente crescente, enquanto cada razão \(\binom mr/\binom m{182}\), para \(r<182\), é estritamente decrescente. A auditoria verifica por multiplicação cruzada inteira as transições de \(m=546\) a \(558\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{183},3\cdot2^{m-2}\},\qquad m\ge546.
\]
Em \(m=546\), o limite calculado é
\[
230344386280611629735365055685058935855761352860812344238986137361823363754155426367822905590184084235760116877603714893028519656427864327566957163380809846236814336.
\]

## Escopo

Os testes e a CI validam a aritmética inteira implementada e o certificado finito. Não demonstram a extensão dos lemas estruturais a \(k=183\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.

## Homologação computacional

- Workflow: [execução 49996713525](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49996713525).
- Job `audit-ah7-243`: `154113051291`, concluído com sucesso.
- Os cinco testes de aritmética exata passaram; a geração e o upload do certificado também passaram.
- Artefato: `ah7243-183set-obstruction`, ID `17089496692`.
- SHA-256: `430186d9ea69194005282dbf080383a02505bc1ac87c485a57a712f90bfe5227`.

A homologação certifica a execução computacional descrita nesta etapa; não substitui a prova dos lemas estruturais mencionados acima.
