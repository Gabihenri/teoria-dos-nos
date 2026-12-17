# Lema — atualização do corte fundamental sob troca de base

## Hipóteses

Seja (G=(V,E)) um grafo conexo, (T) uma árvore geradora e (e\in T). As componentes de (T-e) são (A) e (B). Seja (f\in T\setminus\{e\}) uma aresta contida em (A), e suponha que (A-f) tenha componentes (U) e (W).

Escolha uma aresta (g\in E\setminus T) com uma extremidade em (W) e outra em (B). Defina
[
T'=T-\{f\}\cup\{g\}.
]
Então (T') é uma árvore geradora que ainda contém (e).

## Enunciado

As componentes de (T'-e) são exatamente
[
U\quad\text{e}\quad W\cup B.
]

Em particular, a troca de base substitui o corte fundamental (A\mid B) pelo corte (U\mid(V\setminus U)).

## Demonstração

Como (T-e) tem componentes (A) e (B), e (f\in A), remover (f) divide (A) em (U) e (W). Assim, (T-f) tem exatamente duas componentes: (U) e (W\cup B). A aresta (g), por hipótese, liga (W) a (B), portanto liga as duas componentes de (T-f). Logo (T'=T-f+g) é conexa e tem (|V|-1) arestas, sendo uma árvore.

Removendo (e) de (T'), a aresta (g) continua conectando (W) a (B), enquanto (e) separa (B) de (A). O conjunto (U) permanece separado, pois sua única ligação com (W\cup B) na árvore (T) era (f), removida na troca. Portanto, as componentes são (U) e (W\cup B).

## Corolário — atualização da inclinação

Considere o funcional secundário
[
Q_w(T)=\sum_{h=xy\in E\setminus T}\bigl(w(h)+d_T^w(x,y)\bigr).
]
Se (m_T(e)) é o coeficiente da perturbação do peso de (e), o lema do corte fundamental dá
[
m_T(e)=|\partial_G(A)\setminus T|,
\qquad
m_{T'}(e)=|\partial_G(U)\setminus T'|.
]

A aresta (g) conta uma vez em (m_T(e)), mas não em (m_{T'}(e)); a aresta (f) não conta em (m_T(e)), mas conta uma vez em (m_{T'}(e)). Essas contribuições se cancelam. Portanto,
[
m_{T'}(e)-m_T(e)
=
\left|\{h\in E\setminus(T\cup\{g\}):h\text{ cruza }U\mid(V\setminus U)\}\right|
-
\left|\{h\in E\setminus(T\cup\{g\}):h\text{ cruza }A\mid B\}\right|.
]

A variação da inclinação pode, assim, ser calculada comparando apenas as fronteiras dos dois cortes, sem reconstruir os caminhos fundamentais de todos os acordes.

## Limites

As hipóteses sobre a posição de (g) são essenciais para a atualização de corte enunciada. O lema trata de árvores geradoras e do funcional secundário no grafo auxiliar; não é um invariante de nós ou enlaces.
