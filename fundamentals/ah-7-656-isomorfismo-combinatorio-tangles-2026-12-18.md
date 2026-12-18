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

A busca é exaustiva: para \(n\) crossings, considera permutações dos crossings e quatro escolhas de início cíclico por crossing. O custo cresce como \(n!4^n\), antes do custo de comparar os arcos. Portanto, é um decisor exato para instâncias pequenas, não uma solução escalável para diagramas grandes. Uma futura otimização deverá usar refinamento de partições e backtracking com poda.

## Testes discriminantes adicionados

1. Dois diagramas com crossings, halfedges e arcos renomeados, crossings reordenados e inícios cíclicos deslocados são reconhecidos como isomorfos.
2. Uma reflexão da rotação local não é aceita como isomorfismo orientado.
3. A troca dos nomes/ordem dos portos da fronteira não é ignorada: a fronteira é marcada e fixa.

## Alcance e limites

O algoritmo decide isomorfismo dos dados combinatórios codificados sob as convenções acima. Não decide isotopia ambiente, equivalência por movimentos de Reidemeister, nem se uma transcrição abstrata admite embedding planar no disco. A planaridade continua sendo verificada separadamente. Mesmo um isomorfismo combinatório preservando os dados registrados não substitui uma prova de isotopia.

## CI e correção de integração

A primeira execução após a implementação não foi considerada homologação porque a linha de importação dos testes continha uma quebra de linha escapada incorretamente. O defeito foi corrigido no commit `c609ec042ce138c072d985b2f48f94c5a36b8c1a`.

A validação final ocorreu na execução de transcrição orientada **#33**, ID `50205444099`, job `154836686816`: **26 testes aprovados**. O log confirma `Ran 26 tests` e `OK`. A execução #32 (23 testes) é anterior aos testes da AH.7.657 e não é a referência final.

G2 permanece sem homologação geométrica independente.
