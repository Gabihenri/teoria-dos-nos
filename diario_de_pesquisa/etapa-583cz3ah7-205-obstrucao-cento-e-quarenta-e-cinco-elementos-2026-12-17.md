# Etapa 583-CZ.3-AH.7.205 — obstrução no nível dos conjuntos de 145 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{145}-D_{144}
=\binom m{145}-\binom m{144}-\sum_{r=2}^{142}\binom mr.
\]

A avaliação exata é negativa em \(m=429,430,431\) e positiva em \(m=432\). O primeiro limiar positivo na faixa auditada é
\[
\boxed{m=432}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{144}\), o termo principal é \((m-144)/145\), crescente; as razões \(\binom mr/\binom m{144}\), \(r<144\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=432,\ldots,444\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{145},3\cdot2^{m-2}\},\qquad m\ge432.
\]
Em \(m=432\), o limite é
\[
11090678776482190476895253346315108320644721714729581238509645778807987346332006121717813961085241593498712752342704322279927008864.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=145\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Resultado da CI

Workflow run: [49989412417](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49989412417) — \`completed/success\`.  
Job: \`154089156930\` — cinco testes, geração do certificado e upload concluídos.  
Artefato: \`ah7205-145set-obstruction\` (ID \`17086682285\`).  
SHA-256: \`8d29e66ecc8b033ad3332c119475463f21bb7377be07001d5541641595a14bf4\`.

A aprovação confirma os testes e o certificado de aritmética exata; não substitui a demonstração dos lemas estruturais condicionantes.
