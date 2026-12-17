# Etapa 583-CZ.3-AH.7.233 — obstrução no nível dos conjuntos de 173 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente preparado; aguardando CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{173}-D_{172}
=\binom m{173}-\binom m{172}-\sum_{r=2}^{171}\binom mr.
\]

A diferença é estritamente negativa para todo inteiro admissível \(173\le m\le515\), e positiva em \(m=516\). Logo, o primeiro limiar inteiro positivo é
\[
\boxed{m_{\min}=516}.
\]

Valores de fronteira:
- \(m=513,514,515\): diferença negativa;
- \(m=516\): diferença positiva.

## Monotonicidade normalizada

Dividindo por \(\binom m{172}\), o termo principal passa a
\[
\frac{m-172}{173},
\]
que cresce com \(m\). Para cada \(r<172\), a razão
\[
\frac{\binom mr}{\binom m{172}}
\]
decresce estritamente. A implementação também verifica por multiplicação cruzada inteira
\[
\Delta(m+1)\binom m{172}>
\Delta(m)\binom{m+1}{172}
\]
para \(m=516,\ldots,528\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{173},3\cdot2^{m-2}\},\qquad m\ge516.
\]

Em \(m=516\), o limite calculado é
\[
214524926879081415298580083513409335818086621759561724724738504666751993547781873946234282757023936640879524332036263162912427605082079182572775299743284168.
\]

## Auditoria e limites

Cinco testes cobrem as identidades de fronteira, a identidade da diferença, a exaustão do intervalo anterior ao primeiro limiar, a monotonicidade normalizada por aritmética inteira e o limite condicional. A CI valida a implementação e a aritmética finita; não prova a extensão dos lemas estruturais a \(k=173\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: `49995306215`
- Job: `154108423992`
- Resultado: `completed / success`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: `ah7233-173set-obstruction` (ID `17088676520`)
- SHA-256: `6cd08a7b9c192d6ddfc9b43604135eed5f64d8e40719a8eec269a44f1af2d6e9`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
