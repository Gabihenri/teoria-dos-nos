# Etapa 583-CZ.3-AH.7.171 — obstrução no nível dos conjuntos de 111 elementos

**Data:** 17/12/2026  
**Estado:** CI 49983979981 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{111}-D_{110}
=\binom m{111}-\binom m{110}-\sum_{r=2}^{109}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=327,328,329) e positivo em (m=330). Assim, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=330}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{110}\), o termo principal é
\[
\frac{\binom m{111}}{\binom m{110}}=\frac{m-110}{111},
\]
estritamente crescente. Para todo (r<110), \(\binom mr/\binom m{110}\) decresce estritamente. A auditoria verifica a comparação por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=111), então
\[
\mu(G)\le\max\{2^m-D_{111},3\cdot2^{m-2}\},\qquad m\ge330.
\]
Em (m=330), o lado direito é
\[
2187250724684147064338542692761416704537979118654135063866365543256802218735794571157488597042648464.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_171_111set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_171_111set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-171.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=111), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI 1: [run 49983979981](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49983979981), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17084820243`, SHA-256 `6df6dce287a58d6fc18d8fb4861ab98c20258ee4d9c6998da7b82ff463a4140f`.
