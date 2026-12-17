# Etapa 583-CZ.3-AH.7.167 — obstrução no nível dos conjuntos de 107 elementos

**Data:** 17/12/2026  
**Estado:** CI 49983408515 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
a diferença consecutiva é
\[
D_{107}-D_{106}
=\binom m{107}-\binom m{106}-\sum_{r=2}^{105}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=315,316,317) e positivo em (m=318). Assim, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=318}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{106}\), o termo principal é
\[
\frac{\binom m{107}}{\binom m{106}}=\frac{m-106}{107},
\]
estritamente crescente. Para todo (r<106), \(\binom mr/\binom m{106}\) decresce estritamente. A auditoria verifica a comparação por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=107), então
\[
\mu(G)\le\max\{2^m-D_{107},3\cdot2^{m-2}\},\qquad m\ge318.
\]
Em (m=318), o lado direito é
\[
533996758930118182978663315380982873078814564652597060158705676275299241714934494570691310632440.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_167_107set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_167_107set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-167.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=107), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI 1: [run 49983408515](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49983408515), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17084520036`, SHA-256 `5479ffbfb0db0ca280bcc8da1da2216cd60544370711178fc857fdf537323887`.
