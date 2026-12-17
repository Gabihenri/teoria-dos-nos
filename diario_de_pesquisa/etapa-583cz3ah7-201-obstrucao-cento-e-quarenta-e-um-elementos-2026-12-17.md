# Etapa 583-CZ.3-AH.7.201 — obstrução no nível dos conjuntos de 141 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{141}-D_{140}
=\binom m{141}-\binom m{140}-\sum_{r=2}^{138}\binom mr.
\]

A avaliação exata é negativa em \(m=417,418,419\) e positiva em \(m=420\). O primeiro limiar positivo na faixa auditada é
\[
\boxed{m=420}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{140}\), o termo principal é \((m-140)/141\), crescente; as razões \(\binom mr/\binom m{140}\), \(r<140\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=420,\ldots,432\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{141},3\cdot2^{m-2}\},\qquad m\ge420.
\]
Em \(m=420\), o limite é
\[
2707685248164322624146096520575973960570852939315931401024846962723315186475664845978590661844473945083542854623364375255926536.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=141\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Resultado da CI

Workflow run: [49988648363](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49988648363) — \`completed/success\`.  
Job: \`154086682299\` — cinco testes, geração do certificado e upload concluídos.  
Artefato: \`ah7201-141set-obstruction\` (ID \`17086185856\`).  
SHA-256: \`2e11ab63a038d7400f8dbf00f0337c8fbfc7e58b77bc98253f1dccf6f4d1850d\`.

A aprovação confirma os testes e o certificado de aritmética exata; não substitui a demonstração dos lemas estruturais condicionantes.
