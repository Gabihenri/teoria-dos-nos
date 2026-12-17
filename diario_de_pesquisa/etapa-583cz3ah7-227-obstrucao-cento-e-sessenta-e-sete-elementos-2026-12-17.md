# Etapa 583-CZ.3-AH.7.227 — obstrução no nível dos conjuntos de 167 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{167}-D_{166}
=\binom m{167}-\binom m{166}-\sum_{r=2}^{165}\binom mr.
\]

O valor é negativo em \(m=495,496,497\) e positivo em \(m=498\). Portanto,
\[
\boxed{m_{\min}=498}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{166}\), o termo principal \((m-166)/167\) cresce, enquanto as razões \(\binom mr/\binom m{166}\), para \(r<166\), decrescem. A implementação verifica a desigualdade por multiplicação cruzada inteira em \(m=498,\ldots,510\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{167},3\cdot2^{m-2}\},\qquad m\ge498.
\]
Em \(m=498\), o limite calculado é
\[
818347651974033930113433078761924908856180427023583224173728739122897540180578654586786641570544091543517906409164654462569819724521008590305468966828.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida implementação e aritmética, não prova a extensão dos lemas estruturais a \(k=167\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49993938904\`
- Job: \`154103964313\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7227-167set-obstruction\` (ID \`17087299436\`)
- SHA-256: \`c3859568d93b6070c019dc4e500e42f76806878abe370ce7a1989c00f3096387\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
