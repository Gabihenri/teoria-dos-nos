# Etapa 583-CZ.3-AH.7.486-C15 — termo \(E^2_{2,1}\) da sequência homológica

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7486_c15_homological_e2_21.py\`

## 1. Termo de origem da diferencial

Para a ação \(C_2=\langle h\rangle\) em \(L=H_1(T^4;\mathbb Z)\cong\mathbb Z^4\), a resolução periódica de \(C_2\) fornece
\[
E^2_{2,1}=H_2(C_2;L)
=\frac{\ker(I+H)}{\operatorname{im}(H-I)}.
\]
Este é o termo de origem da diferencial homológica
\[
d_2:E^2_{2,1}\longrightarrow E^2_{0,2}
=H_0(C_2;H_2(T^4;\mathbb Z)).
\]

## 2. Cálculo integral

Bases integrais das redes \(\ker(I+H_i)\), escritas como colunas, são:
\[
K_1=((1,0,-1,0),(0,1,0,-3)),
\]
\[
K_2=((2,0,-3,0),(0,1,0,-1)),
\]
\[
K_3=((1,3,0,-3),(0,2,1,-2)).
\]
As coordenadas das colunas de \(H_i-I\) nessas bases são:
\[
Q_1=\begin{pmatrix}-2&0&0&0\\0&-2&0&0\end{pmatrix},\quad
Q_2=\begin{pmatrix}-1&0&0&0\\0&0&0&2\end{pmatrix},
\]
\[
Q_3=\begin{pmatrix}-2&0&0&0\\3&0&0&1\end{pmatrix}.
\]
As formas normais de Smith dão:
\[
E^2_{2,1}\cong
\begin{cases}
(\mathbb Z/2)^2,&M1,\\
\mathbb Z/2,&M2,\\
\mathbb Z/2,&M3.
\end{cases}
\]

## 3. Papel da parte afim

O termo \(E^2_{2,1}\) depende apenas do módulo linear \(H_i\). O vetor de translação afim \(a_i\) não altera esse grupo de página inicial, mas participa da extensão cristalográfica e pode afetar a diferencial \(d_2\). Portanto, o cálculo não determina ainda a imagem nem o núcleo de \(d_2\).

**Demonstrado:** bases integrais de \(\ker(I+H_i)\), matrizes de relações e grupos \(E^2_{2,1}\).

**Em aberto:** calcular a diferencial \(d_2:E^2_{2,1}\to E^2_{0,2}\), incluindo a contribuição da classe de extensão afim \(g^2=T(a_i)\).
