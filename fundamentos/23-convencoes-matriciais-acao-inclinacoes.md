# Convenções matriciais para a ação nas inclinações

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** auditoria de convenções; compatibilização necessária para os cálculos de Dehn twist.

## 1. Convenção da fonte primária

Na Definição 2.4 de Kotelskiy–Lidman–Moore–Watson–Zibrowius, a matriz é escrita
\[
A_{\rm KWZ}=\begin{pmatrix}q&r\\p&s\end{pmatrix},
\qquad qs-pr=1,
\]
e envia a inclinação zero para \(p/q\).

Se a inclinação \(x\) é representada pelo vetor \((1,x)^T\), a ação induzida é
\[
x\longmapsto \frac{p+s x}{q+r x}.
\]

## 2. Conversão para a convenção Möbius usual

Na convenção usual
\[
M=\begin{pmatrix}a&b\\c&d\end{pmatrix},
\qquad
M\cdot x=\frac{ax+b}{cx+d},
\]
a matriz correspondente é
\[
M_{\rm std}=
\begin{pmatrix}s&p\\r&q\end{pmatrix}.
\]
Ela tem determinante \(sq-pr=1\), e produz exatamente
\[
M_{\rm std}\cdot x=\frac{s x+p}{r x+q}.
\]

Assim, a matriz de fonte e a matriz Möbius usual não devem ser identificadas entrada a entrada: estão relacionadas por
\[
M_{\rm std}=
\begin{pmatrix}0&1\\1&0\end{pmatrix}
A_{\rm KWZ}^{\,T}
\begin{pmatrix}0&1\\1&0\end{pmatrix}
\]
ou, de modo mais simples e sem ambiguidade, pela fórmula explícita acima.

## 3. Gerador que fixa a inclinação zero

Na notação da fonte, tome
\[
A_{\rm KWZ}=
\begin{pmatrix}1&2\\0&1\end{pmatrix}.
\]
A ação correspondente é
\[
x\longmapsto\frac{x}{1+2x}.
\]
Na convenção Möbius usual, o mesmo elemento é representado por
\[
M_{\rm std}=
\begin{pmatrix}1&0\\2&1\end{pmatrix}.
\]
Portanto
\[
\frac1{2n}\longmapsto
\frac{1/(2n)}{1+1/n}
=\frac1{2(n+1)}.
\]

Isso confirma a fórmula usada no Fundamento XXII, mas explicita a mudança de convenção entre a notação matricial do artigo e a notação Möbius usual.

## 4. Consequência metodológica para a curva especial

A definição da fonte estabelece \(\mathbf s_{2n}(p/q)\) como imagem de \(\mathbf s_{2n}(0)\) por uma matriz que envia a inclinação zero a \(p/q\). Para calcular o estabilizador de \(\mathbf s_{2n}(0)\), é necessário usar a ação efetiva dessa mesma convenção sobre a curva levantada, não aplicar a matriz Möbius usual diretamente aos rótulos da figura.

O estabilizador da inclinação zero é parabólico, mas isso não determina o estabilizador da curva imersa especial. A curva pode ser movida dentro da classe de mesma inclinação; o comprimento e a bigraduação também precisam ser preservados.

## 5. Fonte

Kotelskiy, Lidman, Moore, Watson e Zibrowius, “Cosmetic operations and Khovanov multicurves”, Definição 2.4 e Figura 5. https://doi.org/10.1007/s00208-023-02697-5.
