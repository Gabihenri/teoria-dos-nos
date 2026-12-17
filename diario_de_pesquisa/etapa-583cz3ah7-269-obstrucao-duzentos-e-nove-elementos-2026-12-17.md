# Etapa 583-CZ.3-AH.7.269 — obstrução no nível dos conjuntos de 209 elementos

**Data:** 17/12/2026  
**Estado:** homologação computacional principal e validação aprovadas; CI final de registro pendente; conclusão estrutural permanece condicional.

## Diferença consecutiva

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
\Delta_{209}(m)=D_{209}(m)-D_{208}(m)
=\binom m{209}-\binom m{208}-\sum_{r=2}^{207}\binom mr.
\]

A auditoria com aritmética inteira encontra:
\[
\Delta_{209}(m)<0\quad(209\le m\le623),\qquad
\Delta_{209}(624)>0.
\]
O primeiro limiar positivo é \(m=624\).

No limiar:
\[
\Delta_{209}(624)=
9407512923298205240199381231219887282945809712767185673558103869199074344580353594852103694379277523829131781363608168586763078517995747207445619272346026062282938636153.
\]
\[
D_{209}(624)=
75575504417511145008918969659590328236777847106081975826697983242098019699356468451157263190711000036925076755396295194714180958900156394886301358844366110039008755512416.
\]

## Monotonicidade normalizada

\[
\frac{\Delta_{209}(m)}{\binom m{208}}
=\frac{m-208}{209}
-\sum_{r=2}^{207}\frac{\binom mr}{\binom m{208}}.
\]
O termo principal cresce estritamente e cada razão inferior decresce estritamente para \(m\ge624\). Produtos cruzados inteiros são verificados para as transições \(m=624,\ldots,639\).

## Limite condicional

Sob extensão válida dos lemas estruturais herdados:
\[
\mu(G)\le\max\{2^m-D_{209}(m),3\cdot2^{m-2}\},\qquad m\ge624.
\]
No limiar, o limite condicional calculado é:
\[
69617318994479297083866200991734022912425459467127200000819694976121319571383641918209487797551664480035399003710301344158430091548520448569703643756737742507680493486570549965917913680800.
\]

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_269_209set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_269_209set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-269.yml`.
- Cinco testes: definição do déficit, identidade da diferença, limiar positivo exaustivo, monotonicidade por produtos cruzados e domínio do limite condicional.

## Escopo e ressalvas

A CI verifica os testes e a aritmética inteira implementada. Não prova extensão dos lemas estruturais para 209 elementos, atingibilidade, optimalidade, classificação topológica ou novidade.

## Homologação

Aguardar CI, artefato e SHA-256 antes de marcar a etapa como homologada.

## Homologação computacional

- CI principal: [50003153778](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50003153778), completed/success.
- CI de validação: [50003158002](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50003158002), completed/success.
- Cinco testes aprovados; certificado JSON gerado e artefato carregado nas duas execuções.
- Artefatos `ah7269-209set-obstruction`: IDs `17090739612` (principal) e `17091704676` (validação).
- SHA-256 principal: `71b797c19fe93145a40f206d0b6872e72c1078deeccca0f5c2bd533d4dac728f`.
- SHA-256 validação: `639c8f36ca5870ea64e0368787188cd0046604fd6a384f386250b9151128d59a`.

A homologação atesta os cálculos e testes implementados, não a extensão dos lemas estruturais.
