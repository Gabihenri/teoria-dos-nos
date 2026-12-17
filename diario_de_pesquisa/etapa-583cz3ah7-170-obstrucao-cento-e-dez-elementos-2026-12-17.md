# Etapa 583-CZ.3-AH.7.170 — obstrução no nível dos conjuntos de 110 elementos

**Data:** 17/12/2026  
**Estado:** CI 49983850558 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{110}-D_{109}
=\binom m{110}-\binom m{109}-\sum_{r=2}^{108}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=324,325,326) e positivo em (m=327). Logo, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=327}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{109}\), o termo principal é
\[
\frac{\binom m{110}}{\binom m{109}}=\frac{m-109}{110},
\]
estritamente crescente. Para todo (r<109), \(\binom mr/\binom m{109}\) decresce estritamente. A auditoria verifica a comparação por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=110), então
\[
\mu(G)\le\max\{2^m-D_{110},3\cdot2^{m-2}\},\qquad m\ge327.
\]
Em (m=327), o lado direito é
\[
273406340583044797113620800203045705990273993170769596430300159806143117321785408350228052665887199.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_170_110set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_170_110set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-170.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=110), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI 1: [run 49983850558](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49983850558), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17083768897`, SHA-256 `ed4a309870c5d2611525100dbb315e01a95e91446bc39923d209d8a8d2e48fad`.
