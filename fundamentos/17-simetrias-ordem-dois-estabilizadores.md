# Simetrias de ordem dois e obstruções decoradas em estabilizadores

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** critérios necessários demonstrados; existência geométrica de exemplos com estabilizador não trivial permanece em aberto neste estudo.

## 1. O problema

Seja \(T\) um tangle de Conway apontado e
\[
G=\operatorname{Mod}(S^2_{4,*})\cong PSL(2,\mathbb Z).
\]
Suponha que um invariante natural \(\mathcal I(T)\) forneça exatamente duas inclinações distintas \(x,y\in\mathbb QP^1\), mas que as componentes correspondentes não possam ser distinguidas por tipo, comprimento ou graduação. Um estabilizador pode, em princípio, preservar cada inclinação ou permutá-las.

A ação sobre o conjunto não ordenado \(\{x,y\}\) define um homomorfismo
\[
\rho:\operatorname{Stab}_G(T)\longrightarrow S_2.
\]
O núcleo fixa \(x\) e \(y\) individualmente. Como o estabilizador de dois pontos racionais distintos em \(PSL(2,\mathbb Z)\) tem interseção trivial,
\[
\ker\rho=\{1\}.
\]
Logo \(\rho\) é injetivo e
\[
\operatorname{Stab}_G(T)\cong\{1\}
\quad\text{ou}\quad
\mathbb Z/2.
\]
Isto é apenas uma possibilidade algébrica: o caso \(\mathbb Z/2\) exige uma transformação que realmente permute as inclinações e preserve o tangle.

## 2. Condição aritmética para a troca

Se existir \(g\in PSL(2,\mathbb Z)\) que troca \(x\) e \(y\), então \(g^2\) fixa ambos. Pelo lema de dois pontos, \(g^2=1\). Portanto \(g\) deve ser uma involução não trivial de \(PSL(2,\mathbb Z)\).

Todo elemento de ordem dois em \(PSL(2,\mathbb Z)\) é conjugado à classe de
\[
S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad S(z)=-1/z.
\]
Assim, uma condição necessária para a troca é que o par não ordenado \(\{x,y\}\) seja da forma
\[
\{h(x_0),h(Sx_0)\}
\]
para algum \(h\in PSL(2,\mathbb Z)\) e \(x_0\in\mathbb QP^1\). Em particular, não se pode escolher arbitrariamente duas inclinações e presumir que exista uma involução modular que as troque.

Exemplo algébrico:
\[
S(0)=\infty,\qquad S(\infty)=0.
\]
Isso mostra que o par \(\{0,\infty\}\) admite uma simetria modular de ordem dois. Não mostra que exista um tangle cujo invariante completo seja preservado por essa simetria.

## 3. Obstrução pelas decorações

As componentes do invariante de multicurvas não são descritas somente pela inclinação. Devem ser preservados, conforme a teoria e as convenções adotadas:
- tipo de componente;
- comprimento;
- graduação homológica e quântica;
- sistema local e sua classe de isomorfismo;
- estrutura de imersão e dados de orientação pertinentes.

Se as duas componentes tiverem assinaturas diferentes em qualquer dado preservado pela ação, a troca é impossível e o estabilizador é trivial.

Mesmo que as assinaturas coincidam, isso apenas remove uma obstrução. Ainda é necessário verificar que a involução leva cada componente decorada à outra, e que a classe de tangle é de fato estabilizada. Igualdade do invariante é condição necessária para estabilização, mas não deve ser tratada automaticamente como suficiente sem um teorema de completude para o invariante na categoria considerada.

## 4. Critério refinado

Seja \(D(\mathcal I(T))\) o conjunto finito das componentes de inclinações consideradas, com todas as decorações preservadas pela ação. A ação do estabilizador sobre esse conjunto decorado dá
\[
\operatorname{Stab}_G(T)\longrightarrow
\operatorname{Aut}(D(\mathcal I(T))).
\]

No caso de exatamente duas inclinações distintas:
1. se as componentes forem individualmente distinguíveis, o estabilizador é trivial;
2. se puderem ser permutadas, o estabilizador injeta em \(S_2\);
3. se o caso não trivial ocorrer, o gerador deve ser uma involução modular que troca as inclinações e também preserva todas as decorações.

Portanto, a existência do caso de ordem dois requer simultaneamente:
\[
\text{simetria aritmética}
+\text{compatibilidade das decorações}
+\text{estabilização geométrica do tangle}.
\]

## 5. Consequência para o grupo puro

O grupo puro das quatro extremidades é um subgrupo do grupo apontado \(G\). O critério anterior é aplicado primeiro no grupo maior. Se o estabilizador apontado for trivial, o estabilizador puro também será trivial.

Se o estabilizador apontado for \(\mathbb Z/2\), o estabilizador puro pode ser trivial ou \(\mathbb Z/2\), dependendo de a involução induzir ou não uma permutação não trivial das extremidades. Essa verificação é separada e não pode ser omitida.

## 6. Programa de verificação para um candidato

Para um tangle candidato com duas inclinações:
1. calcular as inclinações \(x,y\);
2. resolver a condição modular para uma involução que troque \(x,y\);
3. comparar tipo, comprimento, graduações e sistemas locais;
4. verificar se a ação troca as componentes decoradas;
5. verificar a ação induzida nas quatro extremidades;
6. somente então investigar se a simetria do invariante é realizada por uma isotopia do tangle.

O par \(\{0,\infty\}\) é um primeiro teste aritmético, não um exemplo topológico já construído.

## 7. Referências e limites

- A. Kotelskiy, T. Lidman, A. H. Moore, L. Watson e C. Zibrowius, “Cosmetic operations and Khovanov multicurves”, *Mathematische Annalen* 389 (2024), 2903–2930. DOI: https://doi.org/10.1007/s00208-023-02697-5. Teorema 2.5 e construção/naturalidade das multicurvas.
- A classificação de elementos de ordem finita em \(PSL(2,\mathbb Z)\) decorre da apresentação \(PSL(2,\mathbb Z)\cong C_2*C_3\); os elementos de ordem dois são conjugados a \(S\).

**Não demonstrado aqui:** a existência de um tangle não racional cujo estabilizador apontado seja exatamente \(\mathbb Z/2\). A simetria algébrica de um par de inclinações não constrói tal tangle.
