# Independência multiplicativa de unidades no subcampo real de \(\mathbb Q(\zeta_7)\)

## 1. Objetivo e resultado

No capítulo 24 foram definidas
\[
\alpha=\zeta_7+\zeta_7^{-1},\qquad
\beta=\zeta_7^2+\zeta_7^{-2}=\alpha^2-2.
\]
Ambas são unidades de norma 1 no corpo real cúbico \(K^+=\mathbb Q(\zeta_7+\zeta_7^{-1})\).

Neste capítulo demonstramos que \(\alpha,\beta\) são multiplicativamente independentes. Como o posto do grupo de unidades de \(K^+\) é 2, isso implica que o subgrupo que elas geram tem índice finito. Não concluímos que o índice seja 1.

## 2. Embeddings reais

As três imersões reais são dadas por
\[
\sigma_j(\zeta_7+\zeta_7^{-1})
=2\cos(2\pi j/7),\quad j=1,2,3.
\]
Escrevendo \(a_j=|\sigma_j(\alpha)|\), temos
\[
a_1=2\cos(2\pi/7),\quad
a_2=-2\cos(4\pi/7),\quad
a_3=-2\cos(6\pi/7),
\]
todos positivos. Como \(\beta=\sigma_2(\alpha)\), suas imagens absolutas são
\[
(|\sigma_1(\beta)|,|\sigma_2(\beta)|,|\sigma_3(\beta)|)
=(a_2,a_3,a_1).
\]

As raízes \(a_1,a_2,a_3\) são isoladas por intervalos racionais:
\[
1.2469<a_1<1.2470,\quad
0.4450<a_2<0.4451,\quad
1.8019<a_3<1.8020.
\]
A verificação é algébrica: \(a_1\) é a raiz positiva de
\(f(x)=x^3+x^2-2x-1\), enquanto \(a_2,a_3\) são raízes positivas de
\(g(x)=-x^3+x^2+2x-1\). Os sinais opostos de cada polinômio nos extremos e a localização em intervalos disjuntos certificam as três raízes.

## 3. Mapa logarítmico e determinante

O mapa de Dirichlet é
\[
\Lambda(u)=
(\log|\sigma_1(u)|,\log|\sigma_2(u)|,\log|\sigma_3(u)|).
\]
As colunas correspondentes a \(\alpha,\beta\), restringindo às duas primeiras coordenadas, formam
\[
M=
\begin{pmatrix}
\log a_1&\log a_2\\
\log a_2&\log a_3
\end{pmatrix}.
\]
Logo
\[
D=\det M=\log(a_1)\log(a_3)-(\log(a_2))^2.
\]
A independência multiplicativa de \(\alpha,\beta\) decorre de \(D\ne0\): uma relação \(\alpha^m\beta^n=\pm1\) produziria uma relação inteira entre as colunas de \(M\), impossível se elas forem linearmente independentes.

## 4. Certificado rigoroso de sinal

Não usamos apenas aproximações de ponto flutuante. O programa simulacoes/certificado_independencia_unidades.py produz um intervalo racional para \(D\).

Para um racional positivo \(x\), escrevemos \(x=2^k y\), \(1\le y<2\), e usamos
\[
\log y=2\operatorname{artanh}\!\left(\frac{y-1}{y+1}\right)
=2\sum_{j=0}^{N-1}\frac{z^{2j+1}}{2j+1}+R_N,
\]
com \(z=(y-1)/(y+1)\in[0,1/3)\) e
\[
0<R_N<
\frac{2z^{2N+1}}{(2N+1)(1-z^2)}.
\]
A mesma série fornece um intervalo racional para \(\log2\). Como o logaritmo é crescente, os intervalos racionais que isolam \(a_i\) dão limites inferiores e superiores para cada \(\log a_i\). A aritmética de intervalos, toda em fractions.Fraction, então limita \(D\).

O teste exige que o limite superior de \(D\) seja estritamente negativo. Isso certifica \(D\ne0\), sem depender de arredondamento decimal.

## 5. Consequência para o grupo de unidades

Pelo teorema de Dirichlet,
\[
\mathcal O_{K^+}^{\times}\cong\{\pm1\}\times\mathbb Z^2.
\]
Como \(\Lambda(\alpha)\) e \(\Lambda(\beta)\) são linearmente independentes, \(\langle-1,\alpha,\beta\rangle\) tem posto 2 e índice finito em \(\mathcal O_{K^+}^{\times}\).

A conclusão correta é:
\[
\boxed{[\mathcal O_{K^+}^{\times}:\langle-1,\alpha,\beta\rangle]<\infty.}
\]
O valor desse índice não é determinado aqui. Para provar que \(\alpha,\beta\) formam uma base fundamental, ainda seria necessário calcular o regulador completo ou excluir todas as unidades de índice maior.

## 6. Relação com \(\operatorname{Wh}(C_7)\)

O posto de \(\operatorname{Wh}(C_7)\) também é 2. A independência agora demonstrada é um avanço no estudo da rede de unidades reais, mas não identifica automaticamente essa rede com uma base integral do grupo de Whitehead. A passagem exige a aplicação precisa do homomorfismo de unidades relevante, quociente pelas unidades triviais e cálculo do índice.

Também permanece distinto o problema topológico de calcular as coordenadas de \(\tau(f)\) para uma equivalência celular específica entre \(L(7,1)\) e \(L(7,2)\).

## 7. Estado epistemológico

| Afirmação | Estado |
|---|---|
| \(\alpha,\beta\) são unidades de norma 1 | Identidade algébrica exata |
| Intervalos racionais isolam os três embeddings absolutos | Verificação algébrica exata |
| \(D<0\) | Certificado racional com série de \(\operatorname{artanh}\) |
| \(\alpha,\beta\) são multiplicativamente independentes | Demonstrado a partir de \(D\ne0\) |
| Subgrupo gerado tem índice finito | Consequência do teorema de Dirichlet |
| Índice é 1 / são base fundamental | Não demonstrado |
| Coordenadas de torção de Whitehead de uma equivalência | Ainda não calculadas |

## Referências

- L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer, 1997.
- J. Neukirch, *Algebraic Number Theory*, Springer, 1999.
- H. Cohen, *A Course in Computational Algebraic Number Theory*, Springer, 1993.
- H. Bass, “The Dirichlet unit theorem, induced characters, and Whitehead groups of finite groups”, *Topology* 4 (1966), 391–410.
