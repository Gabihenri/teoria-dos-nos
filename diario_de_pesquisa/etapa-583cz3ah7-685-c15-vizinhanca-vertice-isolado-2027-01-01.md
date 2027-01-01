# AH.7.685-C15 — grau e vizinhança do vértice isolado

**Data:** 01/01/2027  
**CI:** [53099422558](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53099422558) — sucesso.

## Objetivo e método

Verificar se o corte mínimo único de três arestas identificado na AH.684 é exatamente a estrela de arestas de um vértice de grau 3, e registrar sua vizinhança exata. O verificador reconstrói independentemente os grafos pela auditoria Cramer, enumera os cortes de três arestas e compara o corte encontrado com todas as arestas incidentes ao vértice isolado.

## Resultados

- **Transportado:** vértice isolado de grau 3, chave exata `((0,1,0,2),0)); vizinhos com chaves `((0,0,1,0),1)`, `((1,0,0,0),1)` e `((1,0,1/3,0),0)`. A remoção deixa os outros 9 vértices conectados.
- **Padrão:** vértice isolado de grau 3, chave exata `((1,-1/3,2/3,-2/3),-2)`; vizinhos com chaves `((0,0,1,-2),-4)`, `((1,-1/3,2/3,0),-2/3)` e `((1,0,0,1),2)`. A remoção deixa os outros 22 vértices conectados.

Em ambos os casos, o conjunto das três arestas incidentes ao vértice coincide exatamente com o único corte mínimo por arestas certificado na AH.684.

## Limites

O resultado identifica a estrutura local dos grafos finitos analisados. Não implica que os objetos topológicos subjacentes sejam equivalentes ou não equivalentes; a questão topológica de C15 e a classe de Whitehead pertinente permanecem abertas.

**Estado:** homologada computacionalmente.
