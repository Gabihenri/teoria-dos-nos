# AH.7.712-C15 — transmissões dos vértices nas árvores geradoras

**Data:** 2027-01-01  
**Status:** homologada por CI  
**Execução:** 53114880063

## Objetivo
Para cada árvore geradora do quociente, calcular a transmissão de cada vértice, definida como a soma das distâncias desse vértice aos outros cinco.

## Resultado
As distribuições por vértice (valor: frequência entre as 15 árvores) são:

- C0 e S2: 7:4, 9:6, 11:3, 15:2; média 29/3.
- C1, C2, S0 e S1: 9:4, 11:5, 13:3, 15:3; média 35/3.

Os multiconjuntos de transmissões de C1 e C2 coincidem; o mesmo ocorre com S0 e S1, conforme a involução de AH.703. Em cada árvore, a soma das seis transmissões é o dobro do índice de Wiener, pois cada distância entre um par é contada a partir de ambas as extremidades.

## Verificação
Enumeração das 15 árvores, cálculo por busca em largura e teste de equivariância sob o automorfismo. CI 53114880063 aprovada.

## Limites
Transmissões são propriedades métricas dos vértices nas árvores geradoras do quociente finito. Não constituem prova de equivalência topológica nem resolvem a torção de Whitehead.
