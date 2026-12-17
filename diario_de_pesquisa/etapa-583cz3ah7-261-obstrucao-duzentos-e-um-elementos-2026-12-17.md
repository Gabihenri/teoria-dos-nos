# Etapa 583-CZ.3-AH.7.261 — obstrução no nível dos conjuntos de 201 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão estrutural permanece condicional.

## Diferença consecutiva

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{201}(m)-D_{200}(m)
=\binom m{201}-\binom m{200}-\sum_{r=2}^{199}\binom mr.
\]

A auditoria inteira identifica:
\[
\Delta_{201}(m)<0\quad(201\le m\le599),\qquad
\Delta_{201}(600)>0.
\]
Logo, o primeiro limiar positivo é \(m=600\).

## Monotonicidade normalizada

\[
\frac{\Delta_{201}(m)}{\binom m{200}}
=\frac{m-200}{201}
-\sum_{r=2}^{199}\frac{\binom mr}{\binom m{200}}.
\]
O termo principal cresce estritamente; cada razão da soma decresce estritamente. A desigualdade normalizada também é verificada por multiplicação cruzada inteira para as transições \(m=600,\ldots,615\).

## Limite condicional

Sob extensão válida dos lemas estruturais herdados:
\[
\mu(G)\le\max\{2^m-D_{201}(m),3\cdot2^{m-2}\},\qquad m\ge600.
\]
No limiar:
- \(\Delta_{201}(600)=2308086070866308142627846405498868376553623928982209077227660481933811259310968677669325785982987680649159506688331285980728508001977590577568458807349185801031505\).
- \(D_{201}(600)=18546396218981405140759316715111056394684224956594240511905371237180850523875395282436509030732705851688262597708083008028066092915907555362520315305865060308400\).
- Limite condicional: \(4149515568880992939966011644709756010253129517131380505352973104734058570901002775162526198423228399005761377580568083330706888477703692299858808741198056131698661488095644463376976\).

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_261_201set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_261_201set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-261.yml`.
- Cinco testes: definição do déficit, identidade da diferença, limiar positivo exaustivo, monotonicidade por produtos cruzados e domínio do limite condicional.

## Escopo e ressalvas

A CI verifica a implementação e a aritmética inteira codificada. Não prova a extensão dos lemas estruturais para 201 elementos, nem atingibilidade, optimalidade, classificação de casos de igualdade ou novidade. Nenhuma conclusão topológica adicional é inferida automaticamente.

## Homologação

Aguardar CI, artefato, identificador da execução e digest SHA-256 antes de marcar a etapa como homologada.

## Homologação computacional

- Execução principal: [CI 50000619294](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50000619294): **completed / success**.
- Execução de validação após o registro do diário e índice: [CI 50000624771](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50000624771): **completed / success**.
- Cinco testes aprovados; certificado JSON gerado e artefato carregado nas duas execuções.
- Artefatos: `ah7261-201set-obstruction`, IDs `17091081698` e `17091745188`.
- SHA-256 da execução principal: `9873ee98904497835e1bb163462b611403d766cfd967818950324a58363f814e`.
- SHA-256 da execução de validação: `c131acd25a1a085ad60d01b35368fe479d603fd7596d4d5c1e493651b03fef85`.

A homologação certifica os testes e o cálculo exato implementado; não substitui a prova da extensão dos lemas estruturais.
