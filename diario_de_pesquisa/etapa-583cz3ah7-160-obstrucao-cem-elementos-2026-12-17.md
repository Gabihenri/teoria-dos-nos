# Etapa 583-CZ.3-AH.7.160 — obstrução no nível dos conjuntos de 100 elementos

**Data:** 17/12/2026  
**Estado:** CI 5 aprovada; certificado computacional gerado. Conclusão restrita à comparação algébrica exata.

## Comparação de déficits

A família de expressões é
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr.
\]
Logo,
\[
D_{100}-D_{99}
=\binom m{100}-\binom m{99}-\sum_{r=2}^{98}\binom mr.
\]

A avaliação inteira fornece sinal negativo em (m=294,295,296) e positivo em (m=297). Portanto, o primeiro limiar positivo é:
\[
\boxed{m=297}.
\]

Para (m\ge100), dividindo por \(\binom m{100}\), cada razão \(\binom mr/\binom m{100}\), com (r<100), decresce estritamente com (m). Assim, a razão normalizada de (D_{100}-D_{99}) cresce estritamente; isso prova que não há um limiar positivo anterior a 297 depois de conferir os três valores inteiros anteriores.

## Consequência condicional

Se os lemas estruturais da cadeia anterior (contagem das famílias geradoras mínimas, exceção em estrela e caso com singleton) forem válidos no nível (k=100), o limite correspondente é
\[
\mu(G)\le\max\{2^m-D_{100},3\cdot2^{m-2}\},\qquad m\ge297.
\]
Em (m=297), o lado direito é:
\[
254629496955638072298552585597386472713142515853365154504657050236008485433319720867865111.
\]

## Auditoria

- Script: `scripts/analyze_stage583cz3ah7_160_100set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_160_100set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-160.yml`.
- Cinco testes: fórmula, quatro diferenças inteiras, limiar, monotonicidade normalizada e limite condicional.

## Limites

Esta etapa certifica a álgebra exata da sequência (D_k) e o limiar. Não re-prova os lemas combinatórios herdados, não prova atingibilidade/optimalidade e não reivindica novidade. A extensão estrutural ao caso 100 deve permanecer condicional até revisão independente do lema de famílias geradoras.

- CI final: [run 49982321610](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49982321610), `completed/success`; cinco testes, certificado e upload aprovados. Artefato ID `17083472318`, SHA-256 `63091131be90da31a24531ccd5fd3b5033b1eb02b0051ac4118c92dac0bbf23a`.
- A primeira execução falhou em duas asserções de fronteira mal formuladas; o log foi inspecionado, os testes foram corrigidos e a CI final passou. A falha inicial não foi ocultada.
