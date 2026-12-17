# Etapa 583-CZ.3-AH.7.169 — obstrução no nível dos conjuntos de 109 elementos

**Data:** 17/12/2026  
**Estado:** CI 49983694146 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{109}-D_{108}
=\binom m{109}-\binom m{108}-\sum_{r=2}^{107}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=321,322,323) e positivo em (m=324). Logo, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=324}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{108}\), o termo principal é
\[
\frac{\binom m{109}}{\binom m{108}}=\frac{m-108}{109},
\]
estritamente crescente. Para todo (r<108), \(\binom mr/\binom m{108}\) decresce estritamente. A auditoria verifica a comparação por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=109), então
\[
\mu(G)\le\max\{2^m-D_{109},3\cdot2^{m-2}\},\qquad m\ge324.
\]
Em (m=324), o lado direito é
\[
34175792572509274913636103367586004485010535797839256938199443872843428154929965666766990382886824.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_169_109set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_169_109set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-169.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=109), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI 1: [run 49983694146](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49983694146), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17084326920`, SHA-256 `06f1ec19e92456cd030a50963500c92af169b99047ac0b9466ce90e2564a5307`.
