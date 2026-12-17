# Etapa 583-CZ.3-AH.7.417 — caminhos de custo mínimo em movimentos Nielsen

**Data:** 17/12/2026  
**Pré-requisitos:** AH.7.411, AH.7.414 e AH.7.416 homologadas.

## Pergunta

Entre os transportes disponíveis no grafo finito de trocas, quais caminhos minimizam o número total de movimentos Nielsen? Os caminhos da árvore geradora da AH.414 são ótimos em custo?

## Método

1. Atribuir a cada aresta o peso igual ao número de movimentos Nielsen do mapa certificado.
2. Tratar cada aresta como não orientada, usando a sequência inversa exata no sentido contrário.
3. Aplicar Dijkstra a partir de cada um dos oito vértices.
4. Recuperar um caminho de custo mínimo para cada par ordenado distinto.
5. Verificar por replay de palavras livres reduzidas os 56 caminhos e seus 56 inversos.
6. Comparar o custo ótimo no grafo com o custo do caminho correspondente na árvore geradora da AH.414.

## Critério de aprovação

- 8 objetos e 18 arestas;
- 56 pares ordenados não identidade;
- 112 replays exatos incluindo inversas;
- nenhum custo ótimo superior ao caminho da árvore geradora.

## Limites

O ótimo é relativo aos caminhos no grafo finito de trocas e aos pesos dos mapas de aresta já certificados. Não é uma prova de que a sequência encontrada tenha o menor número possível de movimentos Nielsen entre todas as sequências em `Aut(F5)`.

## Arquivos

- `scripts/verify_stage583cz3ah7_417_minimum_nielsen_move_paths.py`
- `scripts/tests/test_stage583cz3ah7_417_minimum_nielsen_move_paths.py`
- `.github/workflows/verify-stage583cz3ah7-417.yml`

Resultado e CI aguardando execução.

## Resultado homologado

A CI específica **50070432614** concluiu com sucesso. O script principal terminou sem erro e os testes reportaram **2 passed**.

Resultados do cálculo ponderado:
- 8 objetos e 18 arestas não orientadas;
- 56 pares ordenados distintos examinados;
- 56 caminhos mínimos verificados;
- 112 replays exatos, contando caminho e inversa;
- 36 dos 56 pares ordenados melhoram estritamente o custo do caminho via raiz da AH.414;
- soma dos custos mínimos: **242 movimentos**;
- soma dos custos via árvore enraizada: **434 movimentos**;
- maior custo mínimo entre os pares: **7 movimentos**.

A soma cai em 192 movimentos, aproximadamente 44,2%, em relação ao transporte composto pela raiz e pela árvore. A simetria das arestas e inversas faz os 36 pares ordenados melhorados corresponderem a 18 pares não ordenados.

**Interpretação:** no grafo finito ponderado, Dijkstra encontrou caminhos de custo mínimo e o replay confirmou que cada caminho leva exatamente à tupla-alvo; suas inversas também recuperam a origem. O resultado é ótimo somente entre caminhos compostos pelas 18 arestas certificadas. Não demonstra minimalidade entre todas as palavras em geradores Nielsen de `Aut(F5)`.

Execução: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50070432614
