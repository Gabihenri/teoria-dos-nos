# Etapa 583-CZ.3-AH.7.222 — obstrução no nível dos conjuntos de 162 elementos

**Data:** 17/12/2026  
**Estado:** cálculo inteiro independente concluído; submetido à CI.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{162}-D_{161}
=\binom m{162}-\binom m{161}-\sum_{r=2}^{160}\binom mr.
\]

O valor é negativo em \(m=480,481,482\) e positivo em \(m=483\). Assim, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=483}.
\]

## Monotonicidade normalizada

Após divisão por \(\binom m{161}\), o termo principal \((m-161)/162\) cresce, enquanto as razões \(\binom mr/\binom m{161}\), para \(r<161\), decrescem. A implementação verifica a desigualdade por multiplicação cruzada inteira em \(m=483,\ldots,495\).

## Limite condicional

Sob validade dos lemas estruturais herdados (famílias geradoras mínimas, exceção em estrela e singleton),
\[
\mu(G)\le\max\{2^m-D_{162},3\cdot2^{m-2}\},\qquad m\ge483.
\]
Em \(m=483\), o limite calculado é
\[
24973988402527823297174208508529402973584431993518469520372002116817641386123927004340011590624425800863502042201030898321576291071538113160490789.
\]

## Auditoria e limites

Cinco testes verificam as identidades de fronteira, a identidade da diferença, os sinais, o primeiro limiar, a monotonicidade e o limite condicional. A CI valida implementação e aritmética, não prova a extensão dos lemas estruturais a \(k=162\), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.


## Registro de CI

- Run: \`49992956489\`
- Job: \`154100755797\`
- Resultado: \`completed / success\`
- Cinco testes aprovados; certificado JSON gerado e enviado.
- Artefato: \`ah7222-162set-obstruction\` (ID \`17087454381\`)
- SHA-256: \`3fcd74867fed4278e00954d85ea3f71fcee5e54f4085b79dee9ebfc99052c853\`

A homologação é computacional: não prova a extensão dos lemas estruturais, atingibilidade, optimalidade ou novidade matemática.
