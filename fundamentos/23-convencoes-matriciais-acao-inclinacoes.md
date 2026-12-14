# Convenções matriciais para a ação nas inclinações

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** convenção corrigida a partir da definição 2.4 da fonte primária.

## 1. A matriz da fonte já é a matriz linear no recobrimento

Kotelskiy–Lidman–Moore–Watson–Zibrowius escrevem
\[
A=\begin{pmatrix}q&r\\p&s\end{pmatrix},
\qquad qs-pr=1.
\]
A matriz atua nos vetores coluna do plano:
\[
\binom{x'}{y'}=A\binom{x}{y}.
\]
Para a inclinação \(u=y/x\), isso induz
\[
u'=\frac{y'}{x'}=\frac{p+su}{q+ru}.
\]
Em particular, a imagem da direção horizontal \((1,0)\) tem inclinação \(p/q\), como afirma a fonte.

**Correção explícita:** a matriz Möbius/linear usual é a própria matriz \(A\). A conversão anterior \(M=\left(\begin{smallmatrix}s&p\\r&q\end{smallmatrix}\right)\) estava errada e fica revogada.

## 2. O Dehn twist que fixa a inclinação zero

O elemento que fixa a direção horizontal e produz a transformação
\[
u\longmapsto\frac{u}{1+2u}
\]
é
\[
A=\begin{pmatrix}1&2\\0&1\end{pmatrix},
\qquad (x,y)\longmapsto(x+2y,y).
\]
Logo
\[
\frac1{2n}\longmapsto
\frac{1/(2n)}{1+1/n}
=\frac1{2(n+1)}.
\]
A ação linear no plano é uma cisalha horizontal. Ela preserva cada reta horizontal como conjunto, mas pode deslocar curvas que não estejam contidas numa reta horizontal.

## 3. O que isso permite — e o que não permite — concluir sobre a curva especial

A definição 2.4 define \(\mathbf{s}_{2n}(0)\) por um levantamento específico \(\widetilde{\mathbf{s}}_{2n}(0)\) na Figura 5(d). A transformação linear acima fornece a ação no recobrimento para o representante matricial escolhido.

Para concluir que a curva especial é ou não estabilizada, ainda é necessário:
1. interpretar precisamente o desenho do levantamento como uma curva imersa parametrizada ou como classe de homotopia regular;
2. aplicar a cisalha ao levantamento completo;
3. comparar a curva resultante com todos os levantamentos equivalentes por transformações de deck;
4. verificar orientação e dados de bigraduação no quociente.

O fato de a cisalha preservar as retas horizontais não prova que preserve uma curva imersa que percorra diferentes alturas. Tampouco a omissão da curva especial na observação da Figura 5 prova não-invariância.

## 4. Fonte primária

Kotelskiy, Lidman, Moore, Watson e Zibrowius, “Cosmetic operations and Khovanov multicurves”, Definição 2.4 e Figura 5. https://doi.org/10.1007/s00208-023-02697-5.
