# Etapa 583-CZ.3-AH.7.394 — isomorfismo completo da apresentação de grafo de espaços

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo

Construir a correspondência completa entre a apresentação algébrica do grafo de quatro pares de calças e a apresentação celular do quociente CW da AH.386, incluindo geradores internos, letras estáveis, todas as relações e um mapa inverso explícito.

## Construção

O verificador:
1. fixa o ponto-base no espaço-vértice 0 e levanta caminhos pela árvore geradora do grafo de espaços;
2. transporta cada gerador de cada grupo de vértice por caminhos na árvore geradora local da superfície;
3. representa cada letra estável por um laço que percorre os caminhos aos dois lados da colagem não pertencente à árvore;
4. traduz todos os caminhos para a base livre celular tree-cotree;
5. substitui as imagens em todos os relatores da apresentação algébrica;
6. executa as eliminações unitárias de Tietze, preservando a expressão de cada gerador eliminado nos geradores sobreviventes;
7. verifica o mapa inverso em ambas as composições, inclusive nos geradores originais antes das eliminações.

## Resultado computacional

A apresentação algébrica original contém 118 geradores e 113 relatores. As 113 eliminações unitárias de Tietze deixam cinco geradores e nenhum relator, portanto uma apresentação explícita de (F_5).

Os cinco geradores sobreviventes, na ordem retornada pelo verificador, são:
[
A=V0\_g6,\quad B=V2\_g2,\quad C=V3\_g6,\quad D=t1,\quad E=t2.
]

Suas imagens na base celular ((x_1,\ldots,x_5)) são:
[
A\mapsto x_2,\quad
B\mapsto x_4^{-1}x_3x_4,\quad
C\mapsto x_5x_3x_1^{-1}x_5^{-1},\quad
D\mapsto x_4^{-1},\quad
E\mapsto x_5.
]

Resolvendo essas igualdades, obtemos o mapa inverso explícito:
[
egin{aligned}
x_1&\mapsto E^{-1}C^{-1}ED^{-1}BD,\\
x_2&\mapsto A,\\
x_3&\mapsto D^{-1}BD,\\
x_4&\mapsto D^{-1},\\
x_5&\mapsto E.
end{aligned}
]

O script expande também cada um dos 113 passos de Tietze, de modo que os 118 geradores originais são expressos nos cinco sobreviventes. Em seguida, confere que:
- todos os 113 relatores originais são enviados à palavra identidade;
- as duas composições dos mapas recuperam os cinco geradores celulares;
- a composição inversa coincide com a expressão Tietze para cada um dos 118 geradores originais;
- o grafo de Stallings das imagens dos cinco sobreviventes dobra à roseta de cinco laços, certificando que eles geram (F_5).

Assim, a aplicação induzida é um epimorfismo (F_5\to F_5). Como grupos livres finitamente gerados são Hopfianos, ela é um isomorfismo. A construção fornece também o mapa inverso em palavras dos geradores algébricos sobreviventes.

## Geometria

O quociente permanece uma superfície orientável de gênero 2, com duas componentes de fronteira, 53 vértices, 165 arestas e 108 faces. A base celular livre tem posto 5, conforme (2g+b-1=2(2)+2-1=5).

## Arquivos

- `scripts/verify_stage583cz3ah7_394_full_graph_to_cellular_isomorphism.py`
- `scripts/tests/test_stage583cz3ah7_394_full_graph_to_cellular_isomorphism.py`
- `.github/workflows/verify-stage583cz3ah7-394.yml`

## Limites

A equivalência está certificada para a fixture finita AH.386 e para as escolhas determinísticas de árvores, orientações e pontos-base implementadas. Não se afirma um algoritmo geral de equivalência de apresentações nem generalização automática para outros grafos de superfícies.

## Estado

A homologação depende da conclusão verde da CI final após a atualização deste diário e do índice mestre.


## Homologação

A execução final da CI [50059806570](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50059806570) foi concluída com sucesso após a atualização do diário: verificador aprovado e quatro testes aprovados. O verificador confirmou 118 geradores, 113 relatores, 113 eliminações unitárias, cinco geradores sobreviventes, todas as relações anuladas e ambas as composições verificadas. O quociente tem duas componentes de fronteira e base livre celular de posto 5.
