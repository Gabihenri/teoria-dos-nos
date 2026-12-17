# Etapa 583-CZ.3-AH.7.202 — obstrução no nível dos conjuntos de 142 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{142}-D_{141}
=\binom m{142}-\binom m{141}-\sum_{r=2}^{139}\binom mr.
\]

A avaliação exata é negativa em \(m=420,421,422\) e positiva em \(m=423\). O primeiro limiar positivo na faixa auditada é
\[
\boxed{m=423}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{141}\), o termo principal é \((m-141)/142\), crescente; as razões \(\binom mr/\binom m{141}\), \(r<141\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=423,\ldots,435\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{142},3\cdot2^{m-2}\},\qquad m\ge423.
\]
Em \(m=423\), o limite é
\[
21661481985315286355026759724072403759650789790341192624011874806906497509397802155557128126663952807185953511878922626924866663.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=142\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Resultado da CI

Workflow run: [49988834646](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49988834646) — \`completed/success\`.  
Job: \`154087297827\` — cinco testes, geração do certificado e upload concluídos.  
Artefato: \`ah7202-142set-obstruction\` (ID \`17085878435\`).  
SHA-256: \`4cf7251ea67ea7ee357222da338d99464971448e4b45d573b1335a1f76f415cb\`.

A aprovação confirma os testes e o certificado de aritmética exata; não substitui a demonstração dos lemas estruturais condicionantes.
