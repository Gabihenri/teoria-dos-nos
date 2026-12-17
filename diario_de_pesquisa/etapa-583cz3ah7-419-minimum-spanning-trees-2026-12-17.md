# Etapa 583-CZ.3-AH.7.419 — árvores geradoras mínimas do grafo de trocas

**Data:** 17/12/2026  
**Pré-requisitos:** AH.7.411 (mapas de aresta), AH.7.414 (árvore geradora enraizada), AH.7.417 (custos mínimos de caminho), AH.7.418 (perfil dos ciclos fundamentais).

## Pergunta

Qual é a árvore geradora de menor custo quando cada aresta do grafo de trocas recebe como peso o número de movimentos Nielsen de seu transporte certificado? A árvore enraizada da AH.414 também é mínima? O conjunto de árvores mínimas é único?

## Método

- Recuperar os 18 mapas de aresta certificados em AH.411 e atribuir peso igual ao comprimento da sequência Nielsen.
- Recuperar as sete arestas da árvore enraizada AH.414.
- Enumerar exaustivamente todos os subconjuntos de sete arestas (18 escolhe 7 = 31.824), mantendo os que formam árvores geradoras.
- Determinar custo mínimo e contar todas as árvores que o atingem.
- Classificar cada aresta como obrigatória em toda árvore mínima, opcional ou excluída de todas as árvores mínimas.

## Critério de aprovação

- 8 vértices e 18 arestas;
- exame de todos os 31.824 subconjuntos de sete arestas;
- classificação completa das 18 arestas;
- custo mínimo não superior ao custo da árvore enraizada AH.414.

## Limites

A otimização é combinatória e restrita ao grafo finito e aos pesos definidos pelos certificados Nielsen existentes. Não afirma que os mapas de aresta sejam as sequências Nielsen globalmente mais curtas possíveis, nem que a árvore mínima forneça uma apresentação de Aut(F5).

## Arquivos

- `scripts/verify_stage583cz3ah7_419_minimum_spanning_trees.py`
- `scripts/tests/test_stage583cz3ah7_419_minimum_spanning_trees.py`
- `.github/workflows/verify-stage583cz3ah7-419.yml`

Resultado aguardando CI.

## Resultado homologado

A CI **50071957068** concluiu com sucesso. O script principal terminou sem erro e os testes reportaram **2 passed in 22.50s**.

### Resultado da enumeração exaustiva

- Subconjuntos de sete arestas examinados: **31.824/31.824**.
- Árvores geradoras válidas: **8.712**.
- Custo da árvore enraizada da AH.414: **23 movimentos**.
- Custo mínimo de uma árvore geradora: **15 movimentos**.
- Excesso de custo da árvore enraizada: **8 movimentos**.
- Número de árvores geradoras mínimas: **2**.

### Estrutura das árvores mínimas

Seis arestas são obrigatórias em toda árvore mínima:

- 0–2
- 1–3
- 2–4
- 2–7
- 4–5
- 6–7

A sétima aresta pode ser uma destas duas:

- 0–1; ou
- 2–3.

Assim, a árvore mínima **não é única**, mas a ambiguidade está concentrada em uma única escolha entre duas arestas. As outras dez arestas do grafo não aparecem em nenhuma árvore mínima.

### Interpretação

A árvore enraizada usada no atlas AH.414 tem custo 23, enquanto a otimização combinatória reduz o custo para 15, uma economia de 8 movimentos (aproximadamente 34,8%). Portanto, a árvore canônica anterior não era mínima segundo os pesos dos certificados Nielsen existentes.

O resultado é uma certificação exaustiva para este grafo finito de oito vértices e dezoito arestas. Não demonstra que os transportes das arestas são globalmente mínimos em movimentos Nielsen, nem que qualquer das duas árvores mínimas otimize estruturas fora deste grafo.

Execução CI: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50071957068
