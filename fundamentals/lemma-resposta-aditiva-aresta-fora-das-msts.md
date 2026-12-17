# Lema de resposta aditiva para uma aresta ausente das árvores mínimas

## Definições

Seja \(G=(V,E,w)\) um grafo finito conexo com pesos positivos. Para uma árvore geradora \(T\), considere
\[
C_w(T)=\sum_{f\in T}w(f)
\]
e
\[
Q_w(T)=\sum_{\{u,v\}\in E\setminus T}
\left(w(\{u,v\})+d_{T,w}(u,v)\right),
\]
em que \(d_{T,w}(u,v)\) é o comprimento ponderado do caminho único em \(T\).

Denote por \(\mathcal M(w)\) a família completa das árvores geradoras que minimizam \(C_w\). Para uma aresta \(e\) e um incremento \(\delta\), seja \(w_\delta\) o peso obtido substituindo \(w(e)\) por \(w(e)+\delta\).

## Enunciado

Suponha que, para um conjunto \(D\) de incrementos admissíveis, valham simultaneamente:
1. \(\mathcal M(w_\delta)=\mathcal M(w)\) para todo \(\delta\in D\);
2. \(e\notin T\) para toda \(T\in\mathcal M(w)\).

Então, para todo \(\delta\in D\) e toda \(T\in\mathcal M(w)\),
\[
Q_{w_\delta}(T)=Q_w(T)+\delta.
\]
Consequentemente,
\[
\min_{T\in\mathcal M(w_\delta)}Q_{w_\delta}(T)
=
\min_{T\in\mathcal M(w)}Q_w(T)+\delta,
\]
e o conjunto de minimizadores secundários permanece exatamente o mesmo. Em particular, a multiplicidade do mínimo secundário não muda.

## Demonstração

Fixe \(T\in\mathcal M(w)\). Pela hipótese 2, \(e\notin T\), logo \(e\) é uma das arestas somadas no índice \(E\setminus T\) da definição de \(Q\). Seu termo explícito \(w(e)\) é substituído por \(w(e)+\delta\).

Como \(e\notin T\), nenhum peso de aresta do caminho de \(T\) entre os extremos de qualquer corda é alterado. Portanto, todos os comprimentos \(d_{T,w}(u,v)\) permanecem iguais. Os pesos explícitos das demais cordas também permanecem iguais. Assim, apenas o termo explícito correspondente a \(e\) muda, exatamente por \(\delta\), e
\[
Q_{w_\delta}(T)=Q_w(T)+\delta.
\]

Pela hipótese 1, a família sobre a qual se minimiza o escore secundário é a mesma antes e depois da perturbação. Somar a mesma constante \(\delta\) a todos os valores preserva a ordem, o conjunto de minimizadores e sua cardinalidade; o mínimo é deslocado por \(\delta\). \(\square\)

## Observação sobre a hipótese de estabilidade da família primária

A condição \(\mathcal M(w_\delta)=\mathcal M(w)\) é essencial para a conclusão sobre o mínimo secundário global. A ausência de \(e\) em todas as árvores mínimas apenas no caso-base não basta: uma perturbação suficientemente grande pode fazer \(e\) entrar em uma árvore mínima ou alterar a família de árvores mínimas.

## Relação com o coeficiente de sensibilidade

Na enumeração por árvores, o coeficiente da perturbação de \(e\) no escore secundário é:
- \(1\), se \(e\notin T\), pois \(e\) aparece como corda e apenas seu peso explícito é alterado;
- o número de caminhos fundamentais que usam \(e\), se \(e\in T\).

O lema trata do primeiro caso, combinado com a estabilidade da família primária.

## Limites

Este é um resultado sobre árvores geradoras e um funcional em um grafo ponderado auxiliar. Não é um resultado sobre equivalência de nós ou enlaces e não constitui, por si só, um invariante topológico.
