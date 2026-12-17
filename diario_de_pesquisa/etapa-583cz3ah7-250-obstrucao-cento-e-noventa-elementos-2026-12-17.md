# Etapa 583-CZ.3-AH.7.250 — obstrução no nível dos conjuntos de 190 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão matemática estrutural permanece condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{190}-D_{189}
=\binom m{190}-\binom m{189}-\sum_{r=2}^{188}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(190\le m\le566\), e positiva em \(m=567\). Portanto,
\[
\boxed{m_{\min}=567}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{189}\), o termo principal \((m-189)/190\) cresce estritamente, enquanto cada razão \(\binom mr/\binom m{189}\), para \(r<189\), decresce estritamente. A auditoria verifica por multiplicação cruzada inteira as transições de \(m=567\) a \(579\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{190},3\cdot2^{m-2}\},\qquad m\ge567.
\]
Em \(m=567\), o limite calculado é
\[
483067190377157277919870186904198764477894444947475879562309586375910660114291688009999796898477354149332274978443148310266736465183749856443980105056386640432448593656671.
\]

## Escopo

Os testes e a CI verificam a aritmética inteira implementada e o certificado finito. Não demonstram a extensão dos lemas estruturais a \(k=190\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.

## Homologação computacional

- Workflow: [execução 49997875843](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49997875843).
- Job `audit-ah7-250`: `154116767559`, concluído com sucesso.
- Cinco testes passaram; geração e upload do certificado aprovados.
- Artefato: `ah7250-190set-obstruction`, ID `17088144945`.
- SHA-256: `e4424d621abc54f7eebaeb788c05ec320848cd64a6b0cdcd940f3d0f4c4ad8dc`.

A homologação certifica a execução computacional descrita nesta etapa; não substitui a prova dos lemas estruturais.
