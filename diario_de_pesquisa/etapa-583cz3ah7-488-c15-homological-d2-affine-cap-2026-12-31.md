# Etapa 583-CZ.3-AH.7.488-C15 — diferencial homológica induzida pela classe afim

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7488_c15_homological_d2_affine_cap.py\`

## 1. Fórmula da diferencial

Na sequência espectral homológica de Lyndon–Hochschild–Serre/Cartan–Leray para a extensão cristalográfica, a fórmula candidata para a diferencial
\[
d_2:E^2_{2,1}=H_2(C_2;L)\longrightarrow
E^2_{0,2}=H_0(C_2;\Lambda^2L)
\]
é o cap-produto com a classe de extensão \(e=[a]\in H^2(C_2;L)\), seguido do produto exterior \(L\otimes L\to\Lambda^2L\). Na representação por vetores, a fórmula é
\[
\boxed{d_2([u])=[a\wedge u]}.
\]
Aqui \(u\in\ker(I+H)\). A fórmula é bem definida no quociente: se \(u\) muda por \((H-I)v\), então
\[
a\wedge(H-I)v=(\Lambda^2H-I)(a\wedge v)=-(I-\Lambda^2H)(a\wedge v)
\]
porque \(Ha=a\). Além disso, \(Hu=-u\), de modo que \(a\wedge u\) representa uma classe de ordem no máximo dois nos coinvariantes.

## 2. Matrizes integrais

Na base ordenada \((e_{12},e_{13},e_{14},e_{23},e_{24},e_{34})\), usando as bases integrais \(K_i\) de AH.486, as matrizes de \(d_2\) são:
\[
B_1=\begin{pmatrix}
0&0\\-1&0\\0&0\\0&-1\\0&0\\0&-3
\end{pmatrix},\quad
B_2=\begin{pmatrix}
-2&0\\0&0\\0&0\\-3&0\\0&-1\\0&0
\end{pmatrix},\quad
B_3=\begin{pmatrix}
-1&0\\0&0\\0&0\\0&1\\-3&-2\\0&0
\end{pmatrix}.
\]
A verificação integral confirma que \(B_iQ_i\) pertence à imagem de \(I-\Lambda^2H_i\): explicitamente, \(B_iQ_i=-(I-\Lambda^2H_i)X_i\), onde a coluna \(j\) de \(X_i\) é \(a_i\wedge e_j\). Assim, o mapa desce ao grupo \(E^2_{2,1}\).

## 3. Cokernels

Ao adicionar as colunas de \(B_i\) à matriz de relações \(I-\Lambda^2H_i\), as formas normais de Smith do quociente são:
\[
E^3_{0,2}=\operatorname{coker}(d_2)\cong
\begin{cases}
\mathbb Z^2\oplus(\mathbb Z/2)^2,&M1,\\
\mathbb Z^2\oplus\mathbb Z/2,&M2,\\
\mathbb Z^2\oplus\mathbb Z/2,&M3.
\end{cases}
\]
Em M1, \(d_2\) elimina dois dos quatro fatores de ordem dois de \(E^2_{0,2}\); em M2/M3, elimina um dos dois fatores.

## 4. Limite espectral

Este é o termo \(E^3_{0,2}\), após a diferencial \(d_2\). Uma diferencial posterior ainda pode atingir esse termo: especificamente, \(d_3:E^3_{3,0}\to E^3_{0,2}\). Portanto, o cokernel calculado é apenas \(E^3_{0,2}\), e não se declara ainda que ele sobreviva até \(E^\infty\). Mesmo depois de estabilizado, será apenas um quociente associado à filtração de \(H_2(M_i;\mathbb Z)\), não o grupo total. Os termos \(E^\infty_{1,1}\) e \(E^\infty_{2,0}\), bem como possíveis extensões, precisam ser incorporados para reconstruir \(H_2\).

**Demonstrado:** fórmula de \(d_2\) via cap com a classe afim, boa definição integral, matrizes e cokernels.

**Em aberto:** completar a página \(E^\infty\) em grau total dois e resolver as extensões para obter \(H_2(M_i;\mathbb Z)\).
