# Etapa 583-CZ.3-AH.7.217 — obstrução no nível dos conjuntos de 157 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
a diferença consecutiva é
\[
D_{157}-D_{156}
=\binom m{157}-\binom m{156}-\sum_{r=2}^{155}\binom mr.
\]

O valor é negativo em \(m=465,466,467\) e positivo em \(m=468\). Logo, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=468}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{156}\), o termo principal é \((m-156)/157\), crescente; as razões \(\binom mr/\binom m{156}\), para \(r<156\), decrescem. O programa verifica por multiplicação cruzada inteira em \(m=468,\ldots,480\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{157},3\cdot2^{m-2}\},\qquad m\ge468.
\]
Em \(m=468\), o limite calculado é
\[
762145642166981744265353793534781540782789920690065666047511482830483599794780620588389338947321528401578075735632933871986338133982377557768.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida implementação e aritmética, não prova a extensão dos lemas estruturais a \(k=157\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49991983321\`
- Job: \`154097577926\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7217-157set-obstruction\` (ID \`17087087089\`)
- SHA-256: \`b204653499e1f60e5168ce69c94b3170a65219a46f06761ae575b3c2f623399d\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
