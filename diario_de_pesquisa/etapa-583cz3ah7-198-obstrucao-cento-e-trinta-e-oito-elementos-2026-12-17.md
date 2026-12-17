# Etapa 583-CZ.3-AH.7.198 — obstrução no nível dos conjuntos de 138 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{138}-D_{137}
=\binom m{138}-\binom m{137}-\sum_{r=2}^{135}\binom mr.
\]

A avaliação exata é negativa em \(m=408,409,410\) e positiva em \(m=411\). O primeiro limiar positivo na faixa auditada é
\[
\boxed{m=411}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{137}\), o termo principal é \((m-137)/138\), crescente; as razões \(\binom mr/\binom m{137}\), \(r<137\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=411,\ldots,423\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{138},3\cdot2^{m-2}\},\qquad m\ge411.
\]
Em \(m=411\), o limite é
\[
5288447750320193620584112563776358214366246585975344429528716511216215425522573679730564634567472544397307614457481224928945.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=138\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Resultado da CI

Workflow run: [49988096845](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49988096845) — \`completed/success\`.  
Job: \`154084912861\` — cinco testes, geração do certificado e upload concluídos.  
Artefato: \`ah7198-138set-obstruction\` (ID \`17084878468\`).  
SHA-256: \`afe3ed8fca6def80b9fd07b165f15aecd3bf8ef17d58bef7aef97bb1390353d9\`.

A aprovação confirma os testes e o certificado de aritmética exata; não substitui a demonstração dos lemas estruturais condicionantes.
