# Etapa 583-CZ.3-AH.7.204 — obstrução no nível dos conjuntos de 144 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{144}-D_{143}
=\binom m{144}-\binom m{143}-\sum_{r=2}^{141}\binom mr.
\]

A avaliação exata é negativa em \(m=426,427,428\) e positiva em \(m=429\). O primeiro limiar positivo na faixa auditada é
\[
\boxed{m=429}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{143}\), o termo principal é \((m-143)/144\), crescente; as razões \(\binom mr/\binom m{143}\), \(r<143\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=429,\ldots,441\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{144},3\cdot2^{m-2}\},\qquad m\ge429.
\]
Em \(m=429\), o limite é
\[
1386334847060247511928682338931952464436542398063235631303571632464218910263493989334699619281080915859948822529328089080268028133.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=144\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Resultado da CI

Workflow run: [49989218010](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49989218010) — \`completed/success\`.  
Job: \`154088524407\` — cinco testes, geração do certificado e upload concluídos.  
Artefato: \`ah7204-144set-obstruction\` (ID \`17085923756\`).  
SHA-256: \`dd4abcb7659eeeb34e63ffaf8de050ce0f5cb74690ba13b0955d84a2a2e0e074\`.

A aprovação confirma os testes e o certificado de aritmética exata; não substitui a demonstração dos lemas estruturais condicionantes.
