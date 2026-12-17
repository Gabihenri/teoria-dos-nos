# Etapa 583-CZ.3-AH.7.208 — obstrução no nível dos conjuntos de 148 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{148}-D_{147}
=\binom m{148}-\binom m{147}-\sum_{r=2}^{145}\binom mr.
\]

A avaliação exata é negativa em \(m=438,439,440\) e positiva em \(m=441\). O primeiro limiar positivo na faixa auditada é
\[
\boxed{m=441}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{147}\), o termo principal é \((m-147)/148\), crescente; as razões \(\binom mr/\binom m{147}\), \(r<147\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=441,\ldots,453\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{148},3\cdot2^{m-2}\},\qquad m\ge441.
\]
Em \(m=441\), o limite é
\[
5678427533559109442634479259704134998683685636311318620907158346960131860347876614379189975878386763464070479782241657298863452394722.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=148\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Resultado da CI

Workflow run: [49990008412](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49990008412) — \`completed/success\`.  
Job: \`154091106959\` — cinco testes, geração do certificado e upload concluídos.  
Artefato: \`ah7208-148set-obstruction\` (ID \`17085579747\`).  
SHA-256: \`98b0355a4114d6142c81487583ba0a5b5a4301b8b547ada464ccc66d1b06a79a\`.

A aprovação confirma os testes e o certificado de aritmética exata; não substitui a demonstração dos lemas estruturais condicionantes.
