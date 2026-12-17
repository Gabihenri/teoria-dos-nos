# Etapa 583-CZ.3-AH.7.216 — obstrução no nível dos conjuntos de 156 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
a diferença consecutiva é
\[
D_{156}-D_{155}
=\binom m{156}-\binom m{155}-\sum_{r=2}^{154}\binom mr.
\]

O valor é negativo em \(m=462,463,464\) e positivo em \(m=465\). Logo, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=465}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{155}\), o termo principal é \((m-155)/156\), crescente; as razões \(\binom mr/\binom m{155}\), para \(r<155\), decrescem. O programa verifica por multiplicação cruzada inteira em \(m=465,\ldots,477\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{156},3\cdot2^{m-2}\},\qquad m\ge465.
\]
Em \(m=465\), o limite calculado é
\[
95268205270872508684395243056666736158755904970231261357401444836613770766559492256119003356222946715096602369370388992255582010310536422647.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida implementação e aritmética, não prova a extensão dos lemas estruturais a \(k=156\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49991788996\`
- Job: \`154096945567\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7216-156set-obstruction\` (ID \`17086029140\`)
- SHA-256: \`44a031b0f23c19444ab3863fd2893d0d8bd5cb3187f941a164fc8929b4e8281d\`

A linha de gravação do JSON foi inspecionada: contém uma única sequência \`\\n\), produzindo a quebra de linha final. A homologação é computacional e não substitui a prova dos lemas estruturais, nem estabelece atingibilidade, optimalidade ou novidade.
