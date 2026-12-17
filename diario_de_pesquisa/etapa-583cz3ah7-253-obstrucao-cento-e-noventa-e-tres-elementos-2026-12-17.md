# Etapa 583-CZ.3-AH.7.253 — obstrução no nível dos conjuntos de 193 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão matemática estrutural permanece condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{193}-D_{192}
=\binom m{193}-\binom m{192}-\sum_{r=2}^{191}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(193\le m\le575\), e positiva em \(m=576\). Portanto,
\[
\boxed{m_{\min}=576}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{192}\), o termo principal \((m-192)/193\) cresce estritamente, enquanto cada razão \(\binom mr/\binom m{192}\), para \(r<192\), decresce estritamente. A auditoria verifica por multiplicação cruzada inteira as transições de \(m=576\) a \(588\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{193},3\cdot2^{m-2}\},\qquad m\ge576.
\]
Em \(m=576\), o limite calculado é
\[
247330401473104529499259836826272880693332894353742422581483579212322986337508503359206457642685452959070978612926037034658134320072141128236704620344267489652745984161140096.
\]

## Escopo

Os testes e a CI verificam a aritmética inteira implementada e o certificado finito. Não demonstram a extensão dos lemas estruturais a \(k=193\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.

## Homologação computacional

- Workflow: [execução 49998414667](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49998414667).
- Job `audit-ah7-253`: `154118550570`, concluído com sucesso.
- Cinco testes passaram; geração e upload do certificado aprovados.
- Artefato: `ah7253-193set-obstruction`, ID `17089693412`.
- SHA-256: `427ab30b3d09fdf7ada704504d7e4b8a286cabfe1ddcf18a59509c3446781376`.

A homologação certifica a execução computacional descrita nesta etapa; não substitui a prova dos lemas estruturais.
