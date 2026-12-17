# Lema — coeficiente de sensibilidade do funcional secundário por corte fundamental

## Definição

Seja (G=(V,E)) um grafo conexo com pesos positivos, (T\subseteq E) uma árvore geradora e
[
Q_w(T)=\sum_{f=uv\in E\setminus T}\bigl(w(f)+d_T^w(u,v)\bigr),
]
onde (d_T^w(u,v)) é o comprimento do caminho único em (T) entre (u) e (v).

Fixe uma aresta (e\in E) e perturbe seu peso para (w_\delta(e)=w(e)+\delta), mantendo os demais pesos.

## Enunciado

Enquanto a árvore (T) é mantida fixa, o coeficiente de (delta) em (Q_{w_\delta}(T)) é
[
m_T(e)=
\begin{cases}
1, & e\notin T,\\[2mm]
|\{f\in E\setminus T: f\text{ cruza o corte de }T-e\}|, & e\in T.
\end{cases}
]

Aqui, um acorde cruza o corte quando suas extremidades pertencem às duas componentes distintas de (T-e).

## Demonstração

**Caso 1: (e\notin T).** A aresta (e) é um acorde. Seu peso aparece uma vez como termo (w_\delta(e)) na soma. Como (T) permanece fixa e nenhum caminho de árvore utiliza (e), nenhum outro termo muda. Portanto, o coeficiente é 1.

**Caso 2: (e\in T).** A aresta (e) não aparece como acorde na soma. Ao removê-la de (T), obtêm-se duas componentes. Para cada acorde (f=uv\notin T), o caminho fundamental de (u) a (v) contém (e) se, e somente se, (u) e (v) estão em componentes diferentes. Cada um desses caminhos contribui exatamente uma cópia de (delta) ao comprimento (d_T^{w_\delta}(u,v)). A soma dos coeficientes é, portanto, o número de acordes que cruzam o corte fundamental.

Isso conclui a demonstração.

## Consequências

1. O coeficiente é sempre um inteiro positivo.
2. Para uma aresta fora da árvore, o coeficiente é invariavelmente 1.
3. Para uma aresta da árvore, a sensibilidade mede a cardinalidade da fronteira de acordes do corte fundamental.
4. A função (Q_{w_\delta}(T)) é afim em (delta) enquanto a árvore fixa é considerada.

## Limites

O lema é uma identidade combinatória do funcional definido acima. Não é um invariante de nós ou enlaces e não permite inferir equivalência topológica.
