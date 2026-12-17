# Etapa 583-CZ.3-AH.7.180 — obstrução no nível dos conjuntos de 120 elementos

**Data:** 17/12/2026  
**Estado:** CI 49985290251 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{120}-D_{119}
=\binom m{120}-\binom m{119}-\sum_{r=2}^{117}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=354,355,356) e positivo em (m=357). Logo, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=357}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{119}\), o termo principal é
\[
\frac{\binom m{120}}{\binom m{119}}=\frac{m-119}{120},
\]
estritamente crescente. Para todo (r<119), \(\binom mr/\binom m{119}\) decresce estritamente. O verificador testa a desigualdade por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=120), então
\[
\mu(G)\le\max\{2^m-D_{120},3\cdot2^{m-2}\},\qquad m\ge357.
\]
Em (m=357), o lado direito é
\[
293567822844148868096377745308722566709796352138448667106721602031019789139044421429635273781319661412626331.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_180_120set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_180_120set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-180.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=120), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI: [run 49985290251](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49985290251), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17085220404`, SHA-256 `c21e1daafd1ee170f211d3187466b13b2c6cdc1564984a038860fc925f042dba`.
