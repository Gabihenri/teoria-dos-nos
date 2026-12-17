# Etapa 583-CZ.3-AH.7.423 — árvores de caminhos mínimos ponderados e sensibilidade à raiz

**Data:** 17/12/2026  
**Pré-requisitos:** AH.7.417 (caminhos de custo mínimo), AH.7.419 (MSTs), AH.7.420 (perfis de ciclos) e AH.7.422 (sensibilidade BFS).

## Pergunta

Ao substituir BFS por Dijkstra, usando como peso de cada aresta o comprimento do transporte Nielsen certificado, as árvores de caminhos mínimos ponderados dependem da raiz? Como seus custos e perfis cíclicos se comparam às árvores BFS e às árvores geradoras mínimas globais?

## Método

- Usar os pesos das 18 arestas já certificados.
- Executar Dijkstra a partir de cada um dos oito vértices.
- Resolver empates deterministicamente pelo caminho de vértices lexicograficamente menor.
- Construir a árvore de predecessores e calcular seu custo total.
- Para cada árvore, calcular os onze ciclos fundamentais e o escore agregado rota-na-árvore + corda.
- Comparar os oito resultados, sem assumir que uma árvore de caminhos mínimos a partir de uma raiz seja uma MST global.

## Critério de aprovação

- Oito raízes examinadas.
- Oito árvores de caminhos mínimos conectadas, com sete arestas e onze ciclos fundamentais.
- Distâncias da raiz a todos os vértices registradas.
- Perfis completos e reproduzíveis.

## Limites

Dijkstra minimiza distâncias da raiz individualmente, não a soma global das arestas da árvore. Os pesos são comprimentos dos certificados Nielsen existentes no grafo finito; não são provas de comprimentos mínimos em todo Aut(F5).

## Arquivos

- `scripts/verify_stage583cz3ah7_423_weighted_shortest_path_trees.py`
- `scripts/tests/test_stage583cz3ah7_423_weighted_shortest_path_trees.py`
- `.github/workflows/verify-stage583cz3ah7-423.yml`

Resultado aguardando CI.

## Resultado homologado

A CI **50073330543** concluiu com sucesso, com **2 testes aprovados** (9,53 s).

### Resultados por raiz

| Raiz | Custo da árvore | Escore dos 11 ciclos | Maior ciclo |
|---:|---:|---:|---:|
| 0 | 17 | 134 | 17 |
| 1 | 19 | 144 | 21 |
| 2 | **16** | **124** | **16** |
| 3 | 18 | 142 | 19 |
| 4 | 17 | 130 | 18 |
| 5 | 31 | 154 | 21 |
| 6 | 22 | 149 | 21 |
| 7 | 18 | 129 | 19 |

Foram produzidas **8 árvores distintas**. Os custos distintos são 16, 17, 18, 19, 22 e 31; os escores cíclicos distintos são 124, 129, 130, 134, 142, 144, 149 e 154.

### Comparação com AH.419–421

- A menor árvore de caminhos mínimos ponderados por raiz tem custo **16** (raiz 2), ainda acima do custo **15** da MST global certificada por enumeração exaustiva na AH.419.
- A árvore da raiz 2 tem escore cíclico **124**, igual ao escore secundário da árvore selecionada lexicograficamente na AH.421.
- Apesar da igualdade de escore, são árvores distintas: Dijkstra otimiza distâncias a partir da raiz; AH.421 seleciona entre as MSTs globais pelo escore secundário.
- A raiz 2 também minimiza o maior custo individual de ciclo entre as árvores de caminhos mínimos encontradas (16). Isso é uma observação do conjunto de oito árvores, não uma otimização global sobre todas as árvores geradoras.

### Conclusão

A dependência da raiz persiste sob Dijkstra: as oito raízes geram oito árvores distintas. O melhor perfil observado (raiz 2) atinge o mesmo escore agregado de ciclos da árvore lexicográfica AH.421, mas não o mesmo custo primário da MST. Essa coincidência sugere uma comparação estrutural útil, sem identificar os dois critérios nem estabelecer uma nova invariância.

CI: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50073330543
