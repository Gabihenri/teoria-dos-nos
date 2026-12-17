# Etapa 583-CZ.3-AH.7.179 — obstrução no nível dos conjuntos de 119 elementos

**Data:** 17/12/2026  
**Estado:** CI 49985168485 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{119}-D_{118}
=\binom m{119}-\binom m{118}-\sum_{r=2}^{116}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=351,352,353) e positivo em (m=354). Logo, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=354}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{118}\), o termo principal é
\[
\frac{\binom m{119}}{\binom m{118}}=\frac{m-118}{119},
\]
estritamente crescente. Para todo (r<118), \(\binom mr/\binom m{118}\) decresce estritamente. O verificador testa a desigualdade por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=119), então
\[
\mu(G)\le\max\{2^m-D_{119},3\cdot2^{m-2}\},\qquad m\ge354.
\]
Em (m=354), o lado direito é
\[
36695977855454392741241527388493649820135925225051657882231075265500791180127360334009108502611875060802784.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_179_119set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_179_119set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-179.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=119), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49985168485](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49985168485), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17084422277`, SHA-256 `943813630134ec92c06bc6436fd7ff39f057b98e22734da082c392c3b89f4e0f`.
