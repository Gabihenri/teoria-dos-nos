# Etapa 583-CZ.3-AH.7.175 — obstrução no nível dos conjuntos de 115 elementos

**Data:** 17/12/2026  
**Estado:** CI 49984551887 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{115}-D_{114}
=\binom m{115}-\binom m{114}-\sum_{r=2}^{113}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=339,340,341) e positivo em (m=342). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=342}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{114}\), o termo principal é
\[
\frac{\binom m{115}}{\binom m{114}}=\frac{m-114}{115},
\]
estritamente crescente. Para todo (r<114), \(\binom mr/\binom m{114}\) decresce estritamente. O verificador compara as expressões por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=115), então
\[
\mu(G)\le\max\{2^m-D_{115},3\cdot2^{m-2}\},\qquad m\ge342.
\]
Em (m=342), o lado direito é
\[
8958978968515829967735036675019804316503793707133284339398205295424773703401516688474910090669016872312.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_175_115set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_175_115set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-175.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=115), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI 1: [run 49984551887](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49984551887), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17084282060`, SHA-256 `315453f977c23efe55733e0af4dc6dccf19813f4b3a7e6a72126dd5bf60693ec`.
