# AH.7.708 — auditoria estrutural de incidência da triangulação join

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Verificar a estrutura combinatória da triangulação (P*C), onde (P) é o caminho com seis vértices e (C) é o ciclo triangular. Esta etapa é distinta da auditoria geométrica das coordenadas.

## Contagens esperadas

A construção contém:
- 5 arestas do caminho;
- 3 arestas do ciclo;
- 15 tetraedros ( [p_i,p_{i+1},c_j,c_{j+1}] );
- 33 faces triangulares distintas;
- 6 faces de fronteira, incidentes a exatamente um tetraedro;
- 27 faces internas, incidentes a exatamente dois tetraedros.

Cada tetraedro contribui com quatro incidências de faces, totalizando 60. A identidade de contagem é:
[
6+2cdot27=60=4cdot15.
]

As seis faces de fronteira são exatamente os triângulos gerados pelos dois extremos do caminho e pelas três arestas do ciclo.

## Implementação

Criados:
- `scripts/audit_join_ball_triangulation_structure.py`
- `scripts/tests/test_join_ball_triangulation_structure.py`

A auditoria rejeita vértices repetidos, sobreposição entre os conjuntos de vértices do caminho e do ciclo, tetraedros repetidos, incidências de face diferentes de 1 ou 2 e discrepâncias na lista esperada de faces de fronteira.

Integrada ao agregador `audit_join_ball_geometric_realization` e ao workflow de CI.

## Interpretação e limites

A aprovação verifica o inventário de incidências de faces da construção específica. Não prova sozinha que o complexo é uma variedade PL, que todos os links de vértices/arestas têm a forma correta, nem que uma realização geométrica é injetiva. Também não substitui a auditoria das interseções geométricas ou a prova de isotopia ambiente R1.

## CI

Pendente de execução e inspeção dos logs.
