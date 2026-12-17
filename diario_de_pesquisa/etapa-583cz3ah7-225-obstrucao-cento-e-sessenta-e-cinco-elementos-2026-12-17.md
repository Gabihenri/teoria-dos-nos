# Etapa 583-CZ.3-AH.7.225 — obstrução no nível dos conjuntos de 165 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{165}-D_{164}
=\binom m{165}-\binom m{164}-\sum_{r=2}^{163}\binom mr.
\]

O valor é negativo em \(m=489,490,491\) e positivo em \(m=492\). Portanto,
\[
\boxed{m_{\min}=492}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{164}\), o termo principal \((m-164)/165\) cresce, enquanto as razões \(\binom mr/\binom m{164}\), para \(r<164\), decrescem. A implementação verifica a desigualdade por multiplicação cruzada inteira em \(m=492,\ldots,504\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{165},3\cdot2^{m-2}\},\qquad m\ge492.
\]
Em \(m=492\), o limite calculado é
\[
12786682062094269854824093850265613992619605399173054939574146939563691298075770994273879934415315390641178688679132588259523669276600924943949013736.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida implementação e aritmética, não prova a extensão dos lemas estruturais a \(k=165\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49993568549\`
- Job: \`154102751553\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7225-165set-obstruction\` (ID \`17087608312\`)
- SHA-256: \`8620ed2bdc5c17ffb1e99999f2b6baacfd712ddfe07a2f5b1f39fb4c746089f0\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
