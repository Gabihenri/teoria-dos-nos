# Etapa 583-CZ.3-AH.7.181 — obstrução no nível dos conjuntos de 121 elementos

**Data:** 17/12/2026  
**Estado:** CI 49985425923 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{121}-D_{120}
=\binom m{121}-\binom m{120}-\sum_{r=2}^{118}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=357,358,359) e positivo em (m=360). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=360}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{120}\), o termo principal é
\[
\frac{\binom m{121}}{\binom m{120}}=\frac{m-120}{121},
\]
estritamente crescente. Para todo (r<120), \(\binom mr/\binom m{120}\) decresce estritamente. O verificador testa a desigualdade por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=121), então
\[
\mu(G)\le\max\{2^m-D_{121},3\cdot2^{m-2}\},\qquad m\ge360.
\]
Em (m=360), o lado direito é
\[
2348542582756616804618577329422343907211864361518289174176799052334548738027768210932595940654710433921059376.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_181_121set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_181_121set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-181.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=121), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49985425923](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49985425923), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17084452439`, SHA-256 `52f63a18ad303d85fb0a010906870e2f61e16101347d4cde284224acf3ca9e12`.
