# AH.7.641-C15 — multiplicidades de incidência nos vértices comuns

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente (CI `53077945437`, job `164360634670`).

## Objetivo

Comparar, nos 67 vértices de posto quatro comuns aos dois arranjos finitos de AH.640, o número de hiperplanos incidentes em cada ponto. A comparação distingue coincidência geométrica do ponto e coincidência da multiplicidade de incidência.

## Método

O verificador `verificadores/ah7641_c15_shared_vertex_multiplicities.py` reutiliza a construção racional exata de AH.640 e calcula, para cada vértice comum, o par (multiplicidade no scaffold transportado, multiplicidade no scaffold padrão M3). A execução ocorre sobre as famílias finitas de hiperplanos especificadas em AH.640.

## Resultado da CI

- Vértices comuns: **67**.
- Multiplicidades iguais: **9**.
- Multiplicidades diferentes: **58**.

Histograma dos pares (transportado, padrão M3):
`{(5, 5): 1, (6, 4): 3, (6, 5): 3, (6, 6): 1, (6, 7): 1, (7, 4): 8, (7, 5): 6, (7, 6): 4, (7, 7): 2, (8, 5): 3, (8, 6): 11, (8, 7): 3, (8, 8): 2, (9, 6): 4, (9, 7): 5, (9, 8): 5, (9, 9): 1, (10, 9): 2, (10, 10): 2}`.

Distribuição nos vértices comuns:
- Transportado: `{5: 1, 6: 8, 7: 20, 8: 19, 9: 15, 10: 4}`.
- Padrão M3: `{4: 11, 5: 13, 6: 20, 7: 11, 8: 7, 9: 3, 10: 2}`.

## Interpretação e limites

**Verificado computacionalmente:** em 58 dos 67 pontos geometricamente comuns, a multiplicidade de incidência difere entre os dois arranjos finitos. Apenas 9 pontos têm multiplicidades iguais.

A multiplicidade é um dado local de incidência dos hiperplanos enumerados; a coincidência ou diferença desse número não determina, isoladamente, o tipo de vizinhança, o poset completo de faces ou a topologia do quociente.

**Não demonstrado:** não-equivalência de face-posets completos, de complexos celulares globais, das colagens toroidais ou dos espaços topológicos associados.

## Artefatos

- Verificador: `verificadores/ah7641_c15_shared_vertex_multiplicities.py`.
- Workflow: `.github/workflows/ah7641-c15-shared-vertex-multiplicities.yml`.
- CI: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53077945437
