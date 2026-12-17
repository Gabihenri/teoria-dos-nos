# Etapa 583-CZ.3-AH.7.163 — obstrução no nível dos conjuntos de 103 elementos

**Data:** 17/12/2026  
**Estado:** CI 1 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
a diferença consecutiva é
\[
D_{103}-D_{102}
=\binom m{103}-\binom m{102}-\sum_{r=2}^{101}\binom mr.
\]

A aritmética inteira dá sinal negativo em (m=303,304,305) e positivo em (m=306). Assim, o primeiro limiar positivo é
\[
\boxed{m=306}.
\]

Para a monotonicidade, divide-se por \(\binom m{102}\). O termo principal satisfaz
\[
\frac{\binom m{103}}{\binom m{102}}=\frac{m-102}{103},
\]
que cresce estritamente; cada razão inferior \(\binom mr/\binom m{102}\), (r<102), decresce estritamente. Logo a diferença normalizada cresce estritamente.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — se estenderem validamente a (k=103), então
\[
\mu(G)\le\max\{2^m-D_{103},3\cdot2^{m-2}\},\qquad m\ge306.
\]
Em (m=306), o lado direito é:
\[
130370302459963567560193403015302810639755558365704119334755303329324725973546623425721236400.
\]

## Auditoria computacional

- Script: `scripts/analyze_stage583cz3ah7_163_103set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_163_103set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-163.yml`.
- Cinco testes cobrem fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica aritmética inteira e execução do código. Não prova a extensão dos lemas estruturais a (k=103), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional até auditoria independente.

- CI 1: [run 49982829511](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49982829511), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17083905977`, SHA-256 `eabf8a581c012327d6dae5e738c15041667a40a84334033515d89163c9a1e830`.
