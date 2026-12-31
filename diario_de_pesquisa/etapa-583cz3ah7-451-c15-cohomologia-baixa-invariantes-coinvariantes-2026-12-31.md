# Etapa 583-CZ.3-AH.7.451-C15 — cohomologia baixa, invariantes e coinvariantes de Whitehead

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7451_c15_whitehead_cohomology.py\`

> **Desambiguação:** esta etapa é AH.7.451-C15. O cálculo usa exclusivamente a ação de \(G=\{1,4,11,14\}\) sobre \(L=\operatorname{Wh}(C_{15})\) determinada na AH.7.449-C15. Não altera nem reinterpreta registros C21.

## 1. Dados da representação

Da AH.7.446-C15, temos \(L\cong\mathbb Z^4\), na base integral \((V_1,V_2,V_3,V_4)\). Da AH.7.449-C15, a ação fatoriza pelo grupo de ordem dois:
\[
G\cong C_2\times C_2=\langle r,s\rangle,\qquad
r=4,\ s=14,\ rs=11,
\]
com
\[
\rho(r)=M=
\begin{pmatrix}
-1&0&0&0\\
0&-1&0&0\\
2&0&1&0\\
0&3&0&1
\end{pmatrix},
\qquad \rho(s)=I.
\]
Em particular \(M^2=I\).

A AH.7.450-C15 já obteve
\[
H^1(G,L)\cong\mathbb Z/2.
\]
Esta etapa calcula também \(H^0\), \(H^2\), os invariantes e os coinvariantes.

## 2. Invariantes

Os invariantes são
\[
L^G=\ker(M-I).
\]
Para \(x=(x_1,x_2,x_3,x_4)\), a equação \((M-I)x=0\) força \(x_1=x_2=0\), deixando \(x_3,x_4\) livres. Portanto
\[
\boxed{H^0(G,L)=L^G=\langle e_3,e_4\rangle\cong\mathbb Z^2.}
\]

## 3. Coinvariantes

Como \(s\) age trivialmente,
\[
L_G=L/\langle (M-I)x:x\in L\rangle.
\]
A imagem de \(M-I\) é
\[
(M-I)L=\langle 2p,q\rangle,\quad
p=(1,0,-1,0),\quad q=(0,2,0,-3).
\]
Os vetores \(p,q\) geram um sub-reticulado primitivo de posto dois: o máximo divisor comum dos menores \(2\times2\) da matriz com colunas \(p,q\) é 1. Assim, o quociente tem duas direções livres e uma direção de torção de ordem dois:
\[
\boxed{L_G\cong\mathbb Z^2\oplus\mathbb Z/2.}
\]

## 4. Cálculo de \(H^2(G,L)\)

Usamos o produto tensorial das resoluções periódicas de \(C_2=\langle r\rangle\) e \(C_2=\langle s\rangle\). Na direção \(r\), os diferenciais cohomológicos alternam \(M-I\) e \(I+M\). Na direção \(s\), cuja ação é trivial, alternam \(0\) e \(2I\). O diferencial total usa o sinal usual \((-1)^p\) no segundo fator.

Um elemento de grau dois é um trio \((a,b,c)\in L^3\), correspondente aos blocos de bidegraus \((0,2),(1,1),(2,0)\). A condição de cociclo reduz-se a
\[
(M-I)a-2b=0,\qquad (I+M)b=0,\qquad (M-I)c=0.
\]
A solução inteira completa é
\[
\begin{aligned}
a&=(m,2n,a_3,a_4),\\
b&=(-m,-2n,m,3n),\\
c&=(0,0,c_3,c_4),
\end{aligned}
\qquad m,n,a_3,a_4,c_3,c_4\in\mathbb Z.
\]
Logo o grupo dos 2-cociclos é livre de posto seis nesses parâmetros.

Para um 1-cochain com blocos \(u,v\in L\), o cobordo é
\[
(a,b,c)=\bigl(2u,(M-I)u,(I+M)v\bigr).
\]
Escrevendo \(u=(u_1,u_2,u_3,u_4)\) e \(v=(v_1,v_2,v_3,v_4)\), os parâmetros mudam por
\[
\begin{aligned}
m&\mapsto m+2u_1,& n&\mapsto n+u_2,\\
a_3&\mapsto a_3+2u_3,&a_4&\mapsto a_4+2u_4,\\
c_3&\mapsto c_3+2(v_1+v_3),&
c_4&\mapsto c_4+3v_2+2v_4.
\end{aligned}
\]
Assim \(n\) e \(c_4\) são eliminados integralmente; as paridades de \(m,a_3,a_4,c_3\) permanecem independentes. Portanto
\[
\boxed{H^2(G,L)\cong(\mathbb Z/2)^4.}
\]

Uma base de classes pode ser representada, na parametrização acima, pelos quatro parâmetros unitários \(m,a_3,a_4,c_3\), respectivamente. Cada classe tem ordem no máximo dois e as quatro paridades independentes provam que o grupo é exatamente \((\mathbb Z/2)^4\).

## 5. Síntese dos grupos de grau baixo

Para a ação de \(G\) na base integral de Whitehead:
\[
\boxed{
\begin{aligned}
H^0(G,L)&\cong\mathbb Z^2,\\
H^1(G,L)&\cong\mathbb Z/2,\\
H^2(G,L)&\cong(\mathbb Z/2)^4,\\
L_G&\cong\mathbb Z^2\oplus\mathbb Z/2.
\end{aligned}}
\]
O \(H^1\) é o da AH.7.450-C15; esta etapa acrescenta os cálculos de \(H^0,H^2\) e dos coinvariantes. O resultado evidencia que a representação possui duas direções invariantes livres, uma obstrução de paridade em \(H^1\) e quatro obstruções independentes de paridade em \(H^2\).

## 6. Verificação e limites

O verificador \`verificadores/ah7451_c15_whitehead_cohomology.py\` constrói os diferenciais do complexo total de resoluções periódicas, confirma \(d^2=0\), testa a parametrização dos 2-cociclos e a forma dos cobordos com aritmética inteira exata. Também verifica os invariantes, os geradores da imagem de \(M-I\) e o cobordo da torção geométrica anterior.

**Demonstrado:** os grupos e reticulados acima para a representação explicitamente fixada.

**Não demonstrado:** realização geométrica das quatro classes de \(H^2\), nem da classe não trivial de \(H^1\). O cálculo de cohomologia do módulo não constrói automaticamente autoequivalências de espaços lens.

Não se faz alegação de originalidade ou prioridade.
