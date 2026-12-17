# Etapa 583-CZ.3-AH.7.267 — obstrução no nível dos conjuntos de 207 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão estrutural permanece condicional.

## Diferença consecutiva

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
\Delta_{207}(m)=D_{207}(m)-D_{206}(m)
=\binom m{207}-\binom m{206}-\sum_{r=2}^{205}\binom mr.
\]

A auditoria com aritmética inteira encontra:
\[
\Delta_{207}(m)<0\quad(207\le m\le617),\qquad
\Delta_{207}(618)>0.
\]
O primeiro limiar positivo é, portanto, \(m=618\).

No limiar:
\[
\Delta_{207}(618)=
209331843266790101675903211675128960543562228290271212721074110629607870440513781311946891569226910587649187018034288708972388574915358796984408867057503490237211746283.
\]
\[
D_{207}(618)=
1681767418039711267282874816996772417902732234359493793873391721162482998699397672561277615796054053288868836712359272902493105344012014670046751622633329964678529662576.
\]

## Monotonicidade normalizada

\[
\frac{\Delta_{207}(m)}{\binom m{206}}
=\frac{m-206}{207}
-\sum_{r=2}^{205}\frac{\binom mr}{\binom m{206}}.
\]
O termo principal cresce estritamente e cada razão inferior decresce estritamente na faixa relevante. Produtos cruzados inteiros são verificados para as transições \(m=618,\ldots,633\).

## Limite condicional

Sob extensão válida dos lemas estruturais herdados:
\[
\mu(G)\le\max\{2^m-D_{207}(m),3\cdot2^{m-2}\},\qquad m\ge618.
\]
No limiar, o limite condicional calculado é:
\[
1087770609288739016434509228979744481488131888108188960809729360674932696721633671967321805939791904488607730991778780790560957771153471523817591572501956226734214820037555347898449543568.
\]

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_267_207set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_267_207set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-267.yml`.
- Cinco testes: definição do déficit, identidade da diferença, limiar positivo exaustivo, monotonicidade por produtos cruzados e domínio do limite condicional.

## Escopo e ressalvas

A CI verifica os testes e a aritmética inteira implementada. Não prova extensão dos lemas estruturais para 207 elementos, atingibilidade, optimalidade, classificação topológica ou novidade.

## Homologação

Aguardar CI, artefato e SHA-256 antes de marcar a etapa como homologada.

## Homologação computacional

- CI principal: [50002442307](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50002442307), completed/success.
- CI de validação: [50002447193](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50002447193), completed/success.
- Cinco testes aprovados; certificado JSON gerado e artefato carregado nas duas execuções.
- Artefatos `ah7267-207set-obstruction`: IDs `17091787025` (principal) e `17090788777` (validação).
- SHA-256 em ambas as execuções: `4821f889ac32e921dd64795d8eb82a25119abeca50e3773da1852ce73aae09e6`.

A homologação atesta os cálculos e testes implementados, não a extensão dos lemas estruturais.
