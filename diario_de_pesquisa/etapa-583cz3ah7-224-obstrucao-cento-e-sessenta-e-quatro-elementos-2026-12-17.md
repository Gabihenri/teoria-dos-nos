# Etapa 583-CZ.3-AH.7.224 — obstrução no nível dos conjuntos de 164 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{164}-D_{163}
=\binom m{164}-\binom m{163}-\sum_{r=2}^{162}\binom mr.
\]

O valor é negativo em \(m=486,487,488\) e positivo em \(m=489\). Logo,
\[
\boxed{m_{\min}=489}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{163}\), o termo principal \((m-163)/164\) cresce, enquanto as razões \(\binom mr/\binom m{163}\), para \(r<163\), decrescem. A implementação verifica a desigualdade por multiplicação cruzada inteira em \(m=489,\ldots,501\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{164},3\cdot2^{m-2}\},\qquad m\ge489.
\]
Em \(m=489\), o limite calculado é
\[
1598335257761782893211376590784488008826615309504813564043383874326019225456947586694610042580620992309900627090732058462236988960466707718560489320.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida implementação e aritmética, não prova a extensão dos lemas estruturais a \(k=164\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49993362291\`
- Job: \`154102071738\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7224-164set-obstruction\` (ID \`17087619735\`)
- SHA-256: \`0231e5ab522d6c29f30bbf1509899be4972c8106bb28b45f361cc63956282b42\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
