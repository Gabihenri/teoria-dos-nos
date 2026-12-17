# Etapa 583-CZ.3-AH.7.266 — obstrução no nível dos conjuntos de 206 elementos

**Data:** 17/12/2026  
**Estado:** homologada computacionalmente; conclusão estrutural permanece condicional.

## Diferença consecutiva

Para
\[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr,
\]
temos
\[
D_{206}(m)-D_{205}(m)
=\binom m{206}-\binom m{205}-\sum_{r=2}^{204}\binom mr.
\]

A auditoria inteira identifica:
\[
\Delta_{206}(m)<0\quad(206\le m\le614),\qquad
\Delta_{206}(615)>0.
\]
Logo, o primeiro limiar positivo é \(m=615\).

## Monotonicidade normalizada

\[
\frac{\Delta_{206}(m)}{\binom m{205}}
=\frac{m-205}{206}
-\sum_{r=2}^{204}\frac{\binom mr}{\binom m{205}}.
\]
O termo principal cresce estritamente. Para cada \(r<205\), a razão binomial decresce com \(m\), pois seu fator de passagem é \((m-204)/(m+1-r)<1\). A desigualdade normalizada também é verificada por multiplicação cruzada inteira para as transições \(m=615,\ldots,630\).

## Limite condicional

Sob extensão válida dos lemas estruturais herdados:
\[
\mu(G)\le\max\{2^m-D_{206}(m),3\cdot2^{m-2}\},\qquad m\ge615.
\]
No limiar:
- \(\Delta_{206}(615)=31227424470863661214945204682186637704066020356437403478333568479840335794664568989966063365530695238962445139950800999557554084255019162914980106522436502339527938232\).
- \(D_{206}(615)=250887618803145464186329885811194289458451595062455891209668513235474101692192025659317314862110897852704291987591654425102814154384493421743863804955462921609407539265\).
- Limite condicional: \(135971326161092377013646962074286504410045952326925882880606104316847420114709660905751498887706671471918353486368206407224432322847438628186022960179752940353757000378397742462714861503\).

## Protocolo computacional

- Verificador: `scripts/analyze_stage583cz3ah7_266_206set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_266_206set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-266.yml`.
- Cinco testes: definição do déficit, identidade da diferença, limiar positivo exaustivo, monotonicidade por produtos cruzados e domínio do limite condicional.

## Escopo e ressalvas

A CI verifica a implementação e a aritmética inteira codificada. Não prova a extensão dos lemas estruturais para 206 elementos, nem atingibilidade, optimalidade, classificação de casos de igualdade ou novidade. Nenhuma conclusão topológica adicional é inferida automaticamente.

## Homologação

Aguardar CI, artefato, identificador da execução e digest SHA-256 antes de marcar a etapa como homologada.

## Homologação computacional

- Execução principal: [CI 50002124470](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50002124470): **completed / success**.
- Execução de validação após o registro inicial do diário e índice: [CI 50002130674](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50002130674): **completed / success**.
- Cinco testes aprovados; certificado JSON gerado e artefato carregado nas duas execuções.
- Artefatos: `ah7266-206set-obstruction`, IDs `17092360226` e `17090623901`.
- SHA-256 das duas execuções: `cd86c03b752d91bb1afef1af12aedf18035c0c23835105f07d70ed80bb64a716`.

A homologação certifica os testes e o cálculo exato implementado; não substitui a prova da extensão dos lemas estruturais.
