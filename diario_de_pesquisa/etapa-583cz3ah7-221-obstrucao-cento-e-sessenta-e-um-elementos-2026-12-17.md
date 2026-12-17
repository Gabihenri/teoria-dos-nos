# Etapa 583-CZ.3-AH.7.221 — obstrução no nível dos conjuntos de 161 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
a diferença consecutiva é
\[
D_{161}-D_{160}
=\binom m{161}-\binom m{160}-\sum_{r=2}^{159}\binom mr.
\]

O valor é negativo em \(m=477,478,479\) e positivo em \(m=480\). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=480}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{160}\), o termo principal é \((m-160)/161\), crescente; as razões \(\binom mr/\binom m{160}\), para \(r<160\), decrescem. O programa verifica por multiplicação cruzada inteira em \(m=480,\ldots,492\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{161},3\cdot2^{m-2}\},\qquad m\ge480.
\]
Em \(m=480\), o limite calculado é
\[
3121748550315975110708649313922862043546732517104835119469665617776509274325658646595966132621434241954419423137139941328251502823186939289580736.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida implementação e aritmética, não prova a extensão dos lemas estruturais a \(k=161\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49992762920\`
- Job: \`154100125879\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7221-161set-obstruction\` (ID \`17087992326\`)
- SHA-256: \`d216469f25f66ada38e05887583ca8d1c7f5ca326558314c5b2967c26b7baca8\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
