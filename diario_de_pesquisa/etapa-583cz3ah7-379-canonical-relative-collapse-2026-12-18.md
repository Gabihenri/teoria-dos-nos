# Etapa 583-CZ.3-AH.7.379 — esquema canônico de colapso relativo

**Data:** 18/12/2026  
**Branch:** `research/ah7-379-canonical-collapse-scheme`.

## Objetivo

Substituir a escolha greedy de faces livres por uma sequência explícita e uniforme de colapsos para a triangulação AH.7.375.

## Lema local da banda

A banda é triangulada como leque de seis triângulos sobre o ciclo
[
(L_d,R_d,m_1,L_{\alpha(d)},R_{\alpha(d)},m_2).
]
As quatro arestas externas
[
R_dm_1,quad m_1L_{\alpha(d)},quad
R_{\alpha(d)}m_2,quad m_2L_d
]
são livres. Removem-se os quatro triângulos incidentes, um por vez, por essas arestas. Restam os dois triângulos de anexação ((b,L_d,R_d)) e ((b,L_{\alpha(d)},R_{\alpha(d)})). Eles são removidos pelas arestas radiais (bR_d) e (bR_{\alpha(d)}). As arestas (bL_d) e (bL_{\alpha(d)}), pertencentes à espinha, são preservadas.

## Lema local do disco de vértice

Para o ciclo de rotação ((d_1,\ldots,d_k)), o disco tem fronteira subdividida na ordem
[
L_{d_i},R_{d_i},s_{d_i},L_{d_{i+1}}.
]
Para cada (i), removem-se:
1. ((c,R_{d_i},s_{d_i})) pela aresta (R_{d_i}s_{d_i});
2. ((c,s_{d_i},L_{d_{i+1}})) pela aresta (s_{d_i}L_{d_{i+1}});
3. ((c,L_{d_i},R_{d_i})) pela aresta radial (cR_{d_i}).

A ordem também vale para (k=1), pois os três vértices de fronteira são distintos na construção AH.7.375. Ao final, cada (s_{d_i}) é uma folha ligada a (c), e cada (R_{d_i}) é uma folha ligada a (L_{d_i}).

## Teorema AH.7.379 — escopo explícito

Seja ((D,\alpha,\sigma)) um sistema ribbon finito, conexo e orientável. Considere a triangulação abstrata produzida por AH.7.375, com cantos, pontos médios e centros distintos conforme seus índices combinatórios. Então essa triangulação colapsa por pares simpliciais elementares, relativamente à subdivisão da espinha selecionada em AH.7.376, até exatamente essa espinha.

**Demonstração.** Primeiro executamos o esquema local em cada banda. As quatro arestas laterais são distintas das arestas de anexação e das arestas de outras bandas; logo, cada uma incide em um único triângulo no momento de sua remoção. Após esses quatro colapsos, as arestas radiais (bR_d) e (bR_{\alpha(d)}) tornam-se livres nos triângulos de anexação. Nenhuma aresta da espinha é removida.

Em seguida executamos o esquema local em cada disco. As arestas (R_ds_d) e (s_dL_{d_{i+1}}) não são arestas de anexação de bandas e, portanto, estão livres. Depois de remover os dois triângulos setoriais adjacentes, (cR_d) é livre no triângulo ((c,L_d,R_d)). As arestas (cL_d) da espinha permanecem.

Depois da fase bidimensional, as únicas arestas fora da espinha são:
- duas arestas radiais de centro de banda para pontos médios laterais por banda;
- uma aresta radial de centro de disco para ponto médio setorial por dardo;
- uma aresta (L_dR_d) por dardo.

Cada uma possui um extremo fora da espinha de grau um. Removem-se por colapsos unidimensionais, terminando exatamente na espinha. A sequência é finita e tem (12E) pares 2D e (6E) pares 1D: cada banda contribui com seis pares 2D e dois pares 1D; cada dardo contribui com três pares 2D e dois pares 1D. Como existem (E) bandas e (2E) dardos, as contagens seguem. (square)

## Verificação computacional

O novo verificador materializa a ordem canônica, confere em cada passo a condição de face livre, impede a remoção de células da espinha e reproduz o certificado desde o complexo inicial.

Fixtures:
- disco;
- anel;
- bouquet de três laços;
- theta com quatro arestas paralelas;
- árvore em estrela com vértice de valência quatro;
- grafo com ponte e laço;
- superfície de gênero um com uma fronteira.

## Escopo e ressalvas

O teorema é específico da triangulação AH.7.375. Não afirma que qualquer triangulação da mesma superfície, nem qualquer apresentação CW/ribbon, tenha a propriedade. A prova não depende de identificar o modelo com uma vizinhança derivada canônica: a sequência de colapsos é construída diretamente.

**Estado:** CI integral aprovada na execução 50190550391; verificador principal e cinco testes unittest passaram. A execução anterior 50190431359 falhou por fixture da árvore com número incorreto de dardos; o fixture foi corrigido e a nova execução passou.
