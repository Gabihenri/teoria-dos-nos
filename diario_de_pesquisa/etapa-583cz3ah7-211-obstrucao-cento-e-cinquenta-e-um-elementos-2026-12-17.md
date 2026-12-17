# Etapa 583-CZ.3-AH.7.211 — obstrução no nível dos conjuntos de 151 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{151}-D_{150}
=\binom m{151}-\binom m{150}-\sum_{r=2}^{148}\binom mr.
\]

A avaliação exata é negativa em \(m=447,448,449\) e positiva em \(m=450\). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=450}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{150}\), o termo principal é \((m-150)/151\), crescente; as razões \(\binom mr/\binom m{150}\), \(r<150\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=450,\ldots,462\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{151},3\cdot2^{m-2}\},\qquad m\ge450.
\]
Em \(m=450\), o limite é
\[
2907354897182332080873003292331184552904046221232308585885666848494381858322776951460507861074767838439781732969621697096702817174097324.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=151\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Resultado da CI

Workflow run: [49990593838](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49990593838) — \`completed/success\`.  
Job: \`154093030538\` — cinco testes, geração do certificado e upload concluídos.  
Artefato: \`ah7211-151set-obstruction\` (ID \`17086803704\`).  
SHA-256: \`139629a1708494d727ae9cf6698ba3b6399b62f90b514f4a0a1404e909940d4b\`.

A aprovação confirma os testes e o certificado de aritmética exata; não substitui a demonstração dos lemas estruturais condicionantes.
