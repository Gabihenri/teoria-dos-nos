# Etapa 583-CZ.3-J — identidade de correção de caminhadas de comprimento três

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** execuções `49736594619` e `49736627281`, ambas aprovadas.

## Identidade

Seja (A) a matriz de adjacência bipartida (linhas × colunas). O produto (AA^TA) conta caminhadas de três arestas entre cada par ((r,c)). Uma caminhada dessas não é simples apenas quando repete um dos extremos. Se ((r,c)) é aresta, o número dessas caminhadas degeneradas é exatamente (deg(r)+deg(c)-1); se não é aresta, nenhuma repetição de extremo é possível.

Logo, a multiplicidade de caminhos simples de três arestas é:

[
P_{r,c}=(AA^TA)_{r,c}-A_{r,c}(deg(r)+deg(c)-1).
]

## Verificação

O oráculo compara a expressão com enumeração direta, sem usar a identidade no lado de referência:
- todos os 65.536 grafos bipartidos 4×4;
- 1.000 grafos retangulares aleatórios, com dimensões e densidades variadas;
- semente pseudoaleatória fixa 5830310.

As duas execuções da CI concluíram com sucesso. O log da primeira registra explicitamente `status: passed`, `exhaustive_4x4_graphs: 65536` e `random_rectangular_graphs: 1000`.

## Limites

A etapa valida a identidade em grafos pequenos. Não executa (AA^TA) na base completa, não materializa as multiplicidades por par de extremos e não resolve a condição de disjunção interna de dois caminhos. Portanto, não fornece uma contagem global de ciclos de comprimento oito.

**Conclusão:** identidade homologada no escopo do oráculo exaustivo/aleatório.
