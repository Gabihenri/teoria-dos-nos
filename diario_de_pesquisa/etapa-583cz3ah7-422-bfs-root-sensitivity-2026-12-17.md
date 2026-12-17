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
