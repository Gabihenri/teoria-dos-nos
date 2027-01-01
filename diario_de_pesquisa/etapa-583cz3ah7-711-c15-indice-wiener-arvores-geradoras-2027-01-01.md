# AH.7.711-C15 — índice de Wiener das árvores geradoras

**Data:** 2027-01-01  
**Status:** homologada por CI  
**Execução:** 53114227339

## Objetivo
Calcular o índice de Wiener de cada árvore geradora do quociente, isto é, a soma das distâncias entre os 15 pares não ordenados de vértices, e verificar sua invariância sob o automorfismo.

## Resultado
A distribuição dos índices de Wiener nas 15 árvores é:
- W=29: 1 árvore;
- W=31: 6 árvores;
- W=35: 8 árvores.

A soma dos índices é 495 e a média é exatamente 33. O total 495 coincide com a soma agregada das 225 distâncias calculadas em AH.709. O automorfismo de AH.703 preserva o índice em cada árvore e permuta as árvores da enumeração.

## Verificação
A CI enumera novamente as 15 árvores, calcula todos os caminhos mínimos, soma as 15 distâncias por árvore e verifica a preservação sob a involução. CI 53114227339 aprovada.

## Limites
O índice de Wiener é um invariante métrico do grafo finito. Não constitui, isoladamente, invariante topológico do objeto original e não resolve a classe de torção de Whitehead.
