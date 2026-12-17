# Etapa 583-CZ.3-AH.7.173 — obstrução no nível dos conjuntos de 113 elementos

**Data:** 17/12/2026  
**Estado:** CI 49984249029 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{113}-D_{112}
=\binom m{113}-\binom m{112}-\sum_{r=2}^{111}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=333,334,335) e positivo em (m=336). Assim, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=336}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{112}\), o termo principal é
\[
\frac{\binom m{113}}{\binom m{112}}=\frac{m-112}{113},
\]
estritamente crescente. Para todo (r<112), \(\binom mr/\binom m{112}\) decresce estritamente. A auditoria verifica a comparação por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=113), então
\[
\mu(G)\le\max\{2^m-D_{113},3\cdot2^{m-2}\},\qquad m\ge336.
\]
Em (m=336), o lado direito é
\[
139984046381718556759736566854632197126259536962456343806790676707953925595173123407419766621792772064.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_173_113set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_173_113set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-173.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=113), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI 1: [run 49984249029](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49984249029), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17084766025`, SHA-256 `87567536483c76d23d3da18360be137c6bf9f7ca62fed828435241581fca3d68`.
