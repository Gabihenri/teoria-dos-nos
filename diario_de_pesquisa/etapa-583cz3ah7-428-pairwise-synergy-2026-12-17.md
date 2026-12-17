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

O resultado é representado por custo da MST, número de MSTs primárias, escore secundário mínimo, multiplicidade do mínimo secundário e conjunto de árvores vencedoras. Igualdade significa igualdade de todo o perfil lexicográfico, não apenas do custo primário.

## Classes

- `same_as_both_isolated`: coincide com os dois resultados isolados.
- `matches_edge_a_only`: coincide apenas com a primeira perturbação isolada.
- `matches_edge_b_only`: coincide apenas com a segunda.
- `cancellation_to_baseline`: retorna ao perfil-base, sem coincidir com nenhum resultado isolado.
- `novel_combined_outcome`: difere dos dois resultados isolados e do perfil-base.

As classes são mutuamente exclusivas. Cenários excluídos por peso não positivo não entram na comparação.

## Resultados exaustivos

CI principal: [50076614759](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50076614759) — concluída com sucesso em 17/12/2026. O verificador exaustivo e os quatro testes de classificação terminaram com sucesso (`Ran 4 tests ... OK`).

- Grafo: 8 vértices, 18 arestas.
- Pares não ordenados: 153; combinações candidatas: 612.
- Cenários admissíveis: **578**; excluídos: **34**, por peso não positivo.
- Perturbações isoladas usadas como referência: 35.
- Perfil-base: custo MST 15; 2 MSTs primárias; mínimo secundário 124, com minimizador único.
- `same_as_both_isolated`: **0**.
- `matches_edge_a_only`: **0**.
- `matches_edge_b_only`: **0**.
- `cancellation_to_baseline`: **85** (14,71%).
- `novel_combined_outcome`: **493** (85,29%).

Portanto, todos os 578 resultados simultâneos são não separáveis segundo a definição operacional adotada: 85 retornam ao perfil-base e 493 constituem perfis novos em relação à base e aos dois casos isolados. Isso não significa que todos os valores numéricos sejam distintos entre si; significa que cada cenário não coincide com seus próprios comparadores isolados/base.

### Estrutura dos pares e da árvore AH.421

A árvore-base selecionada na AH.421 é:
`(0,2), (1,3), (2,3), (2,4), (2,7), (4,5), (6,7)`.

Classificação dos 578 cenários pelo número de arestas perturbadas pertencentes a essa árvore:

| Relação com a árvore-base | Cenários novos | Cancelamentos | Total |
|---|---:|---:|---:|
| Uma aresta da árvore e uma externa | 286 | 0 | 286 |
| Duas arestas externas | 138 | 82 | 220 |
| Duas arestas da árvore | 69 | 3 | 72 |
| **Total** | **493** | **85** | **578** |

- Os 85 cancelamentos distribuem-se por **48 pares** distintos.
- Os outros **105 pares** tiveram apenas resultados novos em todas as combinações admissíveis.
- Entre os 493 resultados novos, os sinais `(-1,-1)`, `(-1,+1)`, `(+1,-1)` e `(+1,+1)` ocorreram, respectivamente, **136, 144, 145 e 153** vezes no conjunto total de cenários válidos.
- Todos os 286 cenários que perturbam uma aresta da árvore e uma externa foram classificados como resultado novo.
- Os cancelamentos concentraram-se nos pares de duas arestas externas (82) e, em menor número, nos pares de duas arestas da árvore (3).

## Interpretação

No grafo ponderado finito estudado, a composição de duas perturbações unitárias nunca reproduziu o perfil completo de qualquer uma das perturbações isoladas correspondentes. Em 85 casos, a combinação cancelou-se até o perfil-base; em 493, produziu um perfil lexicográfico novo. O efeito depende da interação entre as arestas e da hierarquia de otimização, não podendo ser reconstruído apenas observando cada perturbação isolada.

Esta é uma conclusão computacional exaustiva para o domínio enumerado, não uma lei geral de sinergia. A classificação de não separabilidade é relativa ao perfil escolhido e aos comparadores definidos.

## Implementação e validação

- Verificador: `scripts/verify_stage583cz3ah7_428_pairwise_synergy.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_428_pairwise_synergy.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-428.yml`.
- O verificador reutiliza a enumeração exaustiva AH.7.427 e os resultados isolados AH.7.425.
- CI: [50076614759](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50076614759), sucesso; 4 testes aprovados.

## Limites lógicos

A análise restringe-se ao grafo ponderado finito de 8 vértices e 18 arestas, com perturbações discretas de magnitude 1 em dois pesos. Não é uma probabilidade, uma noção universal de sinergia, um invariante topológico, nem um teorema geral sobre MSTs. A CI valida o cálculo e os testes implementados, mas não substitui uma demonstração matemática geral nem auditoria bibliográfica de novidade.
