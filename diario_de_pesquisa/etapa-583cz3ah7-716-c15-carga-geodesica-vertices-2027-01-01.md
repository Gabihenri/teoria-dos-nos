# AH.7.716-C15 — carga geodésica dos vértices

**Data:** 2027-01-01  
**Status:** homologada por CI  
**Execução:** 53116076663

## Objetivo
Contar, em cada árvore geradora, quantos pares de vértices têm seu caminho geodésico passando por determinado vértice interno. A carga é calculada pela soma dos produtos dos tamanhos das componentes obtidas ao remover o vértice.

## Resultado
Perfis (carga: frequência nas 15 árvores):
- C0 e S2: 0:3, 4:4, 6:4, 7:1, 8:3; soma individual 71.
- C1, C2, S0 e S1: 0:8, 4:5, 6:2; soma individual 32.

A soma global das cargas dos seis vértices, em todas as árvores, é 270. As distribuições são iguais nos vértices trocados pela involução de AH.703.

## Verificação
Foram enumeradas as 15 árvores, removido cada vértice, calculadas as componentes e somados os produtos entre tamanhos de componentes. CI 53116076663 aprovada.

## Limites
Carga geodésica de vértices é uma propriedade das árvores do grafo quociente finito, sem conclusão topológica automática.
