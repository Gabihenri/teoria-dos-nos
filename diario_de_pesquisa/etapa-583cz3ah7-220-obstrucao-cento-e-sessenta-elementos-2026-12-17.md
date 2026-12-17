# Etapa 583-CZ.3-AH.7.220 — obstrução no nível dos conjuntos de 160 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
a diferença consecutiva é
\[
D_{160}-D_{159}
=\binom m{160}-\binom m{159}-\sum_{r=2}^{158}\binom mr.
\]

O valor é negativo em \(m=474,475,476\) e positivo em \(m=477\). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=477}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{159}\), o termo principal é \((m-159)/160\), crescente; as razões \(\binom mr/\binom m{159}\), para \(r<159\), decrescem. O programa verifica por multiplicação cruzada inteira em \(m=477,\ldots,489\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{160},3\cdot2^{m-2}\},\qquad m\ge477.
\]
Em \(m=477\), o limite calculado é
\[
390218568789496470016125640043861753078490969148373025987493865732106872868291871747890072855940010829639656252538955629483137715442433963186609.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida implementação e aritmética, não prova a extensão dos lemas estruturais a \(k=160\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49992584396\`
- Job: \`154099545893\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7220-160set-obstruction\` (ID \`17087112798\`)
- SHA-256: \`4ea059d76d162011c80f4392bbc5b2f9abe42f0177a64f17bd1d4b308a15a555\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
