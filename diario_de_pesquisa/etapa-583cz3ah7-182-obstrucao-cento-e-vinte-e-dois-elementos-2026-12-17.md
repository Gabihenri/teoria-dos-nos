# Etapa 583-CZ.3-AH.7.182 — obstrução no nível dos conjuntos de 122 elementos

**Data:** 17/12/2026  
**Estado:** CI 49985575838 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{122}-D_{121}
=\binom m{122}-\binom m{121}-\sum_{r=2}^{119}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=360,361,362) e positivo em (m=363). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=363}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{121}\), o termo principal é
\[
\frac{\binom m{122}}{\binom m{121}}=\frac{m-121}{122},
\]
estritamente crescente. Para todo (r<121), \(\binom mr/\binom m{121}\) decresce estritamente. O verificador testa a desigualdade por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=122), então
\[
\mu(G)\le\max\{2^m-D_{122},3\cdot2^{m-2}\},\qquad m\ge363.
\]
Em (m=363), o lado direito é
\[
18788340662075782524313034417329168496136860925563908132101065664628945160502044960732532643141864167040448831.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_182_122set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_182_122set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-182.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=122), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49985575838](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49985575838), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17084293075`, SHA-256 `d1fa7fa46cdf640135c1e990cfcb1af570dc83f0774cfce92adea96a26aceb2a`.
