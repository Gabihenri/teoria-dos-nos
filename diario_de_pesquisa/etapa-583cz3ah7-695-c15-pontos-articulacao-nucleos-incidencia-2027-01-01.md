# AH.7.695-C15 — pontos de articulação dos núcleos de incidência

**Data:** 01/01/2027  
**Estado:** homologada por CI  
**Execução:** [GitHub Actions 53104832955](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53104832955)

## Objetivo
Determinar se os núcleos bipartidos sem pontes certificados em AH.7.694-C15 possuem pontos de articulação.

## Resultados certificados
- **Transportado:** zero pontos de articulação; o núcleo é biconexo.
- **Padrão:** zero pontos de articulação; o núcleo é biconexo.
- A execução verificou também os tamanhos e perfis de graus dos núcleos, preservando os resultados de AH.7.694-C15.

## Interpretação e limites
A ausência de pontos de articulação significa que a remoção de qualquer vértice isolado do núcleo não o desconecta. Em conjunto com a ausência de pontes, isso estabelece robustez local por remoção única de vértice e aresta, no sentido combinatório dos grafos analisados. Não determina a conectividade por remoção de dois ou mais vértices e não implica equivalência topológica dos objetos originais.

## Reprodutibilidade
Verificador: `verificadores/ah7695_c15_incidence_core_articulation.py`. Workflow: `.github/workflows/ah7695-c15-incidence-core-articulation.yml`. CI 53104832955 concluída com sucesso.
