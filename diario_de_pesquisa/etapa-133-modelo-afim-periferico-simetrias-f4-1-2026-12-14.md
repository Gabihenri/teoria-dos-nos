# Etapa 133 — Modelo afim periférico das simetrias de 4₁ — 14/12/2026

## 1. Objetivo

Determinar a ação da simetria periódica de ordem dois nos quatro pontos fixos da inversão forte no toro periférico, usando uma base meridiano-longitude e os cálculos explícitos de Kang–Rubinstein.

A novidade em relação à Etapa 132 é que a fonte agora fornece a ação das simetrias nos ciclos periféricos, não apenas uma figura tridimensional.

## 2. Fonte e convenções de Kang–Rubinstein

E. Kang e J. H. Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, *Geometry & Topology Monographs* 7 (2004), §5, estudam a triangulação ideal de dois tetraedros do exterior de \(4_1\).

Os autores escolhem:
\[
[\mu]=(1,0),\qquad [\lambda]=(0,1),
\]
onde \(\mu\) é o meridiano e \(\lambda\) a longitude preferida. Nomeiam duas simetrias \(f,h\) e dão suas permutações nos vértices da triangulação e nos arcos da triangulação do toro periférico.

O cálculo explícito da seção 5 conclui:
\[
f_*[\mu]=-[\mu],\quad f_*[\lambda]=[\lambda],
\]
\[
h_*[\mu]=-[\mu],\quad h_*[\lambda]=-[\lambda].
\]
A relação de grupo é a do diedral \(D_4\), com \(f\) de ordem quatro e \(h\) de ordem dois; em particular, \(f^2\) é a simetria periódica de ordem dois que comuta com \(h\).

Fonte:
- E. Kang e J. H. Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, *Geometry & Topology Monographs* 7 (2004), §5, especialmente Figuras 6–9 e discussão da ação de \(f,h\) no toro periférico, pp. 253–255. https://arxiv.org/abs/math/0410541

## 3. Ação linear e ação afim

A ação na homologia não determina sozinha a ação pontual no toro. Para obter os quatro pontos fixos, é necessário considerar a ação afim no recobrimento universal:
\[
T^2=\mathbb R^2/\mathbb Z^2,
\qquad (x,y)=(\text{coordenada meridiana},\text{coordenada longitudinal}).
\]

Uma isometria euclidiana do toro com ação linear \(A\) tem a forma
\[
F(z)=Az+t,\qquad t\in\mathbb R^2/\mathbb Z^2.
\]
A matriz linear de \(f\), na base \((\mu,\lambda)\), é
\[
A_f=\begin{pmatrix}-1&0\\0&1\end{pmatrix}.
\]
A matriz linear de \(h\) é
\[
A_h=-I.
\]

Como \(f\) tem ordem quatro, \(f^2\) tem ordem dois. A parte linear de \(f^2\) é
\[
A_f^2=I.
\]
A simetria \(f^2\) não é a identidade: é o elemento periódico não trivial do grupo de simetrias. Portanto, no toro plano ela é uma translação não trivial de ordem dois.

Escrevendo \(f(z)=A_fz+t\), temos
\[
f^2(z)=z+(A_f+I)t.
\]
Como
\[
A_f+I=\begin{pmatrix}0&0\\0&2\end{pmatrix},
\]
o vetor de translação de \(f^2\) tem componente meridiana nula. Por ser uma translação não trivial de ordem dois, a componente longitudinal é \(1/2\) módulo \(\mathbb Z\). Logo:
\[
\boxed{f^2(x,y)=(x,y+\tfrac12).}
\]
A conclusão é independente da parte translacional de \(f\): ela depende apenas da matriz linear indicada e de \(f^2\) ser não trivial.

## 4. Os quatro pontos fixos da inversão

A ação linear de \(h\) é \(-I\). Como \(h\) é uma involução com quatro pontos fixos na fronteira do exterior, sua ação afim pode ser escrita
\[
h(x,y)=(-x,-y)+c
\]
para algum \(c\in T^2\).

A equação de ponto fixo é
\[
2(x,y)=c\pmod{\mathbb Z^2}.
\]
Ela tem exatamente quatro soluções, formando um torsor para
\[
T^2[2]=\{(0,0),(\tfrac12,0),(0,\tfrac12),(\tfrac12,\tfrac12)\}.
\]

Escolhendo qualquer um dos quatro pontos fixos como origem afim, podemos rotular o conjunto por:
\[
e_{00},\ e_{10},\ e_{01},\ e_{11},
\]
com coordenadas relativas
\[
(0,0),\quad(\tfrac12,0),\quad(0,\tfrac12),\quad(\tfrac12,\tfrac12).
\]
Essa é uma rotulagem abstrata no torsor de pontos fixos, não uma identificação com os nomes de extremidades do diagrama kht++.

## 5. Permutação exata induzida pela simetria periódica

A translação \(f^2(x,y)=(x,y+\frac12)\) atua nos quatro pontos fixos por:
\[
e_{00}\leftrightarrow e_{01},\qquad
e_{10}\leftrightarrow e_{11}.
\]
Portanto, na rotulagem adaptada à base meridiano-longitude:
\[
\boxed{f^2=(e_{00}\ e_{01})(e_{10}\ e_{11}).}
\]

O resultado identifica a direção dos pares: os pontos trocados diferem por meia longitude e têm a mesma coordenada meridiana. Os dois pares são as duas classes da coordenada meridiana \(x\pmod{1/2}\).

Isso refina a conclusão da Etapa 131, que só determinava o tipo abstrato de dupla transposição. Agora o emparelhamento está identificado relativamente à base periférica escolhida por Kang–Rubinstein.

## 6. O que ainda não foi identificado

A rotulagem \(e_{ij}\) é intrínseca ao modelo afim após escolher uma origem entre os quatro pontos fixos. Ainda não é a rotulagem visual dos quatro extremos na bola quociente.

Para passar ao tangle, é necessário:
1. escolher uma das duas inversões fortes \(h\);
2. especificar o levantamento de \(h\) na triangulação ideal;
3. identificar os quatro pontos fixos no toro com os quatro extremos na esfera de fronteira da bola quociente;
4. identificar a base meridiano-longitude com os dois arcos parametrizadores usados na definição de \(S^2_{4,*}\).

A fonte de Kang–Rubinstein nomeia arcos da triangulação do toro e calcula suas classes periféricas, mas não os identifica com os quatro extremos de KWZ24 nem com a apresentação de Morse kht++ auditada nas etapas anteriores.

Assim, a permutação exata foi calculada no toro periférico, mas não se pode ainda afirmar que, por exemplo, “extremo superior esquerdo troca com inferior esquerdo” no desenho do tangle. Essa tradução depende do mapa de fronteira marcado que permanece ausente.

## 7. Consequência para os arcos fixos

A translação \(f^2\) não fixa nenhum ponto do toro periférico e troca os quatro pontos fixos de \(h\) em dois pares. No conjunto de pontos, a informação obtida é:
- cada par tem coordenada meridiana igual;
- os elementos de cada par diferem por meia longitude;
- a simetria é livre na fronteira.

A qualificação “preserva cada arco fixo ou permuta os dois arcos” não decorre apenas da permutação dos extremos: para isso é necessário saber como os extremos estão emparelhados pelos dois arcos fixos de \(h\). A fonte atual não fornece essa identificação com a marcação do tangle.

## 8. Resultado e classificação

- **Fato publicado:** Kang–Rubinstein fornecem as ações de \(f,h\) em meridiano e longitude e suas permutações na triangulação periférica.
- **Dedução:** \(f^2\) tem parte linear identidade e é a translação longitudinal não trivial de ordem dois.
- **Resultado explícito:** nos quatro pontos fixos de \(h\), \(f^2\) age como \((e_{00}\ e_{01})(e_{10}\ e_{11})\), em coordenadas adaptadas à base meridiano-longitude.
- **Refinamento da Etapa 131:** a dupla transposição não é apenas abstrata; seus pares são separados por meia longitude e preservam a coordenada meridiana.
- **Não determinado:** quais extremos do desenho de \(T_{4_1}\) são \(e_{00},e_{10},e_{01},e_{11}\).
- **Não determinado:** se \(f^2\) preserva os dois arcos fixos individualmente ou os permuta.
- **Não determinado:** qual extremo é o puncture especial \(*\) de KWZ.
- **Sem alegação de originalidade ou prioridade.**

## 9. Próximo passo

A Etapa 134 deve cruzar a rotulagem periférica de Kang–Rubinstein com a triangulação de dois tetraedros e a descrição da involução forte escolhida. O alvo é determinar o emparelhamento dos quatro pontos fixos pelos dois arcos fixos e construir o mapa de fronteira para o tangle quociente. Só depois será legítimo converter a dupla transposição em nomes de endpoints do diagrama kht++ ou em posição de puncture de KWZ.

## 10. Referências

- E. Kang e J. H. Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, *Geometry & Topology Monographs* 7 (2004), §5, Figuras 6–9, pp. 253–255. https://arxiv.org/abs/math/0410541
- M. Snape, *Homological Invariants of Strongly Invertible Knots*, University of Glasgow, 2018, §1.1.3 e §1.2.1. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- A. Kotelskiy, L. Watson e C. Zibrowius, “Thin Links and Conway Spheres”, *Compositio Mathematica* 160 (2024), §7.6. https://doi.org/10.1112/S0010437X24007152
- Diário de pesquisa, Etapas 126–132.
