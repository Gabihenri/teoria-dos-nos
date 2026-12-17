# Etapa 583-CZ.3-AH.7.161 — obstrução no nível dos conjuntos de 101 elementos

**Data:** 17/12/2026  
**Estado:** CI 1 aprovada; certificado computacional gerado. Escopo algébrico exato, com extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{101}-D_{100}
=\binom m{101}-\binom m{100}-\sum_{r=2}^{99}\binom mr.
\]

A aritmética inteira dá sinal negativo em (m=297,298,299) e positivo em (m=300). Logo, o primeiro limiar positivo é
\[
\boxed{m=300}.
\]

Dividindo por \(\binom m{101}\), cada razão \(\binom mr/\binom m{101}\), com (r<101), decresce estritamente em (m). Portanto a razão normalizada de (D_{101}-D_{100}) cresce estritamente. Os três sinais anteriores, junto com essa monotonicidade, fixam o primeiro limiar.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e separação do caso singleton — se estenderem validamente a (k=101), segue o limite:
\[
\mu(G)\le\max\{2^m-D_{101},3\cdot2^{m-2}\},\qquad m\ge300.
\]
Em (m=300), o lado direito é:
\[
2037035975760742050705884585263043652678771856364700045387703239655085004978685303383052376.
\]

## Auditoria computacional

- Script: `scripts/analyze_stage583cz3ah7_161_101set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_161_101set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-161.yml`.
- Cinco testes cobrem fórmula, quatro diferenças exatas, limiar, monotonicidade por multiplicação cruzada inteira e limite condicional.

## Limites lógicos

A CI testa a álgebra e os valores numéricos. Não re-prova o lema estrutural para 101 elementos, não estabelece atingibilidade nem optimalidade e não reivindica novidade. A afirmação combinatória permanece condicional até auditoria independente do argumento estrutural.

- CI 1: [run 49982504159](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49982504159), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17082643503`, SHA-256 `a4bedc295c1bd9e2326674f064d6a9f9a4fb478706ca125f088bae0a79fd084e`.
