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
