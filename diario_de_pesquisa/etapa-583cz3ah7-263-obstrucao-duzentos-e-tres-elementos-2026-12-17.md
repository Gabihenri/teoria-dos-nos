# Etapa 583-CZ.3-AH.7.263 — obstrução no nível dos conjuntos de 203 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão estrutural permanece condicional.

## Diferença consecutiva

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{203}(m)-D_{202}(m)
=\binom m{203}-\binom m{202}-\sum_{r=2}^{201}\binom mr.
\]

A auditoria inteira identifica:
\[
\Delta_{203}(m)<0\quad(203\le m\le605),\qquad
\Delta_{203}(606)>0.
\]
Logo, o primeiro limiar positivo é \(m=606\).

## Monotonicidade normalizada

\[
\frac{\Delta_{203}(m)}{\binom m{202}}
=\frac{m-202}{203}
-\sum_{r=2}^{201}\frac{\binom mr}{\binom m{202}}.
\]
O termo principal cresce estritamente; cada razão da soma decresce estritamente. A desigualdade normalizada também é verificada por multiplicação cruzada inteira para as transições \(m=606,\ldots,621\).

## Limite condicional

Sob extensão válida dos lemas estruturais herdados:
\[
\mu(G)\le\max\{2^m-D_{203}(m),3\cdot2^{m-2}\},\qquad m\ge606.
\]
No limiar:
- \(\Delta_{203}(606)=103686649539364659121244177873071941734935976397490195715230680338600332849348446879031090466350558553115399814219495310986494717748101214363446511177481938812280215\).
- \(D_{203}(606)=833113376826632929376265335955402936729332345903685627471083311258213772594408016407617404588331419093415402372106073762259144181811792298099369600983182695515542760\).
- Limite condicional: \(265568996408383548511680726449601384288531222908113024870389723196516152459342810111367478538206626426827260154791831414257887296720279857445615807571501377872546034434513914000321304\).

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_263_203set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_263_203set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-263.yml`.
- Cinco testes: definição do déficit, identidade da diferença, limiar positivo exaustivo, monotonicidade por produtos cruzados e domínio do limite condicional.

## Escopo e ressalvas

A CI verifica a implementação e a aritmética inteira codificada. Não prova a extensão dos lemas estruturais para 203 elementos, nem atingibilidade, optimalidade, classificação de casos de igualdade ou novidade. Nenhuma conclusão topológica adicional é inferida automaticamente.

## Homologação

Aguardar CI, artefato, identificador da execução e digest SHA-256 antes de marcar a etapa como homologada.

## Homologação computacional

- Execução principal: [CI 50001167513](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50001167513): **completed / success**.
- Execução de validação após o registro do diário e índice: [CI 50001173385](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50001173385): **completed / success**.
- Cinco testes aprovados; certificado JSON gerado e artefato carregado nas duas execuções.
- Artefatos: `ah7263-203set-obstruction`, IDs `17091136942` e `17090692847`.
- SHA-256 da execução principal: `8988137425f9ef286f84be3c4ec6fe1f84d19a5fb190ff591a1727faf1d51b2a`.
- SHA-256 da execução de validação: `10afe461beeb15b109fa4adace2a27810a69643e719ec6c828c851217eb69bd2`.

A homologação certifica os testes e o cálculo exato implementado; não substitui a prova da extensão dos lemas estruturais.
