# AH.7.694-C15 — núcleo de incidência sem pontes

**Data:** 01/01/2027  
**Estado:** homologada por CI  
**Execução:** [GitHub Actions 53104453207](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53104453207)  
**Verificador:** `verificadores/ah7694_c15_bridge_free_incidence_core.py`

## Objetivo
Remover as quatro pontes classificadas em AH.7.693-C15 e auditar os núcleos remanescentes dos grafos bipartidos de incidência.

## Resultados certificados
- **Transportado:** 9 vértices, 18 arestas, perfil de graus `[3,3,3,3,3,3,6,6,6]`, zero pontes.
- **Padrão:** 18 vértices, 34 arestas, perfil de graus `[2,2,2,2,2,2,2,2,2,2,2,3,3,3,9,10,15]`, zero pontes.

A execução reproduziu os dados de construção e os resultados anteriores usados como entrada; ambos os núcleos passaram nas asserções. O perfil padrão corrigido foi confirmado pela execução.

## Interpretação e limites
A remoção das quatro arestas-ponte do grafo padrão deixa um núcleo conexo e sem pontes, assim como o núcleo transportado. Os perfis de graus continuam diferentes. Isso descreve somente os grafos finitos bipartidos de incidência definidos no capítulo C15. Não demonstra equivalência nem inequivalência topológica dos objetos originais, e não resolve a questão da torção de Whitehead.

## Reprodutibilidade
CI 53104453207 concluída com sucesso. O verificador e o workflow correspondentes permanecem versionados no repositório.
