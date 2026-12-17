# Etapa 583-CZ.3-AH.7.172 — obstrução no nível dos conjuntos de 112 elementos

**Data:** 17/12/2026  
**Estado:** CI 49984107388 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{112}-D_{111}
=\binom m{112}-\binom m{111}-\sum_{r=2}^{110}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=330,331,332) e positivo em (m=333). Assim, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=333}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{111}\), o termo principal é
\[
\frac{\binom m{112}}{\binom m{111}}=\frac{m-111}{112},
\]
estritamente crescente. Para todo (r<111), \(\binom mr/\binom m{111}\) decresce estritamente. A auditoria verifica a comparação por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=112), então
\[
\mu(G)\le\max\{2^m-D_{112},3\cdot2^{m-2}\},\qquad m\ge333.
\]
Em (m=333), o lado direito é
\[
17498005797605014412473901233395695129626794131119554200608032092362683555346901859207122789776874027.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_172_112set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_172_112set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-172.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=112), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI 1: [run 49984107388](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49984107388), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17082874655`, SHA-256 `d7837936f4cecaf0b462260546b893b18d36e579206ec70560facf06f38d117c`.
