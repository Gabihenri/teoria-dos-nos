# Etapa 583-CZ.3-AH.7.384 — grupoides e grafos de espaços em colagens múltiplas

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Problema

AH.7.382 tratava a colagem por uma única circunferência conexa. Quando duas superfícies conexas são identificadas ao longo de (k) circunferências disjuntas, uma única relação de amalgamação não registra todos os caminhos que conectam as componentes da interseção. A estrutura correta é descrita por grupoide fundamental ou, no modelo de grafo de espaços, por geradores estáveis associados às arestas fora de uma árvore geradora.

## Modelo algébrico

Considere dois espaços conexos (X,Y) como vértices de um grafo e cada circunferência de colagem como uma aresta. Para (k) componentes circulares:
- há dois grupos de vértice, (pi_1(X)) e (pi_1(Y));
- escolhe-se uma das (k) arestas como aresta da árvore geradora;
- cada uma das (k-1) arestas restantes fornece um gerador estável (t_j);
- a primeira componente produz a relação ordinária de identificação;
- cada componente adicional produz uma relação conjugada que transporta o laço de fronteira de um lado ao outro.

Esquematicamente, com mapas de fronteira (i_{X,j}) e (i_{Y,j}):

[
i_{X,0}(c_0)=i_{Y,0}(f_{0*}(c_0)),
]

[
t_j i_{X,j}(c_j)t_j^{-1}=i_{Y,j}(f_{j*}(c_j)),
quad j=1,ldots,k-1.
]

A convenção de grau (+1/-1) registra a orientação dos ciclos de fronteira escolhidos. O número de geradores estáveis é (k-1), o posto ciclomático do grafo com dois vértices e (k) arestas paralelas.

## Experimento central: anel + anel por duas fronteiras

A colagem das duas componentes de fronteira de um anel com as duas componentes de outro anel produz um toro:
- classificação geométrica: superfície orientável de gênero 1;
- característica de Euler: (chi=0);
- grupo fundamental esperado: (mathbb Z^2);
- apresentação algébrica: dois geradores essenciais, incluindo um gerador estável, com relação de comutação após as identificações de fronteira.

O verificador compara a apresentação do grafo de espaços com a apresentação celular do quociente CW, após as eliminações elementares de Tietze de AH.7.383. Também calcula o posto da abelianização racional, que deve ser 2.

Como controle, a colagem de anel com anel por apenas uma fronteira não introduz gerador estável e conserva posto abeliano 1.

## Implementação e testes

Arquivos:
- `scripts/verify_stage583cz3ah7_384_graph_of_spaces_multiple_boundary_gluing.py`
- `scripts/tests/test_stage583cz3ah7_384_graph_of_spaces_multiple_boundary_gluing.py`
- `.github/workflows/verify-stage583cz3ah7-384.yml`

Cinco testes cobrem:
1. colagem dupla de anéis e surgimento de um gerador estável;
2. comparação com a apresentação CW do toro;
3. caso de uma única fronteira como controle;
4. rejeição de componentes repetidas;
5. validação do número e dos valores dos graus de fronteira.

## Estado epistemológico e limites

**Teorema aplicado:** a apresentação de grafo de espaços com geradores estáveis é a forma algébrica esperada para o grupo fundamental da união, sob as hipóteses de conectividade e colagem por subespaços circulares apropriados.

**Verificado computacionalmente:** duas superfícies poligonais conexas, coladas por uma ou duas circunferências pareadas; coincidência de assinaturas reduzidas nos fixtures; classificação do toro e posto da abelianização.

**Não demonstrado por esta implementação:** um construtor geral de grupoide fundamental para qualquer número de espaços e componentes; tratamento de mapas não injetivos arbitrários; decisão geral de equivalência de apresentações. A assinatura reduzida continua sendo uma comparação algorítmica limitada às transformações implementadas.

## Próxima direção

Generalizar de dois espaços para um grafo finito de superfícies e colagens, com uma árvore geradora do grafo subjacente. Cada aresta fora da árvore deve contribuir com um gerador estável. Comparar a apresentação resultante com o complexo CW quociente em grafos com ciclos independentes e em exemplos com três ou mais superfícies.


## Homologação

- [CI 50053470783](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50053470783) — sucesso.
- Verificador principal aprovado.
- Cinco testes automatizados aprovados.
- Dupla colagem de anéis: um gerador estável, posto da abelianização racional 2, classificação de toro e assinaturas reduzidas coincidentes com a apresentação CW.
- Colagem simples: nenhum gerador estável, posto 1 e assinaturas reduzidas coincidentes.

**Estado:** AH.7.384 homologada nos fixtures de uma e duas componentes circulares para dois espaços conexos.
