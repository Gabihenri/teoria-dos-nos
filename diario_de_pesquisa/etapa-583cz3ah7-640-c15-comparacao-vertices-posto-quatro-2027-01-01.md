# AH.7.640-C15 — comparação exata dos vértices de posto quatro

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente (CI `53077642992`, job `164359692752`).

## Objetivo

Comparar os conjuntos de vértices obtidos como interseções de quatro hiperplanos linearmente independentes dos dois scaffolds finitos — transportado por (P^{-T}) e padrão M3 — no domínio adaptado (P([0,1]^4)), incluindo os hiperplanos da fronteira.

## Método

O verificador `verificadores/ah7640_c15_compare_rank4_vertices.py` resolve exatamente os sistemas (4\times4) com aritmética racional, retém as soluções no domínio adaptado e conta os pontos distintos e suas multiplicidades de incidência. A comparação é restrita às famílias de hiperplanos construídas pelo verificador.

## Resultado da CI

- Hiperplanos do arranjo transportado, incluindo fronteira: **64**.
- Hiperplanos do arranjo padrão M3, incluindo fronteira: **38**.
- Vértices de posto quatro no transportado: **126**.
- Vértices de posto quatro no padrão M3: **155**.
- Vértices comuns: **67**.
- Exclusivos do transportado: **59**.
- Exclusivos do padrão M3: **88**.

Histogramas de multiplicidade (número de hiperplanos incidentes em cada ponto):
- Transportado: `{4: 2, 5: 13, 6: 29, 7: 33, 8: 30, 9: 15, 10: 4}`.
- Padrão M3: `{4: 68, 5: 32, 6: 28, 7: 15, 8: 7, 9: 3, 10: 2}`.

## Interpretação e limites

**Verificado computacionalmente:** os conjuntos finitos de vértices de posto quatro diferem no domínio adaptado; a diferença inclui tanto pontos exclusivos quanto perfis de multiplicidade distintos.

**Não demonstrado:** diferença ou igualdade dos face-posets completos, equivalência combinatória global dos arranjos, equivalência das colagens no toro ou equivalência topológica global dos espaços associados. A enumeração de interseções de quatro hiperplanos não substitui a construção e comparação de todos os estratos e suas incidências.

## Artefatos

- Verificador: `verificadores/ah7640_c15_compare_rank4_vertices.py`.
- Workflow: `.github/workflows/ah7640-c15-compare-rank4-vertices.yml`.
- CI: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53077642992
