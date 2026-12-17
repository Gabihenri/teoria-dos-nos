# Etapa 583-CZ.3-AH.7.199 — obstrução no nível dos conjuntos de 139 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{139}-D_{138}
=\binom m{139}-\binom m{138}-\sum_{r=2}^{136}\binom mr.
\]

A avaliação exata é negativa em \(m=411,412,413\) e positiva em \(m=414\). O primeiro limiar positivo na faixa auditada é
\[
\boxed{m=414}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{138}\), o termo principal é \((m-138)/139\), crescente; as razões \(\binom mr/\binom m{138}\), \(r<138\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=414,\ldots,426\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{139},3\cdot2^{m-2}\},\qquad m\ge414.
\]
Em \(m=414\), o limite é
\[
42307582002563915401993992145156507798510940764071351812831956619365574567838888627505833153200604441440182482311482980856588.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=139\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Resultado da CI

Workflow run: [49988280838](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49988280838) — \`completed/success\`.  
Job: \`154085485735\` — cinco testes, geração do certificado e upload concluídos.  
Artefato: \`ah7199-139set-obstruction\` (ID \`17085816946\`).  
SHA-256: \`14abe946103a27acb2ff8f0072cda3b8e502d9b7d253e1ea1d53ca853c9cbca2\`.

A aprovação confirma os testes e o certificado de aritmética exata; não substitui a demonstração dos lemas estruturais condicionantes.
