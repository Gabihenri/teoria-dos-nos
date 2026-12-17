# Etapa 583-CZ.3-AH.7.232 — obstrução no nível dos conjuntos de 172 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{172}-D_{171}
=\binom m{172}-\binom m{171}-\sum_{r=2}^{170}\binom mr.
\]

O valor é negativo em \(m=510,511,512\) e positivo em \(m=513\). Portanto,
\[
\boxed{m_{\min}=513}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{171}\), o termo principal \((m-171)/172\) cresce, enquanto as razões \(\binom mr/\binom m{171}\), para \(r<171\), decrescem. A implementação verifica a desigualdade por multiplicação cruzada inteira em \(m=513,\ldots,525\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{172},3\cdot2^{m-2}\},\qquad m\ge513.
\]
Em \(m=513\), o limite calculado é
\[
26815615859885173541325108772854207942450319522011468500326477603642593568616954824805102675507279901860624620802150172491360132721708112042070299819892276.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida código e aritmética, não prova a extensão dos lemas estruturais a \(k=172\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49995020247\`
- Job: \`154107476000\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7232-172set-obstruction\` (ID \`17088910865\`)
- SHA-256: \`efc526ca35f99b91806089d10b398ff161ea16cbb2b91998b48fdc69cf62cfdb\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
