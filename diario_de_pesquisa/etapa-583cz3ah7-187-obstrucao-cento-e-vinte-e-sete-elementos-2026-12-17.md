# Etapa 583-CZ.3-AH.7.187 — obstrução no nível dos conjuntos de 127 elementos

**Data:** 17/12/2026  
**Estado:** CI 49986314607 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{127}-D_{126}
=\binom m{127}-\binom m{126}-\sum_{r=2}^{124}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=375,376,377) e positivo em (m=378). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=378}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{126}\), o termo principal é
\[
\frac{\binom m{127}}{\binom m{126}}=\frac{m-126}{127},
\]
estritamente crescente. Para todo (r<126), \(\binom mr/\binom m{126}\) decresce estritamente. O verificador testa a desigualdade por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=127), então
\[
\mu(G)\le\max\{2^m-D_{127},3\cdot2^{m-2}\},\qquad m\ge378.
\]
Em (m=378), o lado direito é
\[
615656346817141831160333987107927582864770802282195129292215054031365505109155376790386030200123769376687567508848.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_187_127set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_187_127set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-187.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=127), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49986314607](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49986314607), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17085675254`, SHA-256 `62db8a3f8f7f61dcd0b8f2a2a30ad7103f2827760d79d31f3dd3b5f2c17d5f36`.
