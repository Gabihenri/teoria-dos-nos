# Etapa 583-CZ.3-AH.7.235 — obstrução no nível dos conjuntos de 175 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente preparado; primeira execução da CI detectou constante incorreta no teste do limite; corrigida após conferência independente com `math.comb`.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{175}-D_{174}
=\binom m{175}-\binom m{174}-\sum_{r=2}^{173}\binom mr.
\]

A diferença é negativa para todo inteiro admissível \(175\le m\le521\), e positiva em \(m=522\). Assim, o primeiro limiar inteiro positivo é
\[
\boxed{m_{\min}=522}.
\]

Valores próximos da transição:
- \(m=519,520,521\): diferença negativa;
- \(m=522\): diferença positiva.

## Monotonicidade normalizada

Dividindo por \(\binom m{174}\), o termo principal é
\[
\frac{m-174}{175},
\]
estritamente crescente. Para cada \(r<174\), a razão
\[
\frac{\binom mr}{\binom m{174}}
\]
é estritamente decrescente. A implementação verifica por multiplicação cruzada inteira
\[
\Delta(m+1)\binom m{174}>
\Delta(m)\binom{m+1}{174}
\]
para \(m=522,\ldots,534\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{175},3\cdot2^{m-2}\},\qquad m\ge522.
\]

Em \(m=522\), o limite calculado é
\[
13729595320261213231195426632158791364612377651442245397043275490148420003019448282916382185397548609369100410869750223975404226965919698929606252186803406224.
\]

## Auditoria e limites

Cinco testes cobrem identidades de fronteira, identidade da diferença, exaustão do intervalo anterior ao primeiro limiar, monotonicidade normalizada por aritmética inteira e limite condicional. A CI valida a implementação e a aritmética finita; não prova a extensão dos lemas estruturais a \(k=175\), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Execução homologada: `49995688861`
- Job: `154109658351`
- Resultado: `completed / success`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: `ah7235-175set-obstruction` (ID `17088629482`)
- SHA-256: `594d3379a2276cc71edec9237a71884e4a0b83026849f87496852e8202ddcd59`

A primeira execução detectou divergência na constante de teste do limite; a constante foi recalculada independentemente com `math.comb`, corrigida e aprovada na execução final. A homologação continua restrita à aritmética e ao código: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade.
