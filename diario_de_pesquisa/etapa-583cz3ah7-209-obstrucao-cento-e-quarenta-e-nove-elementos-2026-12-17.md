# Etapa 583-CZ.3-AH.7.209 — obstrução no nível dos conjuntos de 149 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{149}-D_{148}
=\binom m{149}-\binom m{148}-\sum_{r=2}^{146}\binom mr.
\]

A avaliação exata é negativa em \(m=441,442,443\) e positiva em \(m=444\). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=444}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{148}\), o termo principal é \((m-148)/149\), crescente; as razões \(\binom mr/\binom m{148}\), \(r<148\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=444,\ldots,456\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{149},3\cdot2^{m-2}\},\qquad m\ge444.
\]
Em \(m=444\), o limite é
\[
45427420268473295186179128640609092931005544020253688160589603850437447831751133051438726693490372591720793245741418433800434841459016.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=149\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Resultado da CI

Workflow run: [49990216814](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49990216814) — \`completed/success\`.  
Job: \`154091795039\` — cinco testes, geração do certificado e upload concluídos.  
Artefato: \`ah7209-149set-obstruction\` (ID \`17085703804\`).  
SHA-256: \`c2979c30af79930b01a64083ecd92cb3a8245769cb21b07900735f093e45049e\`.

A aprovação confirma os testes e o certificado de aritmética exata; não substitui a demonstração dos lemas estruturais condicionantes.
