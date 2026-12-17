# Etapa 583-CZ.3-AH.7.189 — obstrução no nível dos conjuntos de 129 elementos

**Data:** 17/12/2026  
**Estado:** CI 49986589685 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{129}-D_{128}
=\binom m{129}-\binom m{128}-\sum_{r=2}^{126}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=381,382,383) e positivo em (m=384). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=384}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{128}\), o termo principal é
\[
\frac{\binom m{129}}{\binom m{128}}=\frac{m-128}{129},
\]
estritamente crescente. Para todo (r<128), \(\binom mr/\binom m{128}\) decresce estritamente. O verificador testa a desigualdade por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=129), então
\[
\mu(G)\le\max\{2^m-D_{129},3\cdot2^{m-2}\},\qquad m\ge384.
\]
Em (m=384), o lado direito é
\[
39402006196326638251791112300999623728720138866824222936237066913381626118205964144794098809383112968909474696492800.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_189_129set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_189_129set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-189.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=129), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49986589685](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49986589685), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17084884245`, SHA-256 `d6d83fafd27ea307dd4c59d82fb8cf758cb59dcebf4d1a87db355f8c2cdae4b5`.
