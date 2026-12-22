# AH.7.697 — auditoria exata da interseção igual ao simplex compartilhado

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Verificar, para pares de tetraedros com um, dois ou três vértices combinatórios comuns, se a interseção geométrica é exatamente o vértice, a aresta ou a face compartilhada.

## Método

A AH.696 formula a interseção como um poliedro de soluções baricêntricas. Nesta etapa enumeramos todas as soluções básicas viáveis do sistema racional. Cada solução fornece um ponto extremo da interseção; pontos repetidos são eliminados.

Para cada ponto extremo (x), verificamos se pertence ao simplex gerado pelos vértices comuns. A pertença é decidida por um sistema afim racional: pesos não negativos, soma um e igualdade exata das três coordenadas.

Como a interseção de dois tetraedros é convexa, ela é o fecho convexo de seus pontos extremos. O simplex compartilhado está contido na interseção, pois seus vértices pertencem aos dois tetraedros. Logo, se todos os pontos extremos da interseção pertencem ao simplex compartilhado, a interseção é exatamente esse simplex. Se algum ponto extremo está fora, a interseção é maior e o par é rejeitado.

## Implementação

Atualizados:
- `scripts/audit_tetrahedron_exact_barycentric_intersection.py`: enumeração dos pontos extremos e teste exato de pertença a simplex;
- `scripts/audit_join_ball_pair_inventory.py`: aplica o teste a pares com face, aresta ou vértice comum e registra os pontos extremos;
- `scripts/tests/test_tetrahedron_exact_barycentric_intersection.py`;
- `scripts/tests/test_join_ball_pair_inventory.py`.

## Interpretação e limites

A certificação é par a par e usa coordenadas racionais exatas. Ela não substitui a verificação de que as células formam uma triangulação válida da região pretendida, nem prova por si só que a união é uma 3-bola PL embutida. Pares sem vértices comuns continuam sendo tratados pelo teste de disjunção baricêntrica/SAT da AH.696.

A etapa não demonstra isotopia ambiente do movimento R1 e não homologa G2.

## CI

CI **Verify oriented tangle transcription**, execução `51071471284`, job `157692870293`: `Ran 169 tests in 8.987s`, `OK`, conclusão `success`.
