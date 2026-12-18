# Etapa 583-CZ.3-AH.7.379 — esquema canônico de colapso relativo

**Data:** 18/12/2026  
**Branch:** `research/ah7-379-canonical-collapse-scheme`.

## Objetivo

Substituir a dependência de uma escolha greedy de faces livres por uma sequência explícita e uniforme de colapsos para a triangulação AH.7.375.

## Lema combinatório local: banda

A triangulação de cada banda é um leque de seis triângulos sobre o ciclo
[
(L_d,R_d,m_1,L_{\alpha(d)},R_{\alpha(d)},m_2).
]
As quatro arestas externas
[
R_dm_1,quad m_1L_{\alpha(d)},quad
R_{\alpha(d)}m_2,quad m_2L_d
]
são livres relativamente ao restante complexo. Removem-se os quatro triângulos incidentes, um por vez, por essas arestas. Restam os dois triângulos de anexação ((b,L_d,R_d)) e ((b,L_{\alpha(d)},R_{\alpha(d)})). Eles são removidos pelas arestas radiais (bR_d) e (bR_{\alpha(d)}), respectivamente. As arestas (bL_d) e (bL_{\alpha(d)}) são preservadas como parte da espinha.

Após essa fase, os pontos médios laterais (m_1,m_2) só permanecem incidentes às arestas radiais que os ligam ao centro da banda; são folhas no 1-esqueleto residual.

## Lema combinatório local: disco de vértice

Para um ciclo de rotação ((d_1,\ldots,d_k)), o disco tem fronteira subdividida em
[
L_{d_i},R_{d_i},s_{d_i},L_{d_{i+1}}.
]
Para cada (i), removem-se:
1. ((c,R_{d_i},s_{d_i})) pela aresta (R_{d_i}s_{d_i});
2. ((c,s_{d_i},L_{d_{i+1}})) pela aresta (s_{d_i}L_{d_{i+1}});
3. ((c,L_{d_i},R_{d_i})) pela aresta radial (cR_{d_i}).

A ordem é válida também para (k=1): os três vértices de fronteira continuam distintos pela construção AH.7.375. Após os colapsos 2D, cada (s_{d_i}) é uma folha ligada a (c), e cada (R_{d_i}) é uma folha ligada a (L_{d_i}).

## Teorema no modelo explícito

**Teorema AH.7.379 (colapso relativo da triangulação disco-banda).** Seja ((D,\alpha,\sigma)) um sistema ribbon finito, conexo e orientável, e considere a triangulação abstrata produzida pelo algoritmo AH.7.375, com intervalos de anexação distintos e sem identificação de vértices dentro de uma simplex. Então essa triangulação colapsa por colapsos simpliciais elementares, relativamente à subdivisão da espinha escolhida em AH.7.376, até exatamente essa espinha.

**Demonstração.** Execute primeiro o esquema local de cada banda. As quatro arestas laterais são distintas das arestas de anexação e de qualquer outra banda, pois os cantos e pontos médios são indexados pelo dardo e pela banda. Assim, em cada passo a aresta lateral indicada incide em um único triângulo. Após os quatro passos, cada aresta radial até um canto (R) é livre no triângulo de anexação correspondente. Nenhum passo remove as arestas radiais (bL) que pertencem à espinha.

Depois de remover todas as bandas, execute o esquema local de cada disco. As arestas (R_ds_d) e (s_dL_{d_{i+1}}) não são arestas de anexação de banda; portanto são livres, uma por vez. A aresta radial (cR_d) torna-se livre após os dois triângulos de setor adjacentes terem sido removidos. Preservam-se as arestas (cL_d) da espinha.

Ao final, não restam 2-simplexes. As únicas arestas fora da espinha são: as radiais dos centros das bandas aos seus pontos médios laterais, as radiais dos centros dos discos aos pontos médios setoriais, e as arestas (L_dR_d). Cada uma tem um extremo não pertencente à espinha de grau um. Removem-se essas arestas por colapsos 1D. O complexo restante é exatamente a subdivisão da espinha. A sequência é finita porque há (6E+3\sum_v\deg(v)=12E) colapsos 2D e (2E+\sum_v\deg(v)+2E=5E) colapsos 1D, usando (sum_v\deg(v)=2E). Portanto são (12E) colapsos 2D e (5E) colapsos 1D. (square)

**Observação sobre a contagem:** o script é a fonte de verificação da contagem operacional; qualquer divergência entre contagem algébrica e log deve ser corrigida antes da publicação. Para cada banda há 6 colapsos 2D e 2 colapsos 1D; para cada dardo há 3 colapsos 2D e 2 colapsos 1D (setor e aresta de anexação). Como há (2E) dardos, totalizam-se (6E+6E=12E) colapsos 2D e (2E+4E=6E) colapsos 1D. A contagem correta é, portanto, **12E pares 2D e 6E pares 1D**.

## Verificação computacional

O novo verificador constrói a ordem canônica, verifica em cada passo a condição de face livre, impede a remoção de células da espinha e reproduz independentemente o certificado desde o complexo inicial. Fixtures: disco, anel, bouquet de três laços, theta com quatro arestas paralelas, árvore com vértice de alta valência, grafo com ponte e laço, e superfície de gênero um com uma fronteira.

## Escopo e ressalvas

O teorema é sobre a triangulação explícita AH.7.375, não sobre qualquer triangulação da mesma superfície nem qualquer apresentação CW/ribbon. Não é necessário identificar a triangulação com uma vizinhança derivada canônica: a sequência de colapsos é dada diretamente. A validade depende de manter distintos os cantos, pontos médios e centros criados por índices locais, como no código AH.7.375.

**Estado:** implementação e CI submetidas; homologação pendente.
