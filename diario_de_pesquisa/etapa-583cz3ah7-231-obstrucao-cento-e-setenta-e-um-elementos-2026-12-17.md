# Etapa 583-CZ.3-AH.7.231 — obstrução no nível dos conjuntos de 171 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{171}-D_{170}
=\binom m{171}-\binom m{170}-\sum_{r=2}^{169}\binom mr.
\]

O valor é negativo em \(m=507,508,509\) e positivo em \(m=510\). Portanto,
\[
\boxed{m_{\min}=510}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{170}\), o termo principal \((m-170)/171\) cresce, enquanto as razões \(\binom mr/\binom m{170}\), para \(r<170\), decrescem. A implementação verifica a desigualdade por multiplicação cruzada inteira em \(m=510,\ldots,522\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{171},3\cdot2^{m-2}\},\qquad m\ge510.
\]
Em \(m=510\), o limite calculado é
\[
3351951982485646188979944067458963638520799414918899915295333800909830683698157806484895881009110081576668144202248164245252401856417914370413899715141764.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida código e aritmética, não prova a extensão dos lemas estruturais a \(k=171\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49994820196\`
- Job: \`154106823853\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7231-171set-obstruction\` (ID \`17088287352\`)
- SHA-256: \`95d2cda771bb6d5bf8460a573ed196331a6bdd8f66e1945f57c4e4d7b6ec4523\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
