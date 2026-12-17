# Etapa 583-CZ.3-AH.7.162 — obstrução no nível dos conjuntos de 102 elementos

**Data:** 17/12/2026  
**Estado:** CI 1 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
a diferença consecutiva é
\[
D_{102}-D_{101}
=\binom m{102}-\binom m{101}-\sum_{r=2}^{100}\binom mr.
\]

A avaliação inteira fornece sinal negativo em (m=300,301,302) e positivo em (m=303). O primeiro limiar positivo é, portanto,
\[
\boxed{m=303}.
\]

Dividindo a diferença por \(\binom m{101}\), cada razão \(\binom mr/\binom m{101}\), com (r<101), decresce estritamente em (m). Logo a razão normalizada cresce estritamente, e os três valores negativos anteriores identificam o primeiro limiar.

## Consequência condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=102), o limite correspondente é
\[
\mu(G)\le\max\{2^m-D_{102},3\cdot2^{m-2}\},\qquad m\ge303.
\]
Em (m=303), o lado direito é:
\[
16296287806855380306970417822241541191412595516223788918788348726477095876894701751766877991.
\]

## Auditoria computacional

- Script: `scripts/analyze_stage583cz3ah7_162_102set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_162_102set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-162.yml`.
- Cinco testes: fórmula nas fronteiras, quatro diferenças inteiras, primeiro limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A automação certifica aritmética inteira e consistência do cálculo. Não prova a extensão dos lemas estruturais a (k=102), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional até revisão independente do argumento estrutural.

- CI 1: [run 49982675245](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49982675245), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17082818815`, SHA-256 `f6feb49a4bd71a6f4566c74d9a58090b4efbdfb77d6513ffeea8b1711dc9c47d`.
