# Etapa 583-CZ.3-AH.7.247 — obstrução no nível dos conjuntos de 187 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão matemática estrutural permanece condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{187}-D_{186}
=\binom m{187}-\binom m{186}-\sum_{r=2}^{185}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(187\le m\le557\), e positiva em \(m=558\). Portanto,
\[
\boxed{m_{\min}=558}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{186}\), o termo principal \((m-186)/187\) cresce estritamente, enquanto cada razão \(\binom mr/\binom m{186}\), para \(r<186\), decresce estritamente. A auditoria verifica por multiplicação cruzada inteira as transições de \(m=558\) a \(570\).

## Limite condicional

Sob validade dos lemas estruturais herdados,
\[
\mu(G)\le\max\{2^m-D_{187},3\cdot2^{m-2}\},\qquad m\ge558.
\]
Em \(m=558\), o limite calculado é
\[
943490606205385287609714661094102376272507619736269031475727248998784424010350849735032990912410876119179007327844667976394353986311111297069579622394041349401237582728.
\]

## Escopo

Os testes e a CI verificam a aritmética inteira implementada e o certificado finito. Não demonstram a extensão dos lemas estruturais a \(k=187\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.

## Homologação computacional

- Workflow: [execução 49997363252](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49997363252).
- Job `audit-ah7-247`: `154115113291`, concluído com sucesso.
- Cinco testes passaram; geração e upload do certificado aprovados.
- Artefato: `ah7247-187set-obstruction`, ID `17090135211`.
- SHA-256: `bf8cdda4f0405686b33e815c6b2e87a848ea3450993f41df848d64d0c7dc6334`.

A homologação certifica a execução computacional descrita nesta etapa; não substitui a prova dos lemas estruturais.
