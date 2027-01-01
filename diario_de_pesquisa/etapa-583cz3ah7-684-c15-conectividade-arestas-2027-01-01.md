# AH.7.684-C15 — conectividade por arestas

**Data:** 01/01/2027  
**Branch:** `main`  
**CI:** [53098751375](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53098751375) — sucesso.

## Objetivo

Calcular exatamente a conectividade por arestas das componentes não triviais dos grafos finitos de adjacência transportado e padrão, contando todos os cortes mínimos.

## Método e auditoria

O verificador `verificadores/ah7684_c15_edge_connectivity.py` reconstrói independentemente os grafos a partir da auditoria Cramer anterior, restringe a análise à maior componente não trivial e enumera conjuntos de arestas removidas por cardinalidade crescente até encontrar cortes desconectantes. A CI reproduziu os grafos-base e certificou o resultado.

## Resultados

- **Transportado:** 10 vértices, 30 arestas, conectividade por arestas 3; exatamente um corte mínimo; a remoção divide a componente em tamanhos 1 e 9.
- **Padrão:** 23 vértices, 156 arestas, conectividade por arestas 3; exatamente um corte mínimo; a remoção divide a componente em tamanhos 1 e 22.

As três arestas de cada corte mínimo estão identificadas exatamente no log da CI por suas chaves geométricas racionais. O verificador registra essas chaves integralmente.

## Interpretação e limites

Nos dois grafos finitos, a conectividade por arestas coincide numericamente com a conectividade por vértices certificada na AH.682, e cada tipo de corte mínimo é único. Os cortes por arestas isolam um vértice em cada componente. Isso é uma propriedade dos grafos finitos construídos e não implica equivalência, inequivalência ou desconexão dos espaços topológicos de colagem. A classe de Whitehead pertinente a C15 permanece em aberto.

**Estado:** homologada computacionalmente após CI bem-sucedida.
