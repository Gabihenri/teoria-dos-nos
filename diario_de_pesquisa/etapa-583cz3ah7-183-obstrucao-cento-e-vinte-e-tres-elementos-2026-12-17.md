# Etapa 583-CZ.3-AH.7.183 — obstrução no nível dos conjuntos de 123 elementos

**Data:** 17/12/2026  
**Estado:** CI 49985717666 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{123}-D_{122}
=\binom m{123}-\binom m{122}-\sum_{r=2}^{120}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=363,364,365) e positivo em (m=366). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=366}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{122}\), o termo principal é
\[
\frac{\binom m{123}}{\binom m{122}}=\frac{m-122}{123},
\]
estritamente crescente. Para todo (r<122), \(\binom mr/\binom m{122}\) decresce estritamente. O verificador testa a desigualdade por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=123), então
\[
\mu(G)\le\max\{2^m-D_{123},3\cdot2^{m-2}\},\qquad m\ge366.
\]
Em (m=366), o lado direito é
\[
150306725296758655569052472402975996647658989524980009626595088611950774505627456277040273415289864985215518280.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_183_123set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_183_123set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-183.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=123), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49985717666](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49985717666), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17083969222`, SHA-256 `86d84f1bbd1e6d6322a8960975217f479a3a6bbdbd356648a7316e79e81e4dee`.
