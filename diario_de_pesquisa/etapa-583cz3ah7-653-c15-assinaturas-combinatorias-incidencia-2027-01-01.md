# AH.7.653-C15 — assinaturas combinatórias de incidência

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente no escopo finito  
**CI:** [run 53082488373](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53082488373) — sucesso  
**Verificador:** `verificadores/ah7653_c15_combinatorial_incidence_fingerprints.py`

## Objetivo

Refinar a comparação dos 67 vértices comuns aos arranjos de hiperplanos transportado e padrão por meio de invariantes exatos de incidência vértice–hiperplano. A intenção é medir se a assimetria previamente observada pode ser distinguida combinatoriamente, sem confundir assinaturas com órbitas de automorfismos.

## Construção

Para cada vértice comum, o verificador combina:
- multiplicidades de incidência nos dois arranjos;
- número de faces adaptadas da fronteira incidentes;
- diferença assinada das multiplicidades;
- multiconjuntos dos graus dos hiperplanos incidentes em cada uma das duas estruturas.

As assinaturas são comparadas exatamente. O programa também verifica que as incidências recuperam as multiplicidades e que a partição por assinaturas cobre os 67 vértices.

## Resultados certificados

A execução de CI produziu:
- vértices comuns: **67**;
- assinaturas combinatórias distintas: **67**;
- assinaturas singleton: **67**;
- histograma das multiplicidades das classes: **{1: 67}**;
- tamanho máximo de uma classe: **1**;
- valores distintos dos graus dos hiperplanos transportados: **[0, 9, 14, 18, 27, 36, 42, 45]**;
- valores distintos dos graus dos hiperplanos padrão: **[0, 1, 2, 3, 5, 7, 13, 14, 16, 21, 23, 24, 26, 28, 29, 30, 32, 35, 50, 51, 55, 76]**.

A CI concluiu com `PASS`: as assinaturas exatas de incidência foram calculadas e cruzadas com as verificações internas.

## Interpretação e limites

Neste conjunto finito e com a rotulagem considerada, cada vértice comum é distinguido pela assinatura conjunta. Isso fornece um fingerprint combinatório completo para os 67 vértices no sentido de separação por invariantes escolhidos.

**Não** se conclui que as assinaturas sejam órbitas de automorfismos, nem que o grupo de automorfismos completo seja trivial. Um automorfismo precisa preservar a estrutura bipartida de incidência global e as relações entre hiperplanos e vértices; a distinção por fingerprints é um invariante necessário, mas não substitui uma busca ou prova de automorfismos. Tampouco se deduz equivalência ou não-equivalência topológica global.

## Próxima questão

Construir e certificar o grafo bipartido colorido de incidência, com vértices e hiperplanos como classes de nós e as duas famílias de hiperplanos identificadas, e então calcular seus automorfismos preservando cores e incidências. O resultado deverá ser tratado apenas como automorfismo da estrutura finita codificada.

## Reprodutibilidade

A execução oficial foi realizada pelo GitHub Actions no commit `9ec8ca15a39e4d143bacc982623550cec1fa3a50`. O job `verify` terminou com conclusão `success`. Os números acima foram extraídos diretamente do log da execução.
