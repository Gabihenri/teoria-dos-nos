# AH.7.692 — viabilidade linear exata para planos separadores racionais

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Substituir a busca por uma lista finita de normais candidatas na auditoria de pares que compartilham aresta ou vértice por um teste exato de viabilidade linear.

## Formulação

Seja (S) a face comum (uma aresta ou um vértice). Procuramos (n\in\mathbb Q^3) tal que:
- (n\cdot(p-a)>0) para todos os vértices (p) restantes do primeiro tetraedro;
- (n\cdot(q-a)<0) para todos os vértices (q) restantes do segundo;
- no caso de aresta comum, (n\cdot e=0), onde (e) é a direção da aresta.

Como o sistema é homogêneo nas desigualdades estritas, uma solução pode ser escalada para satisfazer as desigualdades normalizadas (\ge 1). A condição de aresta é imposta como duas desigualdades não estritas opostas, (n\cdot e\ge0) e (-n\cdot e\ge0).

## Algoritmo

Implementada eliminação de Fourier–Motzkin com coeficientes racionais exatos. Em cada variável, combinamos desigualdades com coeficientes positivos e negativos para eliminar a variável; desigualdades de coeficiente zero são preservadas. Contradições escalares (0\ge b), com (b>0), rejeitam o sistema.

Isso decide a viabilidade do sistema linear finito em dimensão três sem tolerâncias numéricas. Para um sistema viável, a solução racional pode ser escalada para dar separação estrita.

## Implementação

Atualizado:
- `scripts/audit_join_tetrahedron_lower_dimensional_pairs.py`
- `scripts/tests/test_join_tetrahedron_lower_dimensional_pairs.py`

A função `_fm_feasible` resolve a viabilidade racional e `_separated_through_feature` formula os sistemas para arestas e vértices comuns. Foram acrescentados testes positivos e negativos para a viabilidade de Fourier–Motzkin.

## Limites

Esta etapa melhora os certificados de pares com aresta ou vértice comum. Não substitui a auditoria SAT de pares sem vértices comuns, não elimina todos os casos inconclusivos automaticamente e não demonstra por si só que a união dos tetraedros é uma 3-bola geometricamente embutida. A isotopia ambiente R1 permanece aberta.

## CI

CI **Verify oriented tangle transcription**, execução `51069154512`, job `157684950909`: `Ran 156 tests in 0.131s`, `OK`, conclusão `success`. A primeira execução revelou um erro na indexação durante a eliminação sucessiva; o algoritmo foi corrigido para eliminar sempre a primeira variável restante e a suíte passou.
