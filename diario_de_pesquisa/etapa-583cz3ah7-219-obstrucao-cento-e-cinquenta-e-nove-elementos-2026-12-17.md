# Etapa 583-CZ.3-AH.7.219 — obstrução no nível dos conjuntos de 159 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
a diferença consecutiva é
\[
D_{159}-D_{158}
=\binom m{159}-\binom m{158}-\sum_{r=2}^{157}\binom mr.
\]

O valor é negativo em \(m=471,472,473\) e positivo em \(m=474\). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=474}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{158}\), o termo principal é \((m-158)/159\), crescente; as razões \(\binom mr/\binom m{158}\), para \(r<158\), decrescem. O programa verifica por multiplicação cruzada inteira em \(m=474,\ldots,486\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{159},3\cdot2^{m-2}\},\qquad m\ge474.
\]
Em \(m=474\), o limite calculado é
\[
48777321098686996133458270765363446664383334815655729508695637854108019408048060390262604929355519362353313461548295570260482563999267602535504.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida implementação e aritmética, não prova a extensão dos lemas estruturais a \(k=159\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49992393402\`
- Job: \`154098945571\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7219-159set-obstruction\` (ID \`17087533425\`)
- SHA-256: \`80a4dab9d51dd29b1b1e26ad94f2976c8bb001b87fd96f441aae903ef56909c0\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
