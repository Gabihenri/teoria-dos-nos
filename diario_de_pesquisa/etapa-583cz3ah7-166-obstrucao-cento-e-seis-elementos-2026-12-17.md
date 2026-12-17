# Etapa 583-CZ.3-AH.7.166 — obstrução no nível dos conjuntos de 106 elementos

**Data:** 17/12/2026  
**Estado:** submetida à CI; conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
a diferença consecutiva é
\[
D_{106}-D_{105}
=\binom m{106}-\binom m{105}-\sum_{r=2}^{104}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=312,313,314) e positivo em (m=315). Portanto,
\[
\boxed{m=315}
\]
é o primeiro limiar positivo observado na faixa auditada.

## Monotonicidade normalizada

Dividindo por \(\binom m{105}\), o termo principal torna-se
\[
\frac{\binom m{106}}{\binom m{105}}=\frac{m-105}{106},
\]
que cresce estritamente. Para todo (r<105), \(\binom mr/\binom m{105}\) decresce estritamente. Assim, a diferença normalizada cresce estritamente.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=106), então
\[
\mu(G)\le\max\{2^m-D_{106},3\cdot2^{m-2}\},\qquad m\ge315.
\]
Em (m=315), o lado direito é
\[
66749594865007746358293363236523535528346118544953539846738343787648607440608607981879962754823.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_166_106set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_166_106set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-166.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=106), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.
