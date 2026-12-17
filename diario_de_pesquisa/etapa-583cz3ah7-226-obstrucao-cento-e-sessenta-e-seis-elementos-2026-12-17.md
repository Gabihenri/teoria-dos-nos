# Etapa 583-CZ.3-AH.7.226 — obstrução no nível dos conjuntos de 166 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{166}-D_{165}
=\binom m{166}-\binom m{165}-\sum_{r=2}^{164}\binom mr.
\]

O valor é negativo em \(m=492,493,494\) e positivo em \(m=495\). Portanto,
\[
\boxed{m_{\min}=495}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{165}\), o termo principal \((m-165)/166\) cresce, enquanto as razões \(\binom mr/\binom m{165}\), para \(r<165\), decrescem. A implementação verifica a desigualdade por multiplicação cruzada inteira em \(m=495,\ldots,507\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{166},3\cdot2^{m-2}\},\qquad m\ge495.
\]
Em \(m=495\), o limite calculado é
\[
102293456496754203724634861822581385882532179110806679638291821286539092532225970080623756862666355227685627772399186753528843141970694984336581232773.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida implementação e aritmética, não prova a extensão dos lemas estruturais a \(k=166\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49993759626\`
- Job: \`154103383731\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7226-166set-obstruction\` (ID \`17088415926\`)
- SHA-256: \`e84d0c4fb2a7a289b742291a74d94b47b0315c59de1907552700e9f7bd233940\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
