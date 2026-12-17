# Etapa 583-CZ.3-AH.7.218 — obstrução no nível dos conjuntos de 158 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
a diferença consecutiva é
\[
D_{158}-D_{157}
=\binom m{158}-\binom m{157}-\sum_{r=2}^{156}\binom mr.
\]

O valor é negativo em \(m=468,469,470\) e positivo em \(m=471\). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=471}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{157}\), o termo principal é \((m-157)/158\), crescente; as razões \(\binom mr/\binom m{157}\), para \(r<157\), decrescem. O programa verifica por multiplicação cruzada inteira em \(m=471,\ldots,483\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{158},3\cdot2^{m-2}\},\qquad m\ge471.
\]
Em \(m=471\), o limite calculado é
\[
6097165137335865153992541162782252238064871662632625564800665698137950718626752866796846865421377536261439667676974934976497603732630876831663.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida implementação e aritmética, não prova a extensão dos lemas estruturais a \(k=158\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49992211080\`
- Job: \`154098337283\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7218-158set-obstruction\` (ID \`17086793223\`)
- SHA-256: \`ffc4864f14b30cc7a1253e6fa3adf657e3345a22dd930f768c183222dc25d63a\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
