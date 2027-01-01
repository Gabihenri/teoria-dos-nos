# AH.7.682-C15 — conectividade por vértices das componentes não triviais

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente  
**CI:** [53097936512](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53097936512)

## Pergunta

Determinar a conectividade por vértices das componentes não triviais dos grafos de adjacência transportado e padrão, contando os cortes mínimos.

## Método

Os grafos foram reconstruídos pela auditoria independente de Cramer. Para cada componente não trivial, o verificador enumera subconjuntos de vértices em ordem crescente de cardinalidade e testa exatamente a conectividade do grafo induzido remanescente. A primeira cardinalidade que desconecta a componente é a conectividade por vértices; a enumeração completa dessa camada conta os cortes mínimos. Uma testemunha é retestada.

## Resultados

- **Transportado:** componente não trivial com 10 vértices; conectividade por vértices `κ(G_t^*)=3`; existe exatamente 1 corte mínimo; testemunha com 3 vértices.
- **Padrão:** componente não trivial com 23 vértices; conectividade por vértices `κ(G_s^*)=3`; existe exatamente 1 corte mínimo; testemunha com 3 vértices.
- A reconstrução independente reproduziu os grafos de 48 vértices/30 arestas e 31 vértices/156 arestas, respectivamente.

## Interpretação e limites

As duas componentes não triviais são 3-conexas por vértices e têm um único conjunto separador mínimo de cardinalidade 3. Isso é uma propriedade dos grafos finitos definidos pela construção e não uma afirmação sobre conectividade do complemento, do espaço de colagem ou do nó. Não demonstra equivalência nem não-equivalência topológica e não resolve a classe de Whitehead pertinente a C15.

## Reprodutibilidade

- Verificador: `verificadores/ah7682_c15_vertex_connectivity.py`
- Workflow: `.github/workflows/ah7682-c15-vertex-connectivity.yml`
- Execução aprovada: [GitHub Actions 53097936512](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53097936512)