# Etapa 583-CZ.3-AH.7.268 — obstrução no nível dos conjuntos de 208 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão estrutural permanece condicional.

## Diferença consecutiva

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
\Delta_{208}(m)=D_{208}(m)-D_{207}(m)
=\binom m{208}-\binom m{207}-\sum_{r=2}^{206}\binom mr.
\]

A auditoria com aritmética inteira encontra:
\[
\Delta_{208}(m)<0\quad(208\le m\le620),\qquad
\Delta_{208}(621)>0.
\]
O primeiro limiar positivo é \(m=621\).

No limiar:
\[
\Delta_{208}(621)=
1403292568603976349535696563535902232080318154559596070241834850946168666407055391109656521562674503196850380996571739778061363132432816569211006262939505862106280885222.
\]
\[
D_{208}(621)=
11273702900775612089009099974328536609331992060840019685328271274987977880137946614239704755726610893246896232162046724505732303895039054101105730071518918393224169205853.
\]

## Monotonicidade normalizada

\[
\frac{\Delta_{208}(m)}{\binom m{207}}
=\frac{m-207}{208}
-\sum_{r=2}^{206}\frac{\binom mr}{\binom m{207}}.
\]
O termo principal cresce estritamente e cada razão inferior decresce estritamente para \(m\ge621\). Produtos cruzados inteiros são verificados para as transições \(m=621,\ldots,636\).

## Limite condicional

Sob extensão válida dos lemas estruturais herdados:
\[
\mu(G)\le\max\{2^m-D_{208}(m),3\cdot2^{m-2}\},\qquad m\ge621.
\]
No limiar, o limite condicional calculado é:
\[
8702164874309912133656510275380033901158953666511154420367700699435392239431931870050460556975570002159378018576051779388542123706055230904753271437072713073142001469848164107391664443299.
\]

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_268_208set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_268_208set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-268.yml`.
- Cinco testes: definição do déficit, identidade da diferença, limiar positivo exaustivo, monotonicidade por produtos cruzados e domínio do limite condicional.

## Escopo e ressalvas

A CI verifica os testes e a aritmética inteira implementada. Não prova extensão dos lemas estruturais para 208 elementos, atingibilidade, optimalidade, classificação topológica ou novidade.

## Homologação

Aguardar CI, artefato e SHA-256 antes de marcar a etapa como homologada.

## Homologação computacional

- CI principal: [50002796140](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50002796140), completed/success.
- CI de validação: [50002801525](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50002801525), completed/success.
- Cinco testes aprovados; certificado JSON gerado e artefato carregado nas duas execuções.
- Artefatos `ah7268-208set-obstruction`: IDs `17091098873` (principal) e `17091143486` (validação).
- SHA-256 principal: `166976fa48909996afadace30a75c06195d571068bfb51b509b730e38c02928e`.
- SHA-256 validação: `5db3b7a28ca856b6f4dd9ce691c8a65201b5220f41407dce7c7623fd743635c7`.

A homologação atesta os cálculos e testes implementados, não a extensão dos lemas estruturais.
