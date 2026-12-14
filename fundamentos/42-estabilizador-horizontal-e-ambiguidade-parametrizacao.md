# Estabilizador horizontal e ambiguidade na parametrização das curvas

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** dedução algébrica demonstrada; invariância das curvas especiais sob o estabilizador continua não estabelecida.

## 1. Matrizes que representam a mesma inclinação

Na Definição 2.4 de *Cosmetic operations and Khovanov multicurves*, uma curva de inclinação \(p/q\) é obtida pela ação de uma matriz
\[
M=\begin{pmatrix}q&r\\p&s\end{pmatrix}\in SL(2,\mathbb Z),
\qquad qs-pr=1.
\]
A matriz envia a direção horizontal à direção de inclinação \(p/q\).

Fixe uma matriz \(M\) com primeira coluna \((q,p)^T\). Toda outra matriz \(M'\in SL(2,\mathbb Z)\) com a mesma primeira coluna tem a forma
\[
M'=M T_k,\qquad
T_k=\begin{pmatrix}1&k\\0&1\end{pmatrix},
\quad k\in\mathbb Z.
\]
De fato, \(M^{-1}M'\) tem primeira coluna \((1,0)^T\), e determinante um; portanto é \(T_k\).

Logo, a fibra da aplicação “matriz \(\mapsto\) inclinação da imagem da horizontal” é um coset do estabilizador parabólico
\[
\operatorname{Stab}(0)=\left\{T_k:k\in\mathbb Z\right\}.
\]

## 2. Condição de independência da escolha

Se \(c\) é uma curva inicial, as imagens \(M(c)\) e \(M'(c)\) coincidem até isotopia precisamente quando \(T_k(c)\) é isotópica a \(c\) para os \(k\) relevantes. Assim, para que a notação “curva de inclinação \(p/q\)” defina um objeto independente da escolha de \(M\), é suficiente que a curva inicial seja invariante sob todo o estabilizador horizontal.

A legenda da Figura 5 afirma expressamente que \(\mathbf r_n(0)\) é invariante sob o Dehn twist que envolve os dois punctures inferiores. A legenda não faz a mesma afirmação para \(\mathbf s_{2n}(0)\). Isso não prova que a curva especial não seja invariante; significa que a independência da escolha da matriz não pode ser presumida a partir dessa legenda.

## 3. Nossa matriz

A matriz em estudo é
\[
D=T_2=\begin{pmatrix}1&2\\0&1\end{pmatrix}.
\]
Ela pertence ao estabilizador horizontal. Portanto, a pergunta “\(D\) estabiliza \(\mathbf s_{2n}(0)\)?” é exatamente um teste da ambiguidade residual na escolha da matriz que representa a inclinação zero.

## 4. Consequência para a definição de \(\mathbf s_{2n}(p/q)\)

É necessário distinguir:
- a definição de uma imagem \(M(\mathbf s_{2n}(0))\) para uma matriz \(M\) escolhida;
- a definição de uma classe independente da escolha de \(M\).

A primeira sempre faz sentido. A segunda requer invariância da curva especial sob o estabilizador horizontal. Não devemos tratar essas duas afirmações como equivalentes.

Se a invariância falhar, a parametrização especial por inclinação isolada precisará ser entendida como dependente de uma escolha de representante, ou o artigo terá de fornecer uma convenção adicional que selecione uma matriz para cada inclinação.

## 5. Separação da questão graduada

Mesmo que \(D(\mathbf s_{2n}(0))\) seja isotópica a \(\mathbf s_{2n}(0)\), resta comparar a bigraduação nos geradores correspondentes dos arcos parametrizadores. A questão não graduada e o deslocamento global continuam sendo problemas distintos.

## 6. Fonte primária

Kotelskiy, A.; Lidman, T.; Moore, A. H.; Watson, L.; Zibrowius, C. “Cosmetic operations and Khovanov multicurves”. *Mathematische Annalen* 389 (2024), Seção 2.3, Figura 5, Definição 2.4 e Teorema 2.5. DOI: https://doi.org/10.1007/s00208-023-02697-5.
