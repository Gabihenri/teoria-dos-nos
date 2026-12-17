# Etapa 583-CZ.3-AH.7.265 — obstrução no nível dos conjuntos de 205 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão estrutural permanece condicional.

## Diferença consecutiva

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{205}(m)-D_{204}(m)
=\binom m{205}-\binom m{204}-\sum_{r=2}^{203}\binom mr.
\]

A auditoria inteira identifica:
\[
\Delta_{205}(m)<0\quad(205\le m\le611),\qquad
\Delta_{205}(612)>0.
\]
Logo, o primeiro limiar positivo é \(m=612\).

## Monotonicidade normalizada

\[
\frac{\Delta_{205}(m)}{\binom m{204}}
=\frac{m-204}{205}
-\sum_{r=2}^{203}\frac{\binom mr}{\binom m{204}}.
\]
O termo principal cresce estritamente; cada razão da soma decresce estritamente. A desigualdade normalizada também é verificada por multiplicação cruzada inteira para as transições \(m=612,\ldots,627\).

## Limite condicional

Sob extensão válida dos lemas estruturais herdados:
\[
\mu(G)\le\max\{2^m-D_{205}(m),3\cdot2^{m-2}\},\qquad m\ge612.
\]
No limiar:
- \(\Delta_{205}(612)=4658552134823085594117969888530723387660509751962604899034851742679945786513587576752276215827384718216828697548757594941605834767835639101285166185902436172472464901\).
- \(D_{205}(612)=37428860176683644101475586171010898726318676242510360583003189905304479467347815697563830386601428239109255491704446910065021340336078431795773922929204688155575487640\).
- Limite condicional: \(16996415770136547120637962432995351973071393596254122816063536179902553332544081862348720605139521443840628156958459793381835047100439721596083298984452363466428677737527894853439812456\).

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_265_205set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_265_205set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-265.yml`.
- Cinco testes: definição do déficit, identidade da diferença, limiar positivo exaustivo, monotonicidade por produtos cruzados e domínio do limite condicional.

## Escopo e ressalvas

A CI verifica a implementação e a aritmética inteira codificada. Não prova a extensão dos lemas estruturais para 205 elementos, nem atingibilidade, optimalidade, classificação de casos de igualdade ou novidade. Nenhuma conclusão topológica adicional é inferida automaticamente.

## Homologação

Aguardar CI, artefato, identificador da execução e digest SHA-256 antes de marcar a etapa como homologada.

## Homologação computacional

- Execução principal: [CI 50001783185](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50001783185): **completed / success**.
- Execução de validação após o registro do diário e índice: [CI 50001789087](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50001789087): **completed / success**.
- Cinco testes aprovados; certificado JSON gerado e artefato carregado nas duas execuções.
- Artefatos: `ah7265-205set-obstruction`, IDs `17091874011` e `17091667635`.
- SHA-256 da execução principal: `f9c91e1ab7b4fddbd1d6df5e1b30d5d09a8f6bded9e2a23b91d4cc1e9c61a11a`.
- SHA-256 da execução de validação: `19363ed95364dd18cf46cd72eacc90ea3cb8d76ab00a719b0043aa7a4b4d05f5`.

A homologação certifica os testes e o cálculo exato implementado; não substitui a prova da extensão dos lemas estruturais.
