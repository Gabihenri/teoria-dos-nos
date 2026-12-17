# Etapa 583-CZ.3-AH.7.177 — obstrução no nível dos conjuntos de 117 elementos

**Data:** 17/12/2026  
**Estado:** CI 49984864386 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{117}-D_{116}
=\binom m{117}-\binom m{116}-\sum_{r=2}^{114}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=345,346,347) e positivo em (m=348). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=348}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{116}\), o termo principal é
\[
\frac{\binom m{117}}{\binom m{116}}=\frac{m-116}{117},
\]
estritamente crescente. Para todo (r<116), \(\binom mr/\binom m{116}\) decresce estritamente. O verificador compara as expressões por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=117), então
\[
\mu(G)\le\max\{2^m-D_{117},3\cdot2^{m-2}\},\qquad m\ge348.
\]
Em (m=348), o lado direito é
\[
573374653988826652114415453325410935878214052860453911436269680406514033685010457628727792833378513959608.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_177_117set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_177_117set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-177.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=117), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI 1: [run 49984864386](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49984864386), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17084831740`, SHA-256 `34728bbc3c40ff0f1f9cb23d3d3e19a6f8de19879fd6dd48972641a4516bcff5`.
