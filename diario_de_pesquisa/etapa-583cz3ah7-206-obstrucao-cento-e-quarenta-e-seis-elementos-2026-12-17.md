# Etapa 583-CZ.3-AH.7.206 — obstrução no nível dos conjuntos de 146 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{146}-D_{145}
=\binom m{146}-\binom m{145}-\sum_{r=2}^{143}\binom mr.
\]

A avaliação exata é negativa em \(m=432,433,434\) e positiva em \(m=435\). O primeiro limiar positivo na faixa auditada é
\[
\boxed{m=435}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{145}\), o termo principal é \((m-145)/146\), crescente; as razões \(\binom mr/\binom m{145}\), \(r<145\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=435,\ldots,447\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{146},3\cdot2^{m-2}\},\qquad m\ge435.
\]
Em \(m=435\), o limite é
\[
88725430211858929644447007306045411313441749183174721960514062572500237245364683252904253533092724558491048653749605895516171571153.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=146\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Resultado da CI

Workflow run: [49989642184](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49989642184) — \`completed/success\`.  
Job: \`154089903292\` — cinco testes, geração do certificado e upload concluídos.  
Artefato: \`ah7206-146set-obstruction\` (ID \`17086971071\`).  
SHA-256: \`3ff5b4d7565269abcdfbb7ccbed68e12cc40653d73e569e6765f76417c50c91a\`.

A aprovação confirma os testes e o certificado de aritmética exata; não substitui a demonstração dos lemas estruturais condicionantes.
