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

A CI inicial **50070432614** concluiu com sucesso para o cálculo de caminhos no grafo. Após correção da métrica de comparação com a árvore, a CI corretiva **50071133384** também concluiu com sucesso, com **2 passed in 26.90s**.

Resultados do cálculo ponderado:
- 8 objetos e 18 arestas não orientadas;
- 56 pares ordenados distintos examinados;
- 56 caminhos mínimos verificados;
- 112 replays exatos, contando caminho e inversa;
- 30 dos 56 pares ordenados melhoram estritamente o custo do caminho simples da árvore geradora AH.414;
- soma dos custos mínimos: **242 movimentos**;
- soma dos custos dos caminhos simples da árvore geradora: **390 movimentos**;
- maior custo mínimo entre os pares: **7 movimentos**.

A soma cai em 148 movimentos, aproximadamente 37,95%, em relação aos caminhos simples da árvore geradora. Pela simetria entre arestas e inversas, os 30 pares ordenados melhorados correspondem a 15 pares não ordenados.

**Interpretação:** no grafo finito ponderado, Dijkstra encontrou caminhos de custo mínimo e o replay confirmou que cada caminho leva exatamente à tupla-alvo; suas inversas também recuperam a origem. O resultado é ótimo somente entre caminhos compostos pelas 18 arestas certificadas. Não demonstra minimalidade entre todas as palavras em geradores Nielsen de `Aut(F5)`.

Execução corretiva: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50071133384

## Auditoria corretiva do comparador da árvore

Na revisão posterior à primeira homologação, foi detectado que a métrica inicialmente chamada de custo do caminho da árvore era, na realidade, o custo do passeio `origem → raiz → destino`. Esse passeio é válido, mas repete o prefixo comum das rotas raiz-vértice e pode ser mais caro que o caminho simples único da árvore geradora.

O script foi corrigido para:
1. obter as sequências de vértices dos dois caminhos enraizados;
2. identificar e cancelar o prefixo comum até o ancestral comum mais baixo;
3. reconstruir o caminho simples único na árvore;
4. somar os pesos das arestas desse caminho e comparar com Dijkstra.

Assim, os números anteriormente registrados de **434** e **36 melhorias** referem-se à comparação com o passeio via raiz e ficam **substituídos** pelos resultados da execução corretiva. A primeira CI continua provando os caminhos mínimos no grafo ponderado, mas a estatística comparativa deve ser lida somente após a nova CI.

Código corretivo do caminho simples: commits `b52edb6`, `5cfa5d0` e `b63d02c`. A execução intermediária `50070840961` detectou um erro de chave no teste; corrigido em `5cfa5d0`/`b63d02c`. A execução final `50071133384` passou integralmente: script principal e **2 testes**.


### Resultado final após correção

- CI `50071133384`: **success**.
- Caminhos mínimos: 56/56.
- Replays de ida e inversa: 112/112.
- Custo mínimo total no grafo: 242 movimentos.
- Custo total pelos caminhos simples da árvore geradora: 390 movimentos.
- Pares ordenados com redução estrita: 30/56 (15 pares não ordenados).
- Custo máximo de um transporte mínimo: 7 movimentos.
- Testes: 2 aprovados em 26,90 s.

Os valores 434 e 36 da comparação anterior foram substituídos: eram relativos ao passeio origem–raiz–destino, não ao caminho simples da árvore. A conclusão correta é que, no grafo ponderado de 18 arestas, os caminhos mínimos somam 242 movimentos, contra 390 nos caminhos simples da árvore; 15 dos 28 pares não ordenados apresentam redução estrita. Não se reivindica minimalidade global entre todas as sequências Nielsen de `Aut(F5)`.
