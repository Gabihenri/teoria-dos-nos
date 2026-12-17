# Etapa 583-CZ.3-AH.7.184 — obstrução no nível dos conjuntos de 124 elementos

**Data:** 17/12/2026  
**Estado:** CI 49985878994 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{124}-D_{123}
=\binom m{124}-\binom m{123}-\sum_{r=2}^{121}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=366,367,368) e positivo em (m=369). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=369}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{123}\), o termo principal é
\[
\frac{\binom m{124}}{\binom m{123}}=\frac{m-123}{124},
\]
estritamente crescente. Para todo (r<123), \(\binom mr/\binom m{123}\) decresce estritamente. O verificador testa a desigualdade por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=124), então
\[
\mu(G)\le\max\{2^m-D_{124},3\cdot2^{m-2}\},\qquad m\ge369.
\]
Em (m=369), o lado direito é
\[
1202453802375085808574720195693325778124957187120293500679362073591680078195815471476780392515912892432965799099.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_184_124set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_184_124set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-184.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=124), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49985878994](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49985878994), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17085620512`, SHA-256 `f73fa982007f47f1b19137651681c25ae4ffe00ea88933a30965ba9dc0b1f625`.
