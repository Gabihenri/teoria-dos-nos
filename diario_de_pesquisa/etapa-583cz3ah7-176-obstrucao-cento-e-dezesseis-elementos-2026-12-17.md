# Etapa 583-CZ.3-AH.7.176 — obstrução no nível dos conjuntos de 116 elementos

**Data:** 17/12/2026  
**Estado:** CI 49984716676 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{116}-D_{115}
=\binom m{116}-\binom m{115}-\sum_{r=2}^{114}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=342,343,344) e positivo em (m=345). Portanto, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=345}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{115}\), o termo principal é
\[
\frac{\binom m{116}}{\binom m{115}}=\frac{m-115}{116},
\]
estritamente crescente. Para todo (r<115), \(\binom mr/\binom m{115}\) decresce estritamente. O verificador compara as expressões por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=116), então
\[
\mu(G)\le\max\{2^m-D_{116},3\cdot2^{m-2}\},\qquad m\ge345.
\]
Em (m=345), o lado direito é
\[
71671831748386666326817519131114519361793638354325415062044407438786592354865252728272283677315779053427.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_176_116set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_176_116set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-176.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=116), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI 1: [run 49984716676](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49984716676), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17084027184`, SHA-256 `8f197a8e528208bc376ca6a4ac41acc4d551ddc6fdcff63e844b9d7c650d17a8`.
