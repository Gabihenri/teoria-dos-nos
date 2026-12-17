# Etapa 583-CZ.3-AH.7.186 — obstrução no nível dos conjuntos de 126 elementos

**Data:** 17/12/2026  
**Estado:** CI 49986154462 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{126}-D_{125}
=\binom m{126}-\binom m{125}-\sum_{r=2}^{123}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=372,373,374) e positivo em (m=375). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=375}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{125}\), o termo principal é
\[
\frac{\binom m{126}}{\binom m{125}}=\frac{m-125}{126},
\]
estritamente crescente. Para todo (r<125), \(\binom mr/\binom m{125}\) decresce estritamente. O verificador testa a desigualdade por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=126), então
\[
\mu(G)\le\max\{2^m-D_{126},3\cdot2^{m-2}\},\qquad m\ge375.
\]
Em (m=375), o lado direito é
\[
76957043352104991379627830437612121566557893125631755841677299950344431543010879268989149254438407101212787846943.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_186_126set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_186_126set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-186.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=126), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49986154462](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49986154462), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17084587793`, SHA-256 `816c70c87f320712d1b8e1a7e749794ad00a9ef029e37e7fce8fb9bfaf3121aa`.
