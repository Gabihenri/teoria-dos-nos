# Etapa 583-CZ.3-AH.7.223 — obstrução no nível dos conjuntos de 163 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{163}-D_{162}
=\binom m{163}-\binom m{162}-\sum_{r=2}^{161}\binom mr.
\]

O valor é negativo em \(m=483,484,485\) e positivo em \(m=486\). Portanto,
\[
\boxed{m_{\min}=486}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{162}\), o termo principal \((m-162)/163\) cresce, enquanto as razões \(\binom mr/\binom m{162}\), para \(r<162\), decrescem. A implementação verifica a desigualdade por multiplicação cruzada inteira em \(m=486,\ldots,498\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{163},3\cdot2^{m-2}\},\qquad m\ge486.
\]
Em \(m=486\), o limite calculado é
\[
199791907220222736292701745268411251951722932360749064678741505568360428027340063541881723869049395762376052342651304100992670447600122926939283748.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida implementação e aritmética, não prova a extensão dos lemas estruturais a \(k=163\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49993153887\`
- Job: \`154101403010\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7223-163set-obstruction\` (ID \`17086734871\`)
- SHA-256: \`2c5f7a52d32c68d0ee900ba3780ef1dac038e2beec01fc7f7de930cbba5a200d\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
