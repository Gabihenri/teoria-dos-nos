# AH.7.709 — links de vértices e arestas da variedade PL join

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Verificar condições locais de variedade PL no complexo (P*C), com (P) um caminho de seis vértices e (C) um ciclo de três vértices. A auditoria distingue links de vértices e links de arestas, e distingue pontos interiores de pontos da fronteira.

## Tipos esperados

### Links de vértices

- Os quatro vértices interiores do caminho têm link combinatório de 2-esfera.
- Os dois extremos do caminho e os três vértices do ciclo têm link combinatório de 2-disco.

Contagens verificadas pelo modelo:
- 9 links de vértices;
- 4 links de esfera;
- 5 links de disco.

Para cada link bidimensional, verificam-se conectividade, incidência das arestas em uma ou duas faces, característica de Euler e ciclo de fronteira quando aplicável. Também se verificam os links dos vértices dentro de cada link bidimensional: caminhos na fronteira e ciclos no interior.

### Links de arestas

- As cinco arestas do caminho têm link (C_3), um ciclo.
- As três arestas do ciclo têm link (P_6), um caminho.
- As seis arestas cruzadas incidentes a extremos do caminho têm link caminho com três vértices.
- As doze arestas cruzadas incidentes a vértices interiores do caminho têm link ciclo com quatro vértices.

Total:
- 26 links de arestas;
- 17 links de ciclo;
- 9 links de caminho.

## Implementação

Criados:
- `scripts/audit_join_ball_vertex_edge_links.py`
- `scripts/tests/test_join_ball_vertex_edge_links.py`

A auditoria foi integrada ao agregador `audit_join_ball_geometric_realization` e ao workflow de CI para push e pull request.

## Interpretação e limites

Os testes verificam as condições locais esperadas de variedade PL com fronteira para a triangulação combinatória específica. Isso não prova que o complexo seja globalmente uma 3-bola: uma 3-variedade compacta com fronteira esférica pode não ser uma bola. Também não certifica a realização geométrica embutida, nem a isotopia ambiente R1. A classificação global exige argumento adicional.

## CI

Pendente de execução e inspeção dos logs.
