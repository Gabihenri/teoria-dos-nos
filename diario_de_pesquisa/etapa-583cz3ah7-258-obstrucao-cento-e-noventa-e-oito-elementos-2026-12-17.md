# Etapa 583-CZ.3-AH.7.258 — obstrução no nível dos conjuntos de 198 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão estrutural permanece condicional.

## Diferença consecutiva

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{198}(m)-D_{197}(m)
=\binom m{198}-\binom m{197}-\sum_{r=2}^{196}\binom mr.
\]

A auditoria inteira identifica:
\[
\Delta_{198}(m)<0\quad(198\le m\le590),\qquad
\Delta_{198}(591)>0.
\]
Logo, o primeiro limiar positivo é \(m=591\).

## Monotonicidade normalizada

\[
\frac{\Delta_{198}(m)}{\binom m{197}}
=\frac{m-197}{198}
-\sum_{r=2}^{196}\frac{\binom mr}{\binom m{197}}.
\]
O termo principal cresce estritamente; cada razão da soma decresce estritamente. A desigualdade normalizada é verificada também por multiplicação cruzada inteira em uma janela de transições.

## Limite condicional

Sob extensão válida dos lemas estruturais herdados:
\[
\mu(G)\le\max\{2^m-D_{198}(m),3\cdot2^{m-2}\},\qquad m\ge591.
\]
No limiar:
- \(D_{198}(591)=61617449056645112967946555789948938543397625122019745649663692549773537176418964096039245360646726239090884295451575851045158385049008017432100266921858980240569\).
- Limite condicional: \(8104522595470689310477097552126686155124628257399571026906393100032310622627143673663390653555848002179891136640970614780981233992587772603058167361370817894191103787909593047879\).

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_258_198set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_258_198set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-258.yml`.
- Cinco testes: definição do déficit, identidade da diferença, limiar positivo exaustivo, monotonicidade por produtos cruzados e domínio do limite condicional.

## Escopo e ressalvas

A CI verifica a implementação e a aritmética inteira codificada. Não prova a extensão dos lemas estruturais para 198 elementos, nem atingibilidade, optimalidade, classificação de casos de igualdade ou novidade. Nenhuma conclusão topológica adicional é inferida automaticamente.

## Homologação

Aguardar CI, artefato, identificador da execução e digest SHA-256 antes de marcar a etapa como homologada.

## Homologação computacional

- Execução principal: [CI 49999895556](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49999895556): **completed / success**.
- Execução de validação após o registro do diário: [CI 49999900070](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49999900070): **completed / success**.
- Cinco testes aprovados; certificado JSON gerado e artefato carregado nas duas execuções.
- Artefatos: `ah7258-198set-obstruction`, IDs `17090277724` e `17090637043`.
- SHA-256 do ZIP: `1931290c3a1e8c73b4cbdd34bc75a99730eee45272be1c7a121b2e71b2e28585`.

A homologação certifica os testes e o cálculo exato implementado; não substitui a prova da extensão dos lemas estruturais.
