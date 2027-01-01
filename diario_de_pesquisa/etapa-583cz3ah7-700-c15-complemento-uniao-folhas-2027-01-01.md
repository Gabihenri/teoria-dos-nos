# AH.7.700-C15 — complemento da união de folhas

**Data:** 01/01/2027  
**CI:** [53107865091](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53107865091) — sucesso  
**Escopo:** núcleo bipartido de incidência padrão sem pontes.

## Objetivo
Identificar e classificar os vértices do lado L que não pertencem a nenhum dos conjuntos de folhas isolados pelos dois cortes mínimos.

## Resultados certificados
- O lado L contém 15 vértices.
- A união dos conjuntos de folhas dos dois cortes contém 11 vértices.
- O complemento contém exatamente quatro vértices.
- Os quatro têm grau 3 e a mesma vizinhança: {S0,S1,S2}.
- Os rótulos exatos impressos pelo verificador correspondem aos quatro parâmetros escalares -1, -2/3, -4/3 e -5/3 sobre a mesma quádrupla racional de coeficientes.

## Interpretação e limites
O complemento forma uma classe de quatro vértices com vizinhança idêntica no lado separador. A etapa seguinte testará formalmente a propriedade de gêmeos verdadeiros no grafo bipartido. O achado atual é exclusivamente combinatório; não implica equivalência ou inequivalência topológica e não resolve a torção de Whitehead.

## Reprodutibilidade
Verificador: `verificadores/ah7700_c15_leaf_union_complement.py`  
Workflow: `.github/workflows/ah7700-c15-leaf-union-complement.yml`  
Run: [53107865091](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53107865091).

**Conclusão:** AH.7.700-C15 homologada após CI bem-sucedida.
