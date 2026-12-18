# AH.7.656 — isomorfismo combinatório de diagramas de tangles

**Data:** 18/12/2026  
**Branch:** `main`

## Objetivo

Estender a comparação de AH.7.655 para permitir renomeações internas de crossings e halfedges, mantendo fixos os portos nomeados da fronteira.

## Definição implementada

Foi adicionada a função `combinatorial_isomorphic(initial, final)`, apoiada por `_canonical_diagram_encoding`.

A codificação canônica:
- fixa os nomes e a ordem cíclica dos portos;
- permite permutar os crossings;
- permite renomear as quatro halfedges de cada crossing;
- identifica rotações cíclicas locais, mas não reflexões;
- preserva o par over/under, o sinal de cada crossing e a orientação dos arcos;
- ignora os IDs nominais dos arcos.

A busca é exaustiva: para (n) crossings, considera permutações dos crossings e quatro escolhas de início cíclico por crossing. O custo cresce como (n!4^n), antes do custo de comparar os arcos. Portanto, é um decisor exato para instâncias pequenas, não uma solução escalável para diagramas grandes. Uma futura otimização deverá usar refinamento de partições e backtracking com poda.

## Testes discriminantes adicionados

1. Dois diagramas com crossings, halfedges e arcos renomeados, crossings reordenados e inícios cíclicos deslocados são reconhecidos como isomorfos.
2. Uma reflexão da rotação local não é aceita como isomorfismo orientado.
3. A troca dos nomes/ordem dos portos da fronteira não é ignorada: a fronteira é marcada e fixa.

## Alcance e limites

O algoritmo decide isomorfismo dos dados combinatórios codificados sob as convenções acima. Não decide isotopia ambiente, equivalência por movimentos de Reidemeister, nem se uma transcrição abstrata admite embedding planar no disco. A planaridade continua sendo verificada separadamente. Mesmo um isomorfismo combinatório preservando os dados registrados não substitui uma prova de isotopia.

## CI

A alteração do verificador disparou a execução de transcrição orientada `50205189149`. O log inicial dessa execução registrou 20 testes, correspondentes à revisão anterior; como a alteração dos testes veio em commit posterior, esta execução não é considerada homologação dos três novos testes. A homologação final será registrada somente após workflow acionado por commit posterior à inclusão dos testes.

A execução de planarity `50205189117` verifica o verificador planar já existente; não certifica por si só a nova função de isomorfismo.

G2 permanece sem homologação geométrica independente.
