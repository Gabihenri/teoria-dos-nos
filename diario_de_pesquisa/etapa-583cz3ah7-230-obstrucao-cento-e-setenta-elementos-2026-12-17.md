# Etapa 583-CZ.3-AH.7.230 — obstrução no nível dos conjuntos de 170 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{170}-D_{169}
=\binom m{170}-\binom m{169}-\sum_{r=2}^{168}\binom mr.
\]

O valor é negativo em \(m=504,505,506\) e positivo em \(m=507\). Portanto,
\[
\boxed{m_{\min}=507}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{169}\), o termo principal \((m-169)/170\) cresce, enquanto as razões \(\binom mr/\binom m{169}\), para \(r<169\), decrescem. A implementação verifica a desigualdade por multiplicação cruzada inteira em \(m=507,\ldots,519\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{170},3\cdot2^{m-2}\},\qquad m\ge507.
\]
Em \(m=507\), o limite calculado é
\[
418993997810705698359403295913409158456722004532230646187549489729878947742377786546456686369975517208406176742657638593863103762743479173899794656119373.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida código e aritmética, não prova a extensão dos lemas estruturais a \(k=170\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49994573697\`
- Job: \`154106040482\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7230-170set-obstruction\` (ID \`17089425136\`)
- SHA-256: \`ce7b1ff83f3750449f990d32791d4265bfe68788b2b50501a52429e5c93c2a9c\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
