# Etapa 583-CZ.3-AH.7.453-C15 — classes de extensão sem torção e redução cristalográfica

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7453_c15_extension_torsion.py\`

> **Escopo:** continuação C15. As conclusões são sobre as extensões abstratas construídas na AH.7.452-C15. Não se afirma que sejam grupos fundamentais de \(L(15,1)\), nem que venham de autoequivalências dessa variedade.

## 1. Dados da extensão

Mantemos
\[
G=\langle r,s\rangle\cong C_2\times C_2,\qquad
\rho(r)=M,\quad \rho(s)=I,
\]
com
\[
M=\begin{pmatrix}
-1&0&0&0\\
0&-1&0&0\\
2&0&1&0\\
0&3&0&1
\end{pmatrix},
\qquad L\cong\mathbb Z^4.
\]
Para levantamentos \(R,S\), usamos
\[
R^2=A,\quad S^2=C,\quad RSR^{-1}=BS,
\]
com
\[
\begin{aligned}
A&=(0,0,c_3,c_4),\\
B&=(-m,-2n,m,3n),\\
C&=(m,2n,a_3,a_4).
\end{aligned}
\]
As classes de \(H^2(G,L)\) são determinadas pelas paridades independentes
\((m,a_3,a_4,c_3)\in(\mathbb Z/2)^4\); \(n,c_4\) podem ser removidos por mudanças dos levantamentos.

## 2. Critério de torção por cosets

Como \(G\) tem expoente dois e \(L\) é livre de torção, qualquer elemento de ordem finita fora de \(L\) produziria um elemento de ordem dois em algum dos três cosets não triviais \(r,s,rs\).

Para uma escolha de levantamento, os quadrados são:
\[
R^2=A,\qquad S^2=C,\qquad (RS)^2=A+B+C.
\]
Ao substituir os levantamentos por elementos de \(L\) vezes esses levantamentos, os quadrados mudam, respectivamente, por elementos de
\[
(I+M)L,\qquad 2L,\qquad (I+M)L.
\]
Logo a extensão é livre de torção se, e somente se,
\[
A\notin(I+M)L,\quad
C\notin2L,\quad
A+B+C\notin(I+M)L.
\]
Este é o teste de restrição a subgrupos cíclicos de ordem prima para \(H^2\); ver Cid–Schulz, Lema 3.1.

O cálculo direto das colunas de \(I+M\) dá
\[
(I+M)L=2\mathbb Z e_3\oplus\mathbb Z e_4.
\]
Assim, para os parâmetros acima:
\[
\begin{array}{ll}
A\notin(I+M)L &\Longleftrightarrow c_3\equiv1\pmod2,\\[2mm]
C\notin2L &\Longleftrightarrow (m,a_3,a_4)\ne(0,0,0)\pmod2,\\[2mm]
A+B+C\notin(I+M)L
&\Longleftrightarrow c_3+m+a_3\equiv1\pmod2.
\end{array}
\]
As três condições equivalem a
\[
c_3=1,\qquad m\equiv a_3\pmod2,\qquad
(m,a_3,a_4)\ne(0,0,0).
\]
Portanto há exatamente três classes sem torção entre as 16 classes de \(H^2\):
\[
\boxed{(m,a_3,a_4,c_3)=(0,0,1,1),\ (1,1,0,1),\ (1,1,1,1).}
\]
As outras treze classes contêm um elemento de ordem dois.

## 3. Representantes explícitos das três classes

Escolhendo \(n=c_4=0\), temos:

| Classe \((m,a_3,a_4,c_3)\) | \(A=R^2\) | \(B\) | \(C=S^2\) |
|---|---|---|---|
| \((0,0,1,1)\) | \((0,0,1,0)\) | \(0\) | \((0,0,0,1)\) |
| \((1,1,0,1)\) | \((0,0,1,0)\) | \((-1,0,1,0)\) | \((1,0,1,0)\) |
| \((1,1,1,1)\) | \((0,0,1,0)\) | \((-1,0,1,0)\) | \((1,0,1,1)\) |

Para cada uma, nenhum dos três quadrados pode ser anulado por uma mudança integral do levantamento. Como os três cosets não triviais foram testados, as extensões são torsion-free.

## 4. O subgrupo de translações e a dimensão quatro

Em cada uma das três classes, \(C\notin2L\). O subgrupo
\[
T=\langle L,S\rangle
\]
é abeliano, normal e de índice dois em \(E\), pois \(S\) age trivialmente em \(L\), e \(R\) leva \(S\) a \(BS\).

Como \(2S=C\) e \(C\) tem ao menos uma coordenada ímpar, a relação \(2S=C\) é primitiva na apresentação abeliana de \(T\). Portanto
\[
T\cong\mathbb Z^4.
\]
Além disso, \(T\) é maximal abeliano: todo elemento fora de \(T\) induz por conjugação a ação não trivial de \(R\), que já é não trivial em \(L\). O quociente \(E/T\cong C_2\) age fielmente em \(T\).

Logo cada uma das três extensões sem torção é um grupo cristalográfico de dimensão quatro e, por ser torsion-free, um grupo de Bieberbach. Pelo teorema de Bieberbach, cada grupo é grupo fundamental de uma variedade riemanniana compacta e plana de dimensão quatro. A rede \(L\) original é índice dois no subgrupo de translações \(T\); portanto o quociente original \(G=C_2\times C_2\) **não** é o grupo de holonomia efetivo. O holonomia efetivo é \(E/T\cong C_2\).

## 5. Matrizes da holonomia efetiva

Nas bases indicadas, a conjugação por \(R\) em \(T\) é dada por:

- Classe \((0,0,1,1)\), base \((e_1,e_2,e_3,S)\), com \(e_4=2S\):
\[
H_1=\begin{pmatrix}
-1&0&0&0\\
0&-1&0&0\\
2&0&1&0\\
0&6&0&1
\end{pmatrix}.
\]

- Classe \((1,1,0,1)\), base \((e_2,e_3,e_4,S)\), com \(e_1=2S-e_3\):
\[
H_2=\begin{pmatrix}
-1&0&0&0\\
0&1&0&2\\
3&0&1&0\\
0&0&0&-1
\end{pmatrix}.
\]

- Classe \((1,1,1,1)\), base \((e_2,e_3,e_4,S)\), com \(e_1=2S-e_3-e_4\):
\[
H_3=\begin{pmatrix}
-1&0&0&0\\
0&1&0&2\\
3&0&1&1\\
0&0&0&-1
\end{pmatrix}.
\]
Em todos os casos \(H_i^2=I\), \(H_i\ne I\) e \(\operatorname{rank}(H_i-I)=2\), confirmando uma ação fiel de \(C_2\) no reticulado de translações.

## 6. Conclusão e limites

**Demonstrado:** exatamente três das 16 classes de extensão são livres de torção. Cada uma possui um subgrupo normal maximal abeliano \(T\cong\mathbb Z^4\), de índice dois, com ação fiel de holonomia \(C_2\). Portanto cada uma define um grupo de Bieberbach de dimensão quatro e, consequentemente, uma variedade compacta plana de dimensão quatro.

**Ainda não demonstrado:** que essas variedades planas tenham relação com o espaço lens \(L(15,1)\), que as extensões sejam grupos fundamentais desse espaço, ou que sejam realizadas por autoequivalências lens. Também não foi feita a classificação dessas três extensões até isomorfismo abstrato ou equivalência afim; classes distintas em \(H^2(G,L)\) não implicam, sem análise adicional, grupos não isomorfos.

Não se faz alegação de originalidade ou prioridade.

## Referência

- C. Cid e T. Schulz, “Computation of Five- and Six-Dimensional Bieberbach Groups”, *Experimental Mathematics* 10 (2001), 109–118. Definição de grupo cristalográfico/Bieberbach e critério de torsion-freeness no Lema 3.1. Texto: https://emis.de/ft/51901
