# Etapa 583-CZ.3-AH.7.178 — obstrução no nível dos conjuntos de 118 elementos

**Data:** 17/12/2026  
**Estado:** CI 49985020074 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{118}-D_{117}
=\binom m{118}-\binom m{117}-\sum_{r=2}^{115}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=348,349,350) e positivo em (m=351). Assim, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=351}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{117}\), o termo principal é
\[
\frac{\binom m{118}}{\binom m{117}}=\frac{m-117}{118},
\]
estritamente crescente. Para todo (r<117), \(\binom mr/\binom m{117}\) decresce estritamente. O verificador testa a desigualdade por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=118), então
\[
\mu(G)\le\max\{2^m-D_{118},3\cdot2^{m-2}\},\qquad m\ge351.
\]
Em (m=351), o lado direito é
\[
4586997231922168636842368080263948812052635759250080513045472789675879781182676719688267212937278793384463.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_178_118set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_178_118set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-178.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=118), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49985020074](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49985020074), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17083704012`, SHA-256 `f59bb02c92e7609e5f0ae0d895a5f3c502415f7ee27bd5ca93f19f6e6352c517`.
