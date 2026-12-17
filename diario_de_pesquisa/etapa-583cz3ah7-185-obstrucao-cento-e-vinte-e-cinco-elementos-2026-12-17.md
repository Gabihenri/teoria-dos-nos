# Etapa 583-CZ.3-AH.7.185 — obstrução no nível dos conjuntos de 125 elementos

**Data:** 17/12/2026  
**Estado:** CI 49986023936 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{125}-D_{124}
=\binom m{125}-\binom m{124}-\sum_{r=2}^{122}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=369,370,371) e positivo em (m=372). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=372}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{124}\), o termo principal é
\[
\frac{\binom m{125}}{\binom m{124}}=\frac{m-124}{125},
\]
estritamente crescente. Para todo (r<124), \(\binom mr/\binom m{124}\) decresce estritamente. O verificador testa a desigualdade por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=125), então
\[
\mu(G)\le\max\{2^m-D_{125},3\cdot2^{m-2}\},\qquad m\ge372.
\]
Em (m=372), o lado direito é
\[
9619630419007468160475246099682821631018389280049120236373540248773388712890495026509579728353338924387451544776.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_185_125set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_185_125set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-185.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=125), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49986023936](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49986023936), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17084883321`, SHA-256 `8be5f6b1ce7768f36b160b105a63a3b1d5bb9e3651420f3b6f0bd88f403b1488`.
