# AH.7.675-C15 — invariantes dos grafos de adjacência e imagens sob as 384 isometrias

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente no escopo finito, com correção da AH.657.  
**Verificador:** `verificadores/ah7675_c15_adjacency_graph_isometry_orbits.py`  
**Workflow/CI:** [53093932108](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53093932108) — sucesso.  
**Commit de execução:** `cf0d566a4de81ab7d87cc58ceb12390de0066f13`.

## Objetivo e convenções

Recalcular, em coordenadas racionais exatas do cubo parâmetro adaptado, os grafos simples de interseção por pares dos hiperplanos geométricos distintos não pertencentes à fronteira. Dois nós são adjacentes quando a interseção dos hiperplanos encontra o domínio. A existência de interseção é certificada por testemunhos obtidos ao acrescentar duas faces de fronteira e resolver um sistema de quatro equações independentes.

A análise separa duas convenções: (i) reprodução da lista de fronteira usada pela AH.657, para identificar a origem da discrepância; (ii) fronteira geométrica correta do cubo unitário, (y_i=0) ou (y_i=1), que é preservada por todas as 384 permutações assinadas.

## Correções da AH.657

Foram identificados dois erros independentes:

1. A contagem antiga usava `sum(deg.values())//2`, mas `deg` era um `Counter` de frequências de graus. Essa expressão retorna metade do número de vértices, não o número de arestas. A contagem correta é (rac12sum_vdeg(v)).
2. Os registros de fronteira ((2P^{-1}_{i,*},k)), com (k=0,2), transformam-se em (y_i=0) e (y_i=1/2), não em (y_i=0) e (y_i=1). O conjunto herdado tem órbita de tamanho 16 e estabilizador 24 sob o grupo das 384 isometrias; a fronteira verdadeira do cubo tem órbita 1 e estabilizador 384.

Portanto, os antigos números 24/14 de arestas não são válidos. A reprodução da convenção herdada, agora com contagem correta, dá 27/110 arestas. A construção com a fronteira geométrica correta dá os resultados abaixo.

## Resultados com a fronteira geométrica correta

### Família transportada

- Hiperplanos-nó: 48.
- Arestas: 30.
- Histograma de graus: ({0:38, 3:1, 4:1, 5:3, 7:2, 8:3}).
- Componentes: uma componente de 10 nós e 38 vértices isolados; 39 componentes no total.
- Número ciclomático: 21.
- Pontos de articulação: 0; pontes: 0.
- Blocos biconexos: 1, com 10 vértices e 30 arestas.
- Testemunhos de fronteira por aresta: histograma ({4:24,6:6}).

### Família padrão

- Hiperplanos-nó: 31.
- Arestas: 156.
- Histograma de graus: ({0:8, 3:1, 6:1, 9:1, 10:1, 11:1, 13:4, 14:4, 15:3, 16:4, 17:1, 19:1, 20:1}).
- Componentes: uma componente de 23 nós e 8 vértices isolados; 9 componentes no total.
- Número ciclomático: 134.
- Pontos de articulação: 0; pontes: 0.
- Blocos biconexos: 1, com 23 vértices e 156 arestas.
- Testemunhos de fronteira por aresta: histograma ({3:40,4:46,5:28,6:19,7:10,8:9,9:3,10:1}).

## Imagens sob as 384 isometrias

Foram enumeradas as 24 permutações de coordenadas e as 16 escolhas de sinais, com transporte exato de normais, níveis, nós e arestas.

| Objeto | Imagens distintas do conjunto de nós | Imagens distintas do grafo | Estabilizador do grafo |
|---|---:|---:|---:|
| Transportado, fronteira correta | 384 | 384 | 1 |
| Padrão, fronteira correta | 384 | 384 | 1 |
| Transportado, fronteira herdada (reprodução) | 384 | 384 | 1 |
| Padrão, fronteira herdada (reprodução) | 384 | 384 | 1 |

Em todos os quatro casos, órbita × estabilizador = 384. A fronteira herdada, contudo, não é invariante sob o grupo completo: sua própria órbita tem tamanho 16 e estabilizador 24. Assim, a reprodução herdada não deve ser confundida com uma construção equivariante do cubo.

## Interpretação e limites

Os grafos transportado e padrão são distintos em ambas as convenções finitas. A correção geométrica altera sobretudo a família padrão: 28 nós/110 arestas na reprodução herdada passam a 31 nós/156 arestas quando se usam as faces verdadeiras do cubo. Na família transportada, a contagem muda de 27 para 30 arestas.

As 384 imagens são imagens combinatórias e geométricas dos grafos finitos sob isometrias assinadas do cubo parâmetro. Não constituem prova de não-equivalência topológica global, não determinam o complemento do arranjo e não identificam uma classe de torção de Whitehead.

**Conclusão:** AH.7.675-C15 homologada computacionalmente. A AH.657 fica corrigida quanto à contagem de arestas e à definição da fronteira; a referência válida para a fronteira geométrica do cubo é a recomputação desta etapa.
