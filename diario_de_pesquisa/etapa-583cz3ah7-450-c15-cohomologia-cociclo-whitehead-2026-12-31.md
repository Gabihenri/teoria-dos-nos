# Etapa 583-CZ.3-AH.7.450-C15 — cohomologia integral do cociclo de Whitehead

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7450_c15_whitehead_h1.py\`

> **Desambiguação editorial:** há outros registros AH.7.450 no repositório, inclusive AH.7.450-C21. Este documento é exclusivamente AH.7.450-C15 e estuda o grupo de multiplicadores de \(L(15,1)\).

## 1. Objetivo

A AH.7.449-C15 determinou a ação de \(G=(\mathbb Z/15)^\times=\{1,4,11,14\}\) na base integral de \(\operatorname{Wh}(C_{15})\):
\[
M_1=M_{14}=I,\qquad M_4=M_{11}=M
=\begin{pmatrix}
-1&0&0&0\\
0&-1&0&0\\
2&0&1&0\\
0&3&0&1
\end{pmatrix}.
\]
A torção da autoequivalência de multiplicador 4 (e também 11) é
\[
v=(0,-2,0,3).
\]
O objetivo é calcular \(H^1(G,L)\), onde \(L=\operatorname{Wh}(C_{15})\cong\mathbb Z^4\) com essa ação, e decidir se o cociclo documentado representa uma classe cohomológica não nula.

## 2. Estrutura do grupo e da representação

O grupo \(G\) é isomorfo a \(C_2\times C_2\). Escolhemos \(r=4\) e \(s=14\). Então
\[
r^2=s^2=1,\qquad rs=sr=11.
\]
A representação satisfaz
\[
\rho(r)=M,\qquad \rho(s)=I,\qquad \rho(rs)=M.
\]
Além disso \(M^2=I\), conforme a AH.7.449-C15.

Um 1-cociclo \(c:G\to L\) satisfaz
\[
c(gh)=c(g)+\rho(g)c(h).
\]
Defina \(x=c(r)\) e \(y=c(s)\). As relações do grupo impõem:
\[
(I+M)x=0,\qquad 2y=0.
\]
Como \(L\cong\mathbb Z^4\) não tem torção, \(y=0\). A condição de comutação não acrescenta outra restrição. Portanto um cociclo é determinado por um vetor \(x\) no reticulado anti-invariante
\[
L^-=\ker(I+M:L\to L).
\]

## 3. Reticulado anti-invariante

Para \(x=(x_1,x_2,x_3,x_4)^T\), a equação \((I+M)x=0\) equivale a
\[
2(x_1+x_3)=0,\qquad 3x_2+2x_4=0.
\]
As soluções inteiras são exatamente
\[
x=(p,2q,-p,-3q),\qquad p,q\in\mathbb Z.
\]
Logo
\[
\boxed{
L^-=\langle p_0,q_0\rangle,\quad
p_0=(1,0,-1,0),\quad q_0=(0,2,0,-3).
}
\]

## 4. Sub-reticulado dos cobordos

Um 1-cobordo associado a \(w\in L\) tem a forma
\[
c_w(g)=(I-\rho(g))w.
\]
Como \(\rho(s)=I\), ele se anula em \(s\). Em \(r\), a imagem é \((I-M)L\).

As colunas de \(I-M\) são
\[
(2,0,-2,0),\quad(0,2,0,-3),\quad0,\quad0.
\]
Na base \((p_0,q_0)\) de \(L^-\), isso significa
\[
(I-M)L=\langle 2p_0,q_0\rangle.
\]
Portanto
\[
H^1(G,L)
=\frac{\ker(I+M)}{(I-M)L}
\cong
\frac{\mathbb Z p_0\oplus\mathbb Z q_0}
{\mathbb Z(2p_0)\oplus\mathbb Zq_0}
\cong\boxed{\mathbb Z/2\mathbb Z}.
\]
O fator 2 é a única obstrução cohomológica: ele está na direção \(p_0\). A direção \(q_0\) já é integralmente um cobordo.

## 5. Classe do cociclo geométrico

O cociclo da AH.7.449-C15 tem
\[
v=(0,-2,0,3)=-q_0.
\]
Tomando
\[
w=(0,-1,0,0)\in L,
\]
obtemos diretamente
\[
(I-M)w=(0,-2,0,3)=v.
\]
Assim
\[
\boxed{[c_v]=0\in H^1(G,L).}
\]
O resultado não anula a torção individual \(v\), que continua não nula e de ordem infinita como elemento de \(L\). Afirma apenas que o cociclo de grupo formado pelas quatro torções é cohomologicamente trivial: ele pode ser eliminado por uma mudança integral de referência dada por \(w\).

O gerador não trivial de \(H^1(G,L)\) é representado, por exemplo, pelo cociclo com \(c(r)=p_0\) e \(c(s)=0\). Ele não é cobordo, pois \(p_0\notin(I-M)L\), embora \(2p_0\) o seja.

## 6. Verificação computacional exata

O verificador \`verificadores/ah7450_c15_whitehead_h1.py\` usa apenas a biblioteca padrão. Ele:
1. confirma \(M^2=I\);
2. confirma os geradores \(p_0,q_0\) do núcleo integral de \(I+M\);
3. calcula as colunas de \(I-M\) e expressa sua imagem como \(\langle2p_0,q_0\rangle\);
4. verifica \((I-M)w=v\);
5. verifica novamente as 16 identidades do cociclo em \(G\times G\).

A redução ao quociente \(\mathbb Z/2\) é uma dedução algébrica exata das duas bases integrais, não uma extrapolação numérica.

## 7. Interpretação e limites

- **Demonstrado:** \(H^1(G,\operatorname{Wh}(C_{15}))\cong\mathbb Z/2\).
- **Demonstrado:** o cociclo de torção de \(L(15,1)\) registrado na AH.7.449-C15 representa a classe zero.
- **Demonstrado:** há uma classe cohomológica não trivial, detectada pela paridade do coeficiente de \(p_0\) no reticulado anti-invariante.
- **Não demonstrado:** que essa classe não trivial seja realizada por alguma família geométrica de autoequivalências lens; a etapa é uma classificação cohomológica do módulo e da ação calculada.
- **Não alterado:** a torção individual \((0,-2,0,3)\), a base integral de Whitehead e a conclusão de que essa torção tem ordem infinita em \(L\).
- **Escopo:** o cálculo usa o grupo de multiplicadores \(G=\{1,4,11,14\}\) e a representação da AH.7.449-C15; não se estende automaticamente a outros grupos cíclicos ou a todos os automorfismos de \(C_{15}\).

Não se faz alegação de originalidade ou prioridade.
