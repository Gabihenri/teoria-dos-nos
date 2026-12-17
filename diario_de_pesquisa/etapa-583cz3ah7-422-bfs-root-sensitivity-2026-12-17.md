# Etapa 583-CZ.3-AH.7.422 — sensibilidade da árvore BFS à escolha da raiz

**Data:** 17/12/2026  
**Pré-requisitos:** AH.7.414 (atlas enraizado), AH.7.419 (árvores mínimas), AH.7.420 (perfis cíclicos) e AH.7.421 (seleção lexicográfica).

## Pergunta

A árvore produzida por uma busca em largura (BFS) depende da raiz escolhida? Se depender, como variam o custo ponderado das sete arestas e o escore agregado dos onze ciclos fundamentais?

## Método

- Reconstruir o grafo de trocas a partir dos 18 mapas Nielsen certificados.
- Executar BFS determinística a partir de cada um dos oito vértices, com vizinhos em ordem crescente.
- Para cada raiz, registrar a árvore de sete arestas, o custo ponderado e os onze ciclos fundamentais.
- Comparar o custo da árvore e a soma dos custos rota-na-árvore + corda.
- Não presumir que BFS produza árvore geradora mínima.

## Critério de aprovação

- Oito raízes examinadas.
- Cada BFS conecta os oito vértices e produz sete arestas.
- Cada árvore tem onze cordas/ciclos fundamentais.
- Todos os escores são reproduzíveis e calculados a partir dos pesos certificados.

## Limites

A análise mede a dependência da construção BFS em relação à raiz, para a ordem determinística escolhida. Não classifica todas as árvores geradoras, não substitui a enumeração exaustiva da AH.419 e não demonstra propriedade topológica geral.

## Arquivos

- `scripts/verify_stage583cz3ah7_422_bfs_root_sensitivity.py`
- `scripts/tests/test_stage583cz3ah7_422_bfs_root_sensitivity.py`
- `.github/workflows/verify-stage583cz3ah7-422.yml`

Resultado aguardando CI.

## Resultado homologado

A CI **50073050880** concluiu com sucesso, com **2 testes aprovados** (11,22 s).

### Resultados globais

- Vértices examinados como raiz: **8/8**.
- Árvores BFS distintas: **8**.
- Cada árvore contém 7 arestas e 11 cordas/ciclos fundamentais.
- Custos das árvores BFS encontrados: **20, 22, 23, 26, 29, 30 e 33**.
- Escores agregados dos ciclos: **138, 140, 148, 156, 166, 168 e 176**.
- Menor custo entre as árvores BFS: **20**.
- Menor escore cíclico entre as BFS de custo 20: **138**.

### Exemplos discriminantes

- Raiz 0 reproduz a árvore do atlas AH.414: custo 23 e escore cíclico 148.
- Raiz 2 produz a menor árvore BFS ponderada observada: custo 20 e escore cíclico 138.
- Raiz 4 também produz escore cíclico 138, mas com custo de árvore 23.

### Interpretação

A escolha da raiz altera a árvore BFS em todos os oito casos: foram obtidas oito árvores distintas. Também altera os custos de árvore e os perfis cíclicos.

A melhor BFS em custo (20) ainda é estritamente mais cara que a árvore geradora mínima da AH.419 (15). A árvore lexicograficamente selecionada na AH.421 também não deve ser confundida com uma árvore BFS: a otimização por pesos e o algoritmo BFS resolvem problemas diferentes.

Há, portanto, três objetos que devem permanecer distintos:
1. árvore BFS enraizada (dependente da raiz e da ordem de vizinhos);
2. árvore geradora mínima pelo custo primário (custo 15, duas soluções);
3. seleção lexicográfica entre as duas árvores mínimas (custo primário 15, escore secundário 124).

O fato de a raiz 2 obter o melhor custo entre as BFS observadas não prova que a raiz seja ótima sob outras ordens de vizinhos ou outros grafos. A enumeração AH.419, por outro lado, já certifica o mínimo global para o conjunto finito de árvores do grafo atual.

CI: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50073050880
