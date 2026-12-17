# Etapa 583-CZ.3-AH.7.203 — obstrução no nível dos conjuntos de 143 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{143}-D_{142}
=\binom m{143}-\binom m{142}-\sum_{r=2}^{140}\binom mr.
\]

A avaliação exata é negativa em \(m=423,424,425\) e positiva em \(m=426\). O primeiro limiar positivo na faixa auditada é
\[
\boxed{m=426}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{142}\), o termo principal é \((m-142)/143\), crescente; as razões \(\binom mr/\binom m{142}\), \(r<142\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=426,\ldots,438\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{143},3\cdot2^{m-2}\},\qquad m\ge426.
\]
Em \(m=426\), o limite é
\[
173291855882527003290253812200389372947369928243961719912050358405593831733012606248969386656232042973048735262373512221902497632.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=143\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Resultado da CI

Workflow run: [49989030661](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49989030661) — \`completed/success\`.  
Job: \`154087923141\` — cinco testes, geração do certificado e upload concluídos.  
Artefato: \`ah7203-143set-obstruction\` (ID \`17086970103\`).  
SHA-256: \`d01f109b81d575f1993be4b69b26be91d0bb326463ddc9b81a439aad8064b343\`.

A aprovação confirma os testes e o certificado de aritmética exata; não substitui a demonstração dos lemas estruturais condicionantes.
