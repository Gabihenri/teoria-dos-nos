# Lema da sensibilidade por contagens brutas de fronteira

## Enunciado

Seja (G=(V,E)) um grafo e (T) uma árvore geradora. Sejam (e,f\in T) arestas distintas, e suponha que (T-\{e,f\}) tenha componentes (U,W,B) com:
- (e) ligando (U) a (B);
- (f) ligando (U) a (W).

Seja (g\notin T) uma aresta ligando (W) a (B), e (T'=T-f+g). Então (T') é árvore geradora e, para o número de acordes que cruzam o corte fundamental da aresta retida (e),
[
m_T(e)=|\delta_G(U\cup W)|-1,
\qquad
m_{T'}(e)=|\delta_G(U)|-1.
]
Consequentemente,
[
\boxed{m_T(e)-m_{T'}(e)=|E(W,B)|-|E(U,W)|,}
]
em que (E(X,Y)) denota as arestas de (G) com uma ponta em (X) e outra em (Y).

## Demonstração

A aresta (g) liga as duas componentes de (T-f), logo (T') é árvore geradora.

Em (T), remover (e) produz o corte fundamental ((U\cup W)|B). A única aresta de (T) que cruza esse corte é (e). Portanto o número de arestas não pertencentes a (T) que o cruzam é
[
m_T(e)=|\delta_G(U\cup W)|-1.
]
Em (T'), remover (e) produz o corte (U|(W\cup B)). Novamente, a única aresta de (T') que cruza esse corte é (e), de modo que
[
m_{T'}(e)=|\delta_G(U)|-1.
]
As duas fronteiras podem ser decompostas:
[
|\delta_G(U\cup W)|=|E(U,B)|+|E(W,B)|,
]
[
|\delta_G(U)|=|E(U,W)|+|E(U,B)|.
]
Subtraindo, os termos (E(U,B)) e as unidades correspondentes à aresta (e) cancelam, resultando em
[
m_T(e)-m_{T'}(e)=|E(W,B)|-|E(U,W)|.
]
(square)

## Critério exato de sinal

A variação é positiva, nula ou negativa conforme a fronteira (W|B) tenha, respectivamente, mais, o mesmo número ou menos arestas que a fronteira (U|W). O critério é determinístico uma vez dada a partição (U,W,B).

## Verificação na instância

A AH.476 verificou a identidade em 828.696 trocas conectadas da instância auxiliar, com 8.712 árvores geradoras. O histograma da variação foi simétrico e houve 55 pares distintos de contagens brutas de fronteira.

## Escopo

O lema é uma identidade de cortes fundamentais e trocas de aresta em árvores geradoras. Não é um invariante de nó ou enlace, nem uma afirmação probabilística ou de universalidade.
