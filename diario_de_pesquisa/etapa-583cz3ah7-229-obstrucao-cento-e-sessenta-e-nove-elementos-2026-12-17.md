# Etapa 583-CZ.3-AH.7.229 — obstrução no nível dos conjuntos de 169 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{169}-D_{168}
=\binom m{169}-\binom m{168}-\sum_{r=2}^{167}\binom mr.
\]

O valor é negativo em \(m=501,502,503\) e positivo em \(m=504\). Portanto,
\[
\boxed{m_{\min}=504}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{168}\), o termo principal \((m-168)/169\) cresce, enquanto as razões \(\binom mr/\binom m{168}\), para \(r<168\), decrescem. A implementação verifica a desigualdade por multiplicação cruzada inteira em \(m=504,\ldots,516\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{169},3\cdot2^{m-2}\},\qquad m\ge504.
\]
Em \(m=504\), o limite calculado é
\[
52374249726338201048203861552320717910376917124316173327500855745153853230706313712594073049400788642932010744039761864648501012649363108696200621241840.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida implementação e aritmética, não prova a extensão dos lemas estruturais a \(k=169\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49994350554\`
- Job: \`154105303677\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7229-169set-obstruction\` (ID \`17087923223\`)
- SHA-256: \`0fadde66285248214fc27ad669a9bfce074809e8fc7cb46b226ebe533a65af59\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
