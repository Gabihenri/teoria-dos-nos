# AH.7.654-C15 — classes de vizinhança dos hiperplanos na incidência colorida

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente no escopo finito declarado  
**CI:** [run 53082839167](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53082839167) — sucesso  
**Verificador:** `verificadores/ah7654_c15_colored_incidence_neighborhood_classes.py`

## Objetivo

Após AH.653 distinguir individualmente os 67 vértices comuns por fingerprints exatos, esta etapa examina os nós correspondentes aos hiperplanos. Para cada família, agrupa hiperplanos que têm a mesma vizinhança dentro do conjunto dos 67 vértices comuns.

## Resultados certificados

- Vértices comuns: **67**, todos com fingerprints singleton em AH.653.
- Família transportada: **64 hiperplanos**, **19 vizinhanças distintas**; histograma dos tamanhos das classes: **{1: 10, 2: 8, 38: 1}**. Há 54 hiperplanos em classes não unitárias.
- Família padrão: **38 hiperplanos**, **29 vizinhanças distintas**; histograma: **{1: 26, 2: 2, 8: 1}**. Há 12 hiperplanos em classes não unitárias.
- O produto das permutações internas às classes de vizinhança é
  **21594390462723437389991415066332155311292416000000000**.

A CI confirmou que as classes cobrem exatamente os 64 e 38 hiperplanos, respectivamente, e terminou com `PASS`.

## Interpretação

Ao contrário dos vértices, os hiperplanos não são individualizados pela vizinhança restrita aos 67 vértices comuns: há classes repetidas, inclusive uma classe de 38 hiperplanos na família transportada e uma classe de 8 na família padrão.

O produto de fatoriais é apenas um limite superior para as permutações que não são descartadas por esse teste restrito. Não é a ordem do grupo de automorfismos: os hiperplanos podem ter incidências diferentes com vértices que não pertencem à interseção comum, e restrições adicionais podem eliminar muitas ou todas essas permutações.

## Limites

Não foi calculado o grupo de automorfismos completo do grafo bipartido. Também não se conclui equivalência ou não-equivalência topológica global. A próxima etapa deve comparar as vizinhanças completas de cada hiperplano em todos os vértices do seu próprio arranjo e, depois, impor simultaneamente as restrições de incidência.

## Reprodutibilidade

A execução oficial ocorreu no commit `5a7ab3f1f71b305bb4a9c36a204e21b59e47ee16`; job `verify` concluído com sucesso. Os números foram extraídos do log oficial.
