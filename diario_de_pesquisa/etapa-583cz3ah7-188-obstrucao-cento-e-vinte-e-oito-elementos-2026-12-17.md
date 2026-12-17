# Etapa 583-CZ.3-AH.7.188 — obstrução no nível dos conjuntos de 128 elementos

**Data:** 17/12/2026  
**Estado:** CI 49986448262 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{128}-D_{127}
=\binom m{128}-\binom m{127}-\sum_{r=2}^{125}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=378,379,380) e positivo em (m=381). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=381}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{127}\), o termo principal é
\[
\frac{\binom m{128}}{\binom m{127}}=\frac{m-127}{128},
\]
estritamente crescente. Para todo (r<127), \(\binom mr/\binom m{127}\) decresce estritamente. O verificador testa a desigualdade por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=128), então
\[
\mu(G)\le\max\{2^m-D_{128},3\cdot2^{m-2}\},\qquad m\ge381.
\]
Em (m=381), o lado direito é
\[
4925250774539149226835826769029367926680906238248645169562556187798976947305276183959112331543980653777192171639409.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_188_128set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_188_128set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-188.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=128), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49986448262](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49986448262), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17084219147`, SHA-256 `13d5a9ac53215030177b70a08108104d2cf8bf521c724a77026b968092fe83bf`.
