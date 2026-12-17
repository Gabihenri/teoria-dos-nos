# Etapa 583-CZ.3-AH.7.403 — transporte dos caminhos conectores em trocas de árvores

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`  
**Base:** AH.386, AH.401 e AH.402

## Pergunta

Como uma troca elementar de árvore geradora altera os caminhos conectores usados para transportar pontos-base entre os quatro espaços-vértice?

## Método

Para cada uma das 18 adjacências do grafo de trocas AH.402:
1. identificamos a aresta removida e a aresta inserida;
2. calculamos o caminho na árvore de origem entre as extremidades da aresta inserida;
3. certificamos que a aresta removida pertence a esse caminho, formando o ciclo fundamental;
4. reconstruímos os caminhos da raiz 0 a cada um dos quatro vértices, nas árvores de origem e destino;
5. verificamos a continuidade e o vértice final de cada caminho.

O resultado registra os caminhos antes/depois para cada troca, permitindo que a etapa seguinte compare as palavras induzidas nos espaços-vértice e nas arestas de colagem.

## Limite lógico

Esta etapa certifica apenas o transporte combinatório dos caminhos conectores no multigrafo de colagens fixo. Não afirma que os mapas entre apresentações de grupos são transformações de Nielsen, nem que as inversas para as sete árvores não canônicas já foram construídas. Essas afirmações exigem substituições em palavras dos geradores e verificação bilateral independente.

## Arquivos

- `scripts/verify_stage583cz3ah7_403_connector_route_exchanges.py`
- `scripts/tests/test_stage583cz3ah7_403_connector_route_exchanges.py`
- `.github/workflows/verify-stage583cz3ah7-403.yml`

## CI

A homologação depende da execução do workflow AH.403. As etapas AH.401 e AH.402 continuam com a situação de CI não confirmada no registro anterior; esta etapa não as declara aprovadas.

**Status:** aguardando CI.
