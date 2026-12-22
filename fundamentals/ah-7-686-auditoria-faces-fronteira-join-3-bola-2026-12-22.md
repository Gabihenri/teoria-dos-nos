# AH.7.686 — auditoria de incidências tetraédricas e fronteira do modelo de 3-bola

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Fortalecer o certificado combinatório AH.685. A etapa anterior verificava a correspondência dos tetraedros do join de um caminho com um ciclo triangular, mas não auditava explicitamente as incidências das faces triangulares. Aqui, a fronteira é reconstruída a partir dessas incidências.

## Estrutura

Para um caminho simplicial (P=(p_0,ldots,p_n)) e um ciclo (C=(c_0,c_1,c_2)), o join (P*C) tem tetraedros
[
[p_i,p_{i+1},c_j,c_{j+1}],
]
com (j) módulo 3. A fronteira esperada é a suspensão de (C) pelos extremos (p_0,p_n), formada por seis triângulos:
[
[p_0,c_j,c_{j+1}],quad[p_n,c_j,c_{j+1}].
]

A auditoria conta as incidências de cada face triangular:
- incidência 1: face de fronteira;
- incidência 2: face interior;
- qualquer outra incidência: rejeição.

Para o caminho de seis vértices usado no teste, há 15 tetraedros, 6 faces triangulares de fronteira e 27 faces triangulares interiores.

## Mapa PL combinatório

O mapa continua enviando o caminho fonte ao caminho alvo na ordem marcada e fixa os três vértices do ciclo e os dois extremos do caminho. Agora também verificamos que:
- as fronteiras reconstruídas coincidem com as fronteiras prescritas;
- todas as faces de fronteira são transportadas bijetivamente;
- os tetraedros são transportados bijetivamente;
- não há incidência triangular diferente de 1 ou 2.

## Implementação

Atualizado:
- `scripts/verify_join_ball_arc_map.py`
- `scripts/tests/test_join_ball_arc_map.py`

O relatório agora expõe `boundary_triangles_checked` e `interior_triangles_checked`. O teste positivo exige 6 e 27, respectivamente.

## Limite matemático

A auditoria reforça o modelo combinatório abstrato (P*C), cuja realização é uma 3-bola. Ela não constrói uma realização geométrica em (mathbb{R}^3) que contenha exatamente os dois arcos espaciais da AH.684, nem demonstra que o mapa PL abstrato os transporta na geometria concreta. Portanto, a isotopia espacial específica do patch R1 permanece aberta.

## Classificação

Auditoria combinatória de incidências e fronteira para o modelo de 3-bola da AH.685. Não é ainda um certificado geométrico de R1.

## CI

CI **Verify oriented tangle transcription #102**, execução `51066486999`, job `157675808057`: `Ran 142 tests in 0.043s`, `OK`, conclusão `success`.
