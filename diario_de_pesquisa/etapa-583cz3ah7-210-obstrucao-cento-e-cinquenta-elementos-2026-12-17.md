# Etapa 583-CZ.3-AH.7.210 — obstrução no nível dos conjuntos de 150 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{150}-D_{149}
=\binom m{150}-\binom m{149}-\sum_{r=2}^{147}\binom mr.
\]

A avaliação exata é negativa em \(m=444,445,446\) e positiva em \(m=447\). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=447}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{149}\), o termo principal é \((m-149)/150\), crescente; as razões \(\binom mr/\binom m{149}\), \(r<149\), decrescem. O código verifica a desigualdade por multiplicação cruzada inteira em \(m=447,\ldots,459\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{150},3\cdot2^{m-2}\},\qquad m\ge447.
\]
Em \(m=447\), o limite é
\[
363419362147789166420276130710954156920612274886289774745937323195287175378212235237848074248144942000066436208936357793349793280918421.
\]

## Auditoria e limites

O analisador e cinco testes auditam fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional. A CI verifica código e aritmética, não prova a extensão dos lemas estruturais a \(k=150\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Resultado da CI

Workflow run: [49990405791](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49990405791) — \`completed/success\`.  
Job: \`154092404222\` — cinco testes, geração do certificado e upload concluídos.  
Artefato: \`ah7210-150set-obstruction\` (ID \`17086472429\`).  
SHA-256: \`15e10e2c5678782a16b0f5befa7aa416ab713de6c0cb22fde7f4982d6409db2a\`.

A aprovação confirma os testes e o certificado de aritmética exata; não substitui a demonstração dos lemas estruturais condicionantes.
