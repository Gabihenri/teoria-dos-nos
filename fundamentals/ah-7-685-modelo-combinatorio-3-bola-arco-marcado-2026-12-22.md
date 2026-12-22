# AH.7.685 — modelo combinatório de 3-bola com arco marcado e mapa PL relativo à fronteira

**Data:** 22/12/2026  
**Branch:** main

## Construção topológica

Seja (P) uma triangulação de intervalo com sequência de vértices
[
p_0,p_1,\ldots,p_n
]
e seja (C) o ciclo simplicial de três vértices (c_0,c_1,c_2). Consideramos o join simplicial
[
B=P*C.
]
Como o join de um intervalo com um círculo é uma 3-bola, (B) é uma triangulação combinatória de uma 3-bola. Seus tetraedros são exatamente
[
[p_i,p_{i+1},c_j,c_{j+1}],
]
com índices de (c) tomados módulo 3. A fronteira é o join dos dois extremos de (P) com (C), isto é, a suspensão do círculo. Os vértices internos (p_1,ldots,p_{n-1}) pertencem ao interior da bola; a cópia de (P) é um arco PL próprio.

## Mapa

Tomamos duas cópias combinatoriamente idênticas:
- caminho fonte (p_0,ldots,p_5), interpretável como subdivisão de um segmento reto;
- caminho alvo (q_0,ldots,q_5), representando abstratamente uma poligonal com curl;
- um mesmo ciclo de fronteira (c_0,c_1,c_2).

O mapa simplicial envia (p_i\mapsto q_i) e fixa cada (c_j). Logo, fixa os dois extremos do arco e todos os vértices da fronteira. Cada um dos 15 tetraedros do join é enviado bijetivamente ao tetraedro correspondente. A extensão simplicial é um homeomorfismo PL relativo à fronteira e transporta o arco fonte para o arco alvo.

## Implementação

Criados:
- `scripts/verify_join_ball_arc_map.py`
- `scripts/tests/test_join_ball_arc_map.py`

O auditor verifica:
- sequências de caminho simples e com a mesma quantidade de vértices;
- ciclo de três vértices disjunto dos vértices do caminho;
- bijeção de vértices;
- transporte ordenado do caminho marcado;
- fixação dos cinco vértices de fronteira;
- correspondência bijetiva dos 15 tetraedros.

Testes negativos cobrem ordem incorreta, vértice de fronteira não fixado e subdivisões incompatíveis.

## Limite decisivo

Este é um certificado **combinatório abstrato** de um homeomorfismo PL de 3-bolas com arco marcado. Ele demonstra que o tipo combinatório de um arco subdividido pode ser transportado para outro arco com a mesma subdivisão, mantendo a fronteira.

Ainda não identifica a realização geométrica do join com a bola espacial concreta da AH.684, nem prova que a poligonal final da AH.683 é a imagem de uma realização geométrica do arco reto sob esse mapa. Essa identificação exige uma extensão PL explícita das duas poligonais ao interior da bola (ou uma construção equivalente de triangulações geométricas compatíveis). Portanto, **AH.685 não fecha a isotopia espacial do R1 concreto**. Ela fornece um modelo topológico combinatório e uma ferramenta verificável, sem ultrapassar o que foi demonstrado.

## Classificação

Homeomorfismo PL combinatório relativo à fronteira para um par abstrato de arcos próprios. A aplicação à geometria espacial específica do R1 permanece aberta. G2 continua sem homologação.

## CI

CI **Verify oriented tangle transcription #100**, execução `51066221430`, job `157674895120`: `Ran 142 tests in 0.043s`, `OK`, conclusão `success`. A primeira execução falhou porque o fixture movia os extremos da fronteira; a fixture foi corrigida para manter os dois endpoints fixos e a CI foi repetida com sucesso.
