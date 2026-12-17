# Etapa 583-CZ.3-AH.7.428 — sinergia entre perturbações de duas arestas

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

O resultado lexicográfico de uma perturbação simultânea de duas arestas pode ser explicado pelos resultados das duas perturbações isoladas correspondentes? Ou a combinação produz um resultado não separável?

## Definição operacional

Para cada par de arestas e cada combinação admissível de sinais (+1 ou −1), comparar o resultado lexicográfico completo do cenário simultâneo com:

1. o resultado de perturbar apenas a primeira aresta pelo mesmo delta;
2. o resultado de perturbar apenas a segunda aresta pelo mesmo delta;
3. o resultado-base sem perturbação.

O resultado é representado por custo da MST, número de MSTs primárias, escore secundário mínimo, multiplicidade do mínimo secundário e conjunto de árvores vencedoras. Assim, igualdade significa igualdade de todo o perfil lexicográfico, não apenas do custo primário.

## Classes

- `same_as_both_isolated`: o resultado simultâneo coincide com os dois resultados isolados.
- `matches_edge_a_only`: coincide apenas com a primeira perturbação isolada.
- `matches_edge_b_only`: coincide apenas com a segunda.
- `cancellation_to_baseline`: o resultado simultâneo retorna ao perfil-base, embora não coincida com nenhum resultado isolado.
- `novel_combined_outcome`: o resultado simultâneo difere dos dois resultados isolados e do perfil-base.

As classes são mutuamente exclusivas. Cenários excluídos por peso não positivo não entram na comparação.

## Implementação e validação

- Verificador: `scripts/verify_stage583cz3ah7_428_pairwise_synergy.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_428_pairwise_synergy.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-428.yml`.
- O verificador reutiliza a enumeração exaustiva AH.7.427 e os resultados isolados AH.7.425.
- A execução de CI está pendente; nenhum resultado empírico ou homologação é declarado nesta abertura.

## Limites

A análise restringe-se ao grafo ponderado finito de 8 vértices e 18 arestas, com perturbações discretas de magnitude 1 em dois pesos. A classificação operacional de não separabilidade não é uma probabilidade, uma noção universal de sinergia, um invariante topológico, nem um teorema geral sobre MSTs. A interpretação dependerá dos resultados efetivamente obtidos e da validação independente dos testes.
