# AH.7.699-C15 — sobreposição dos conjuntos de folhas dos cortes mínimos

**Data:** 01/01/2027  
**CI:** [53107101645](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53107101645) — sucesso  
**Escopo:** núcleo bipartido de incidência padrão sem pontes.

## Objetivo
Comparar os conjuntos de vértices que se tornam componentes unitárias após a remoção de cada um dos dois cortes mínimos de cardinalidade 2.

## Resultados certificados
- Para {S0,S2}, o conjunto de folhas isoladas tem cardinalidade 6.
- Para {S1,S2}, o conjunto tem cardinalidade 5.
- A interseção dos conjuntos é vazia.
- A união tem cardinalidade 11; a diferença simétrica também tem cardinalidade 11.
- Portanto, nenhum vértice isolado por um corte é isolado pelo outro.

## Interpretação e limites
Os cortes partilham S2, mas isolam conjuntos completamente disjuntos de vértices do lado L. Trata-se de uma propriedade exata do grafo finito de incidência padrão sem pontes. Não é, por si só, um invariante topológico, não prova equivalência ou inequivalência dos objetos topológicos e não resolve a torção de Whitehead.

## Reprodutibilidade
Verificador: `verificadores/ah7699_c15_minimum_cut_leaf_overlap.py`  
Workflow: `.github/workflows/ah7699-c15-minimum-cut-leaf-overlap.yml`  
Run: [53107101645](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53107101645).

**Conclusão:** AH.7.699-C15 homologada após CI bem-sucedida.
