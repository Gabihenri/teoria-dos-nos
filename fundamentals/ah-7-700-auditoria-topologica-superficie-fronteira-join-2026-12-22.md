# AH.7.700 — auditoria topológica da superfície de fronteira do join

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Auditar a superfície combinatória prescrita como fronteira do complexo join, sem inferir automaticamente que a fronteira geométrica concreta é uma esfera embutida.

## Construção

A fronteira do join do caminho (P) com o ciclo triangular (C) é a suspensão de (C) pelos dois extremos de (P). Ela contém:
- 5 vértices: os dois extremos do caminho e os três vértices do ciclo;
- 9 arestas;
- 6 triângulos.

Cada aresta de uma superfície fechada triangulada deve pertencer exatamente a duas faces. Para cada vértice, seu link na superfície deve ser um ciclo conexo. Também calculamos
[
\chi=V-E+F=5-9+6=2.
]

## Implementação

Criados:
- `scripts/audit_join_ball_boundary_surface.py`
- `scripts/tests/test_join_ball_boundary_surface.py`

A auditoria reporta, separadamente para fonte e alvo:
- vértices, arestas e triângulos;
- arestas com incidência diferente de dois;
- componentes conexas;
- links de vértices que não são ciclos;
- característica de Euler;
- satisfação conjunta das condições combinatórias de esfera.

O workflow de CI foi atualizado.

## Interpretação

Os testes verificam que a fronteira **abstrata** prescrita é uma superfície triangulada fechada, conexa, com links de vértices cíclicos e característica de Euler 2. Para uma superfície triangulada conexa e fechada, isso caracteriza uma 2-esfera combinatória.

## Limites

O resultado é combinatório. Não demonstra que a aplicação geométrica das faces no espaço seja injetiva, nem que a superfície esteja geometricamente embutida sem auto-interseções. Também não prova que a união dos tetraedros seja uma 3-bola PL geometricamente embutida, nem a isotopia ambiente R1. G2 permanece não homologada.

## CI

CI **Verify oriented tangle transcription**, execução `51072597515`, job `157696755173`: `Ran 174 tests in 15.058s`, `OK`, conclusão `success`.
