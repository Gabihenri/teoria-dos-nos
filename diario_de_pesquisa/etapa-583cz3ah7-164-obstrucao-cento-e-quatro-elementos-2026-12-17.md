# Etapa 583-CZ.3-AH.7.164 — obstrução no nível dos conjuntos de 104 elementos

**Data:** 17/12/2026  
**Estado:** CI 1 aprovada; certificado computacional gerado. Conclusão algébrica exata, extensão combinatória condicional.

## Comparação dos déficits

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{104}-D_{103}
=\binom m{104}-\binom m{103}-\sum_{r=2}^{102}\binom mr.
\]

A aritmética inteira exata fornece sinal negativo em (m=306,307,308) e positivo em (m=309). O primeiro limiar positivo é, portanto,
\[
\boxed{m=309}.
\]

## Monotonicidade normalizada

Dividindo por \(\binom m{103}\), o termo principal fica
\[
\frac{\binom m{104}}{\binom m{103}}=\frac{m-103}{104},
\]
estritamente crescente. Para cada (r<103), a razão \(\binom mr/\binom m{103}\) é estritamente decrescente. Logo a diferença normalizada cresce estritamente.

## Limite condicional

Sob a hipótese de que os lemas estruturais herdados — contagem das famílias geradoras mínimas, exceção em estrela e tratamento do caso singleton — se estendam validamente a (k=104), obtemos
\[
\mu(G)\le\max\{2^m-D_{104},3\cdot2^{m-2}\},\qquad m\ge309.
\]
Em (m=309), o lado direito é
\[
1042962419713789364456661428804486448552287729374082119480039000813749697371381875622340319219.
\]

## Auditoria computacional

- Analisador: `scripts/analyze_stage583cz3ah7_164_104set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_164_104set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-164.yml`.
- Cinco testes: fronteiras, diferenças inteiras, limiar, monotonicidade por multiplicação cruzada e limite condicional.

## Limites lógicos

A CI verifica o código e a aritmética inteira. Não prova a extensão dos lemas estruturais para (k=104), atingibilidade, optimalidade ou novidade. A conclusão combinatória permanece condicional e requer auditoria matemática independente.

- CI 1: [run 49982984652](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49982984652), `completed/success`; cinco testes, geração do certificado e upload aprovados. Artefato ID `17083957052`, SHA-256 `dc8d56ead9b2d31e901bae31d18e5f56c7eebdeaaccc88eca73c3304c6e77a64`.
