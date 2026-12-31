# Etapa 583-CZ.3-AH.7.487-C15 — classe integral da extensão afim

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7487_c15_affine_extension_class.py\`

## 1. Grupo de cohomologia que classifica a extensão

Para \(L=\mathbb Z^4\) com ação \(H_i\) de \(C_2\), a classe da extensão cristalográfica afim está em
\[
H^2(C_2;L)=\frac{\ker(H_i-I)}{\operatorname{im}(I+H_i)}.
\]
O vetor de translação \(a_i\) representa essa classe.

## 2. Redes invariantes e matrizes de relações

Usamos as bases integrais de \(\ker(H_i-I)\): \(F_1=(e_3,e_4)\) e \(F_2=F_3=(e_2,e_3)\). As coordenadas das colunas de \(I+H_i\) nessas bases são:
\[
Q_1=\begin{pmatrix}2&0&2&0\\0&6&0&2\end{pmatrix},\quad
Q_2=\begin{pmatrix}0&2&0&2\\3&0&2&0\end{pmatrix},
\]
\[
Q_3=\begin{pmatrix}0&2&0&2\\3&0&2&1\end{pmatrix}.
\]
As formas normais de Smith são \((2,2)\), \((1,2)\), \((1,2)\). Logo:
\[
H^2(C_2;L)\cong
\begin{cases}
(\mathbb Z/2)^2,&M1,\\
\mathbb Z/2,&M2,\\
\mathbb Z/2,&M3.
\end{cases}
\]

## 3. Classe afim

Em todas as bases, \(a_i\) tem coordenadas \((1,0)\). A primeira coordenada de cada coluna de \(Q_i\) é par, logo \((1,0)\notin\operatorname{im}Q_i\). Por outro lado, \(2(1,0)\) é uma coluna de \(Q_i\) em cada modelo. Portanto, a classe da extensão afim \([a_i]\) é não nula e tem ordem exatamente dois nos três casos.

## 4. Consequência e limite

A extensão afim não é trivial em cohomologia de grupo: sua classe é um elemento explícito de ordem dois. Isso fornece o dado de extensão que deve entrar na construção da diferencial homológica \(d_2:E^2_{2,1}\to E^2_{0,2}\).

Não se afirma ainda uma fórmula para \(d_2\), nem que essa classe de extensão determine sozinha a diferencial. A AH.486 fornece o grupo de origem; AH.487 identifica a classe de extensão. A próxima etapa deverá construir o pareamento/cap-produto correspondente e verificar que ele é bem definido nos quocientes integrais.

**Demonstrado:** \(H^2(C_2;L)\), forma normal de Smith e ordem exata da classe afim nos três modelos.

**Em aberto:** fórmula e imagem da diferencial homológica \(d_2\).
