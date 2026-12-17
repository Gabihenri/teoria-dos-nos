# Etapa 583-CZ.3-AH.7.191 — obstrução no nível dos conjuntos de 131 elementos

**Data:** 17/12/2026  
**Estado:** CI 49986875440 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{131}-D_{130}
=\binom m{131}-\binom m{130}-\sum_{r=2}^{128}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=387,388,389) e positivo em (m=390). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=390}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{130}\), o termo principal é
\[
\frac{\binom m{131}}{\binom m{130}}=\frac{m-130}{131},
\]
estritamente crescente. Para todo (r<130), \(\binom mr/\binom m{130}\) decresce estritamente. O verificador testa a desigualdade por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=131), então
\[
\mu(G)\le\max\{2^m-D_{131},3\cdot2^{m-2}\},\qquad m\ge390.
\]
Em (m=390), o lado direito é
\[
2521728396566221613249684248065574658232162773386667041689976466226058551206875261419929268109376191883191243254773764.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_191_131set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_191_131set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-191.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=131), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49986875440](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49986875440), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17085173585`, SHA-256 `e13f5f1fe257206056c0926fc6bfb9a825e8ef2174d90cac035e243fb864e66e`.
