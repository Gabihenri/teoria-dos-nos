# Etapa 583-CZ.3-AH.7.194 — obstrução no nível dos conjuntos de 134 elementos

**Data:** 17/12/2026  
**Estado:** CI 49987312582 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{134}-D_{133}
=\binom m{134}-\binom m{133}-\sum_{r=2}^{131}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=396,397,398) e positivo em (m=399). Assim, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=399}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{133}\), o termo principal é
\[
\frac{\binom m{134}}{\binom m{133}}=\frac{m-133}{134},
\]
estritamente crescente. Para todo (r<133), \(\binom mr/\binom m{133}\) decresce estritamente. O código verifica a desigualdade por multiplicação cruzada inteira para (m=399,\ldots,411).

## Limite condicional

Sob validade dos lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton —,
\[
\mu(G)\le\max\{2^m-D_{134},3\cdot2^{m-2}\},\qquad m\ge399.
\]
Em (m=399), o lado direito é
\[
1291124939042553045670995060006824461692230425725904619775211592419393857145180419933831181859894850733745449320602298093.
\]

## Auditoria computacional

Analisador: `scripts/analyze_stage583cz3ah7_194_134set_obstruction.py`.  
Testes: `scripts/tests/test_stage583cz3ah7_194_134set_obstruction.py`.  
Workflow: `.github/workflows/verify-stage583cz3ah7-194.yml`.  
Cinco testes cobrem fórmulas de fronteira, diferenças inteiras, limiar, monotonicidade e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=134), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49987312582](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49987312582), repetida após correção do terminador de linha JSON, `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato mais recente ID `17085636813`, SHA-256 `9b161bdcfb4c632049a6bd5c075e8a41bee7ba7fbee5b3a8f70243a709285b2b`.
