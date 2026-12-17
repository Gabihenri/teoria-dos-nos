# Etapa 583-CZ.3-AH.7.200 — obstrução no nível dos conjuntos de 140 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{140}-D_{139}
=\binom m{140}-\binom m{139}-\sum_{r=2}^{137}\binom mr.
\]

A avaliação exata é negativa em \(m=414,415,416\) e positiva em \(m=417\). O primeiro limiar positivo na faixa auditada é
\[
\boxed{m=417}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{139}\), o termo principal é \((m-139)/140\), crescente; as razões \(\binom mr/\binom m{139}\), \(r<139\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=417,\ldots,429\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{140},3\cdot2^{m-2}\},\qquad m\ge417.
\]
Em \(m=417\), o limite é
\[
338460656020527129713864848099592709143634059265354208734706180639103450795582379524532915723264041241267394333855217339327458.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=140\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Resultado da CI

Workflow run: [49988458799](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49988458799) — \`completed/success\`.  
Job: \`154086056142\` — cinco testes, geração do certificado e upload concluídos.  
Artefato: \`ah7200-140set-obstruction\` (ID \`17086785368\`).  
SHA-256: \`55a34ef219d0b7970f861b6fc0bb4a096ee9168257a75011267551a2b18816d4\`.

A aprovação confirma os testes e o certificado de aritmética exata; não substitui a demonstração dos lemas estruturais condicionantes.
