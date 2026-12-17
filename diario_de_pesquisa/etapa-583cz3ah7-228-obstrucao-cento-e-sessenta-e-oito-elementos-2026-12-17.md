# Etapa 583-CZ.3-AH.7.228 — obstrução no nível dos conjuntos de 168 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{168}-D_{167}
=\binom m{168}-\binom m{167}-\sum_{r=2}^{166}\binom mr.
\]

O valor é negativo em \(m=498,499,500\) e positivo em \(m=501\). Portanto,
\[
\boxed{m_{\min}=501}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{167}\), o termo principal \((m-167)/168\) cresce, enquanto as razões \(\binom mr/\binom m{167}\), para \(r<167\), decrescem. A implementação verifica a desigualdade por multiplicação cruzada inteira em \(m=501,\ldots,513\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{168},3\cdot2^{m-2}\},\qquad m\ge501.
\]
Em \(m=501\), o limite calculado é
\[
6546781215792273450320200024875886590444691091876526405494718212143794986062122529352106367119366153313975356238072329618992304657676204543865293726549.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida implementação e aritmética, não prova a extensão dos lemas estruturais a \(k=168\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49994155212\`
- Job: \`154104660350\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7228-168set-obstruction\` (ID \`17087844910\`)
- SHA-256: \`f38ae168222a16d582f917a5a368cf4c653d75a57d7ea960556a6f4441ec75d0\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
