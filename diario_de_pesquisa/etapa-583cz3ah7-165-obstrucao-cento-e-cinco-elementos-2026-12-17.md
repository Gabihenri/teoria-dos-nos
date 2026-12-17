# Etapa 583-CZ.3-AH.7.165 — obstrução no nível dos conjuntos de 105 elementos

**Data:** 17/12/2026  
**Estado:** CI 1 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{105}-D_{104}
=\binom m{105}-\binom m{104}-\sum_{r=2}^{103}\binom mr.
\]

A avaliação por inteiros exatos dá sinal negativo em (m=309,310,311) e positivo em (m=312). Portanto, o primeiro limiar positivo é
\[
\boxed{m=312}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{104}\), o termo principal é
\[
\frac{\binom m{105}}{\binom m{104}}=\frac{m-104}{105},
\]
estritamente crescente. Cada razão inferior \(\binom mr/\binom m{104}\), (r<104), decresce estritamente. A diferença normalizada cresce, portanto, estritamente.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — se estenderem validamente a (k=105), então
\[
\mu(G)\le\max\{2^m-D_{105},3\cdot2^{m-2}\},\qquad m\ge312.
\]
Em (m=312), o lado direito é
\[
8343699357937177374587416682104128847671497890126388838272105655166650918682527224984896203408.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_165_105set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_165_105set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-165.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI valida código e aritmética inteira; não prova que os lemas estruturais se estendam a (k=105), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional.

- CI 1: [run 49983115322](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49983115322), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17082654506`, SHA-256 `11a3c9dd7785d2315e14fa6fa5ccc5769b469ac4d2d74253ea7e5bdb7be9a064`.
