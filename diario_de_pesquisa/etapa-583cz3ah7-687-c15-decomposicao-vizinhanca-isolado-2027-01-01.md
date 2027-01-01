# AH.7.687-C15 — decomposição induzida pela vizinhança do vértice isolado

**Data:** 01/01/2027  
**CI:** [53100415493](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53100415493) — sucesso.

## Resultados certificados

A remoção da vizinhança do vértice isolado (que também é o separador mínimo por vértices) produz duas componentes:

- **Transportado:** tamanhos 1 e 6; o separador induz exatamente 1 aresta; cada um dos três vértices do separador mantém 6 arestas para a componente maior.
- **Padrão:** tamanhos 1 e 19; o separador induz exatamente 3 arestas, formando um triângulo; as incidências com a componente maior são 10, 12 e 16.

Em ambos, os três vértices do separador são adjacentes ao vértice isolado. O resultado reproduz e refina a estrutura de separadores já certificada na AH.683.

## Limites

A decomposição e as incidências são propriedades dos grafos finitos. Não constituem um invariante topológico provado do nó nem resolvem a equivalência dos espaços de colagem ou a classe de Whitehead pertinente a C15.

**Estado:** homologada computacionalmente.
