# Etapa 583-CZ.3-AH.7.237 — obstrução no nível dos conjuntos de 177 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente preparado; aguardando CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{177}-D_{176}
=\binom m{177}-\binom m{176}-\sum_{r=2}^{175}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(177\le m\le527\), e positiva em \(m=528\). Portanto, o primeiro limiar inteiro positivo é
\[
\boxed{m_{\min}=528}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{176}\), o termo principal é
\[
\frac{m-176}{177},
\]
estritamente crescente. Para cada \(r<176\), a razão
\[
\frac{\binom mr}{\binom m{176}}
\]
é estritamente decrescente. A implementação verifica por multiplicação cruzada inteira
\[
\Delta(m+1)\binom m{176}>
\Delta(m)\binom{m+1}{176}
\]
para \(m=528,\ldots,540\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{177},3\cdot2^{m-2}\},\qquad m\ge528.
\]

Em \(m=528\), o limite calculado é
\[
878694100496717765621511231157061196807442991556098060297209354270719977776156145043259042353194393068432408357815451863464763974565006185472997876477510480480.
\]

## Auditoria e limites

Cinco testes cobrem identidades de fronteira, identidade da diferença, exaustão do intervalo anterior ao primeiro limiar, monotonicidade normalizada por aritmética inteira e limite condicional. A CI valida a implementação e a aritmética finita; não prova a extensão dos lemas estruturais a \(k=177\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Homologação CI

Execução: [49995977677](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49995977677) — **success**. Job audit-ah7-237 (ID 154110605197), cinco testes aprovados e certificado ah7237-177set-obstruction (artifact ID 17088119107; SHA-256 d7fd863f081bbf7e242ce383abd52518d0a5f6707ce3e4296fa599ff837aad25). A CI confirma os testes e a geração do certificado; permanece a ressalva matemática sobre os lemas estruturais.
