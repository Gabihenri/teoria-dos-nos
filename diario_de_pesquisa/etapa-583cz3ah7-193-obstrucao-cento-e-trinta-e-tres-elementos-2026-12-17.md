# Etapa 583-CZ.3-AH.7.193 — obstrução no nível dos conjuntos de 133 elementos

**Data:** 17/12/2026  
**Estado:** CI 49987161023 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{133}-D_{132}
=\binom m{133}-\binom m{132}-\sum_{r=2}^{130}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=393,394,395) e positivo em (m=396). Logo, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=396}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{132}\), o termo principal é
\[
\frac{\binom m{133}}{\binom m{132}}=\frac{m-132}{133},
\]
estritamente crescente; para (r<132), \(\binom mr/\binom m{132}\) decresce estritamente. A implementação verifica a desigualdade por multiplicação cruzada inteira para (m=396,\ldots,408).

## Limite condicional

Sob validade dos lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton —,
\[
\mu(G)\le\max\{2^m-D_{133},3\cdot2^{m-2}\},\qquad m\ge396.
\]
Em (m=396), o lado direito é
\[
161390617380296856866857974360009170991764166958638197580909071482773485164296675233082322985950835610389378600726154856.
\]

## Auditoria computacional

Analisador: `scripts/analyze_stage583cz3ah7_193_133set_obstruction.py`.  
Testes: `scripts/tests/test_stage583cz3ah7_193_133set_obstruction.py`.  
Workflow: `.github/workflows/verify-stage583cz3ah7-193.yml`.  
Cinco testes cobrem fronteiras, diferenças inteiras, limiar, monotonicidade e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=133), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e requer auditoria matemática independente.

- CI: [run 49987161023](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49987161023), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17085448416`, SHA-256 `15ad4c830ce0b3d711c1f0c337fe04ec967b11406a49207b61d89f4fe7d78b69`.
