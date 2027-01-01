# AH.7.697-C15 — classificação dos cortes mínimos de vértices

**Data:** 01/01/2027  
**Estado:** homologada por CI  
**Execução:** [GitHub Actions 53106120451](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53106120451)

## Resultados certificados
Foram enumerados exatamente dois cortes mínimos de tamanho 2 no núcleo padrão:
1. **S0,S2:** sete componentes residuais, com tamanhos [1,1,1,1,1,1,10].
2. **S1,S2:** seis componentes residuais, com tamanhos [1,1,1,1,1,11].

Os dois cortes compartilham S2. A diferença entre os perfis residuais foi confirmada pela CI.

## Interpretação e limites
Os cortes separam vértices do lado do separador e isolam folhas do grafo bipartido. A caracterização é estritamente combinatória, limitada ao núcleo padrão de incidência sem pontes. Não implica conclusão topológica sobre o objeto original.

## Reprodutibilidade
Verificador: `verificadores/ah7697_c15_classify_minimum_vertex_cuts.py`. CI 53106120451 concluída com sucesso.
