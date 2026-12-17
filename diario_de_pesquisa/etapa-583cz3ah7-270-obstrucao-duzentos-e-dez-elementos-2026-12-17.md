# Etapa 583-CZ.3-AH.7.270 — obstrução no nível dos conjuntos de 210 elementos

**Data:** 17/12/2026  
**Estado:** implementação criada; homologação computacional pendente de CI, artefato e digest; conclusão estrutural permanece condicional.

## Diferença consecutiva

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
\Delta_{210}(m)=D_{210}(m)-D_{209}(m)
=\binom m{210}-\binom m{209}-\sum_{r=2}^{208}\binom mr.
\]

A auditoria com aritmética inteira encontra:
\[
\Delta_{210}(m)<0\quad(210\le m\le626),\qquad
\Delta_{210}(627)>0.
\]
O primeiro limiar positivo é \(m=627\).

No limiar:
\[
\Delta_{210}(627)=
63068858118976815971590200355476844746206332848866041014218595188016092165800149988453402965097214922687083498762983133659153328767085479603679253078003751066702847825504.
\]
\[
D_{210}(627)=
506651361826811375168838652125969759130620509996564325487761432966924573155191434287783753968972409057962132818745487907648816309237114203659172019857832274888691815811833.
\]

## Monotonicidade normalizada

\[
\frac{\Delta_{210}(m)}{\binom m{209}}
=\frac{m-209}{210}
-\sum_{r=2}^{208}\frac{\binom mr}{\binom m{209}}.
\]
O termo principal cresce estritamente e cada razão inferior decresce estritamente para \(m\ge627\). Produtos cruzados inteiros são verificados para as transições \(m=627,\ldots,642\).

## Limite condicional

Sob extensão válida dos lemas estruturais herdados:
\[
\mu(G)\le\max\{2^m-D_{210}(m),3\cdot2^{m-2}\},\qquad m\ge627.
\]
No limiar, o limite condicional calculado é:
\[
556938551955834376768882281447149968201916780887770466770159826661062037696891568315535486820073629161757543586398001990705921956813037238622260512018038895492682798789661005150721537733895.
\]

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_270_210set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_270_210set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-270.yml`.
- Cinco testes: definição do déficit, identidade da diferença, limiar positivo exaustivo, monotonicidade por produtos cruzados e domínio do limite condicional.

## Escopo e ressalvas

A CI verifica os testes e a aritmética inteira implementada. Não prova extensão dos lemas estruturais para 210 elementos, atingibilidade, optimalidade, classificação topológica ou novidade.

## Homologação

Aguardar CI principal e validação, artefatos e SHA-256; atualizar este diário e o índice após conferência. A CI final de registro também deverá concluir com sucesso antes de marcar a etapa como homologada.
