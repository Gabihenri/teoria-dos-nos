# Etapa 583-CZ.3-AH.7.174 — obstrução no nível dos conjuntos de 114 elementos

**Data:** 17/12/2026  
**Estado:** CI 49984397089 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{114}-D_{113}
=\binom m{114}-\binom m{113}-\sum_{r=2}^{112}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=336,337,338) e positivo em (m=339). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=339}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{113}\), o termo principal é
\[
\frac{\binom m{114}}{\binom m{113}}=\frac{m-113}{114},
\]
estritamente crescente. Para todo (r<113), \(\binom mr/\binom m{113}\) decresce estritamente. O verificador compara as expressões por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=114), então
\[
\mu(G)\le\max\{2^m-D_{114},3\cdot2^{m-2}\},\qquad m\ge339.
\]
Em (m=339), o lado direito é
\[
1119872371059602199160709795225703879684849571881127576467121526173250033801398544677041357628646902319.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_174_114set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_174_114set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-174.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=114), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI 1: [run 49984397089](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49984397089), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17084686506`, SHA-256 `295fa0809dbc958b23579775925e6fb8a940ab55ce0fa06dfe7f9a97182c9f1f`.
