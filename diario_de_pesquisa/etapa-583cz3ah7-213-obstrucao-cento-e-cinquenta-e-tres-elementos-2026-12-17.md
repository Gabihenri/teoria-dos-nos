# Etapa 583-CZ.3-AH.7.213 — obstrução no nível dos conjuntos de 153 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{153}-D_{152}
=\binom m{153}-\binom m{152}-\sum_{r=2}^{150}\binom mr.
\]

A avaliação exata é negativa em \(m=453,454,455\) e positiva em \(m=456\). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=456}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{152}\), o termo principal é \((m-152)/153\), crescente; as razões \(\binom mr/\binom m{152}\), \(r<152\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=456,\ldots,468\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{153},3\cdot2^{m-2}\},\qquad m\ge456.
\]
Em \(m=456\), o limite é
\[
186070713419671093814777784225042692597374817753800967318080056323240601275426034052453614852138526240509417142152309645293339545439442416.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=153\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Resultado da CI

- Workflow run: [49991113567](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49991113567) — \`completed/success\`.
- Job: \`154094730066\` — cinco testes, geração do certificado e upload concluídos.
- Artefato: \`ah7213-153set-obstruction\` (ID \`17087725774\`).
- SHA-256: \`a8bc60f499597b7dbfae2b5119a669ea554c490b21cbedfee4afa976a6de67a1\`.

A aprovação confirma a execução do código e os cálculos inteiros auditados; não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade.
