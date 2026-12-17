# Etapa 583-CZ.3-AH.7.419 — árvores geradoras mínimas do grafo de trocas

**Data:** 17/12/2026  
**Pré-requisitos:** AH.7.411 (mapas de aresta), AH.7.414 (árvore geradora enraizada), AH.7.417 (custos mínimos de caminho), AH.7.418 (perfil dos ciclos fundamentais).

## Pergunta

Qual é a árvore geradora de menor custo quando cada aresta do grafo de trocas recebe como peso o número de movimentos Nielsen de seu transporte certificado? A árvore enraizada da AH.414 também é mínima? O conjunto de árvores mínimas é único?

## Método

- Recuperar os 18 mapas de aresta certificados em AH.411 e atribuir peso igual ao comprimento da sequência Nielsen.
- Recuperar as sete arestas da árvore enraizada AH.414.
- Enumerar exaustivamente todos os subconjuntos de sete arestas (18 escolhe 7 = 31.824), mantendo os que formam árvores geradoras.
- Determinar custo mínimo e contar todas as árvores que o atingem.
- Classificar cada aresta como obrigatória em toda árvore mínima, opcional ou excluída de todas as árvores mínimas.

## Critério de aprovação

- 8 vértices e 18 arestas;
- exame de todos os 31.824 subconjuntos de sete arestas;
- classificação completa das 18 arestas;
- custo mínimo não superior ao custo da árvore enraizada AH.414.

## Limites

A otimização é combinatória e restrita ao grafo finito e aos pesos definidos pelos certificados Nielsen existentes. Não afirma que os mapas de aresta sejam as sequências Nielsen globalmente mais curtas possíveis, nem que a árvore mínima forneça uma apresentação de Aut(F5).

## Arquivos

- `scripts/verify_stage583cz3ah7_419_minimum_spanning_trees.py`
- `scripts/tests/test_stage583cz3ah7_419_minimum_spanning_trees.py`
- `.github/workflows/verify-stage583cz3ah7-419.yml`

Resultado aguardando CI.
