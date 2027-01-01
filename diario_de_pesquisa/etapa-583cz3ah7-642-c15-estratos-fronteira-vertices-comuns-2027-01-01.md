# AH.7.642-C15 — estratos de fronteira dos vértices comuns

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente (CI `53078179128`, job `164361371949`).

## Objetivo

Classificar os 67 vértices de posto quatro comuns aos arranjos finitos de AH.640 conforme o número de faces da fronteira do domínio adaptado (P([0,1]^4)) que contêm cada ponto.

## Método

O verificador `verificadores/ah7642_c15_common_vertex_boundary_strata.py` recupera exatamente os vértices comuns por aritmética racional e aplica (P^{-1}) para expressá-los em coordenadas do cubo. Um ponto é contado em uma face da fronteira para cada coordenada transformada igual a 0 ou 1.

## Resultado da CI

Histograma por número de faces da fronteira incidentes:
- 0 faces: **3** vértices interiores;
- 1 face: **12**;
- 2 faces: **25**;
- 3 faces: **20**;
- 4 faces: **7**.

Total: **67** vértices comuns, dos quais **64** estão na fronteira e **3** no interior.

## Interpretação e limites

**Verificado computacionalmente:** a grande maioria dos vértices comuns (64/67) está na fronteira do domínio adaptado; somente três são interiores. O histograma descreve a incidência desses pontos com as faces da fronteira do paralelepípedo.

**Não demonstrado:** que essa distribuição seja invariante sob subdivisões ou refinamentos dos arranjos; nem equivalência ou não-equivalência dos face-posets completos, das colagens toroidais ou dos espaços topológicos globais.

## Artefatos

- Verificador: `verificadores/ah7642_c15_common_vertex_boundary_strata.py`.
- Workflow: `.github/workflows/ah7642-c15-common-vertex-boundary-strata.yml`.
- CI: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53078179128
