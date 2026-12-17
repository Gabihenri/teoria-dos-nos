# Etapa 583-CZ.3-AH.7.207 — obstrução no nível dos conjuntos de 147 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{147}-D_{146}
=\binom m{147}-\binom m{146}-\sum_{r=2}^{144}\binom mr.
\]

A avaliação exata é negativa em \(m=435,436,437\) e positiva em \(m=438\). O primeiro limiar positivo na faixa auditada é
\[
\boxed{m=438}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{146}\), o termo principal é \((m-146)/147\), crescente; as razões \(\binom mr/\binom m{146}\), \(r<146\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=438,\ldots,450\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{147},3\cdot2^{m-2}\},\qquad m\ge438.
\]
Em \(m=438\), o limite é
\[
709803441694880831943807200720615670957389002335807873990613251711241588390096966022978808474388588730762800584738575839198810498076.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=147\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Resultado da CI

Workflow run: [49989830246](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49989830246) — \`completed/success\`.  
Job: \`154090522486\` — cinco testes, geração do certificado e upload concluídos.  
Artefato: \`ah7207-147set-obstruction\` (ID \`17086228966\`).  
SHA-256: \`cdf23e6a7543bd487c45e0f82960bf3bd591a893809575511bb19354604cf1cb\`.

A aprovação confirma os testes e o certificado de aritmética exata; não substitui a demonstração dos lemas estruturais condicionantes.
