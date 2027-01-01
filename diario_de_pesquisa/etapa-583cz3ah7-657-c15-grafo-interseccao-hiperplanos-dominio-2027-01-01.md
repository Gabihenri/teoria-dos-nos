> **Correção AH.7.675-C15 (01/01/2027):** os valores de arestas publicados nesta etapa estavam incorretos porque a variável `deg` era um histograma de frequências e `sum(deg.values())//2` contava metade dos vértices, não metade da soma dos graus. Além disso, os planos de fronteira `(2P^{-1}_{i,*}, k)`, com (k=0,2), transportam-se para níveis (y_i=0,1/2), não para as duas faces (y_i=0,1) do cubo unitário. Os resultados anteriores ficam preservados apenas como histórico e são substituídos pela recomputação exata da AH.675: fronteira correta do cubo unitário, 48/31 nós e 30/156 arestas (família transportada/padrão). Ver [AH.7.675-C15](etapa-583cz3ah7-675-c15-invariantes-grafo-adjacencia-isometrias-2027-01-01.md).

# AH.7.657-C15 — grafo exato de interseção dos hiperplanos no domínio

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente no escopo finito e após deduplicação geométrica  
**CI:** [run 53083510648](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53083510648) — sucesso

## Objetivo

Construir um grafo simples cujos nós são hiperplanos geométricos distintos não pertencentes à fronteira do domínio adaptado. Dois nós são adjacentes quando a interseção dos dois hiperplanos encontra o domínio. A viabilidade é certificada por testemunho exato obtido ao acrescentar duas hiperfaces da fronteira e resolver um sistema de quatro equações independentes.

## Deduplicação

Antes da construção do grafo, as equações são normalizadas racionalmente. Assim, múltiplos escalares que descrevem o mesmo hiperplano são tratados como um único nó. A família transportada tem 48 hiperplanos distintos não pertencentes à fronteira; a família padrão tem 28.

## Resultados certificados

**Família transportada:** 48 nós; 24 arestas; histograma de graus {0:38, 3:2, 4:2, 5:2, 7:2, 8:2}; 27 testemunhos de interseção encontrados.

**Família padrão:** 28 nós; 14 arestas; histograma de graus {0:8, 4:1, 6:1, 8:2, 9:2, 10:2, 11:4, 12:2, 13:1, 14:1, 15:3, 16:1}; 110 testemunhos encontrados.

A CI verificou a simetria da adjacência, ausência de laços e identidade entre a soma dos graus e o dobro do número de arestas.

## Interpretação e limites

Os grafos finitos têm tamanhos e distribuições de graus diferentes. Isso é um invariante combinatório da construção específica, mas ainda não é um cálculo dos grupos de automorfismos, nem prova de não-equivalência topológica global. Os 38 nós isolados no grafo transportado e os 8 no padrão indicam que, segundo o critério de interseção no domínio, esses hiperplanos não intersectam nenhum outro hiperplano não fronteiriço do conjunto considerado.

## Próxima questão

Auditar a enumeração geométrica de todos os hiperplanos e vértices após deduplicação, pois etapas anteriores usaram registros de equações que podem representar o mesmo hiperplano. AH.658 reconstitui os arranjos com equações geométricas distintas e recalcula os vértices e multiplicidades.

## Reprodutibilidade

Execução oficial no commit e879fb8b981dd7f685c23bedd4453b2ba9b996fa; job verify concluído com sucesso. Os valores foram extraídos do log oficial.
