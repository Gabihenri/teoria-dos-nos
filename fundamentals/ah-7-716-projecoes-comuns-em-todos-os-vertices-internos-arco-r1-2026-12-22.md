# AH.7.716 — projeções comuns em todos os vértices internos do arco R1

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

A AH.715 mostrou que os dois segmentos adjacentes à junção dos blocos da AH.714 admitem uma direção projetiva comum. Esta etapa verifica a propriedade em **todos os quatro vértices internos** do arco poligonal de cinco segmentos da AH.683.

## Dados

Os vetores orientados dos cinco segmentos são:
[
egin{aligned}
d_1&=(1/2,1/2,1),&
d_2&=(2,-2,0),\
d_3&=(-2,0,-1),&
d_4&=(2,2,-1),\
d_5&=(1/2,-1,3).
end{aligned}
]

Para cada par adjacente, escolhemos uma direção racional igual à soma dos dois vetores:

| Vértice | Direção (w_i) | (w_icdot d_i) | (w_icdot d_{i+1}) |
|---|---|---:|---:|
| (p_1) | ((5/2,-3/2,1)) | (3/2) | (8) |
| (p_2) | ((0,-1,-1)) | (2) | (1) |
| (p_3) | ((0,2,-2)) | (2) | (6) |
| (p_4) | ((5/2,1,2)) | (5) | (25/4) |

Todos os produtos escalares são estritamente positivos.

## Resultado

Em cada vértice interno (p_i), existe uma única coordenada linear local (xmapsto w_icdot x) que cresce estritamente nos dois segmentos adjacentes, no sentido da orientação do arco.

Assim, cada vizinhança combinatória de um vértice interno admite uma carta projetiva linear comum para os dois segmentos que ali se encontram. Não há necessidade de trocar a direção de projeção exatamente no vértice.

## Implementação

Criados:
- `scripts/audit_all_adjacent_monotone_transitions.py`
- `scripts/tests/test_all_adjacent_monotone_transitions.py`

O auditor verifica que há exatamente uma direção racional por par adjacente, e reutiliza a auditoria exata de transição AH.715. Testes cobrem os quatro pares, ausência de transições e uma direção inválida. Workflow atualizado.

## Limites

A propriedade é local em cada vértice. As quatro direções podem ser diferentes; não foi demonstrada uma única direção global nem uma família contínua de cartas compatíveis sobre uma vizinhança tridimensional. As cartas locais não certificam que tubos ou prismas em torno dos subarcos sejam disjuntos, não constroem uma bola comum com fronteira fixa e não fornecem um homeomorfismo que leve o arco inicial ao final. Não é prova de isotopia ambiente. G2 permanece aberta.

## CI

Pendente de execução e inspeção dos logs.
