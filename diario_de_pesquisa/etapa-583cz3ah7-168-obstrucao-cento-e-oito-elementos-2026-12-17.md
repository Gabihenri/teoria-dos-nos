# Etapa 583-CZ.3-AH.7.168 — obstrução no nível dos conjuntos de 108 elementos

**Data:** 17/12/2026  
**Estado:** CI 49983548413 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{108}-D_{107}
=\binom m{108}-\binom m{107}-\sum_{r=2}^{106}\binom mr.
\]

A avaliação inteira exata fornece sinal negativo em (m=318,319,320) e positivo em (m=321). Logo, o primeiro limiar positivo na faixa auditada é
\[
\boxed{m=321}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{107}\), o termo principal é
\[
\frac{\binom m{108}}{\binom m{107}}=\frac{m-107}{108},
\]
estritamente crescente. Para todo (r<107), \(\binom mr/\binom m{107}\) decresce estritamente. A auditoria verifica a comparação por multiplicação cruzada inteira.

## Limite condicional

Se os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — forem válidos para (k=108), então
\[
\mu(G)\le\max\{2^m-D_{108},3\cdot2^{m-2}\},\qquad m\ge321.
\]
Em (m=321), o lado direito é
\[
4271974071507911044821046429529914729912345575880711182659015670889686054707307700131862879867511.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_168_108set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_168_108set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-168.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica código e aritmética inteira; não demonstra a extensão dos lemas estruturais a (k=108), nem atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e exige auditoria matemática independente.

- CI 1: [run 49983548413](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49983548413), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17083632402`, SHA-256 `b432466753b53d22219a5ca46157447f1dc78ef792cb69defadf054c5638c975`.
