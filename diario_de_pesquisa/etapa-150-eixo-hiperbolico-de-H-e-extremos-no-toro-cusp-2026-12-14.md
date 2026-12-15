# Etapa 150 — Eixo hiperbólico de H e extremos no toro cusp — 14/12/2026

## 1. Objetivo e correção de orientação

A Etapa 149 calculou os mapas locais \(A(w)=\omega(1-w)\) e \(B(w)=1+\omega^2w\), tratando os dois tetraedros em referenciais com a mesma coordenada complexa \(\omega=e^{i\pi/3}\). Esses mapas realizam corretamente as permutações abstratas de vértices, mas essa escolha não registra a orientação oposta do segundo tetraedro na triangulação orientada.

Para reconstruir a isometria global sem ambiguidade, usamos:
- \(T_0\), com vértices locais \((\infty,0,1,\omega)\);
- \(T_1\), com vértices locais \((\infty,0,1,\bar\omega)\), onde \(\bar\omega=\omega^{-1}\).

Assim, os mapas coordenados entre os dois referenciais são anti-Möbius. Essa correção não invalida os cálculos abstratos da Etapa 149; ela fornece a convenção orientada necessária para compor as colagens e obter uma isometria global de orientação preservada.

## 2. Mapas locais de H

Mantemos as permutações da Etapa 139:
\[
q_0=(0,3,1,2):T_0\to T_1,\qquad
q_1=(0,2,3,1):T_1\to T_0.
\]

Nos referenciais orientados acima, os mapas são:
\[
\boxed{A(z)=\omega^{-1}(1-\bar z)}
\]
e
\[
\boxed{B(z)=1+\omega^2\bar z}.
\]

Verificação dos vértices:
\[
(\infty,0,1,\omega)
\xmapsto{A}
(\infty,\bar\omega,0,1),
\]
e
\[
(\infty,0,1,\bar\omega)
\xmapsto{B}
(\infty,1,\omega,0).
\]
Logo, as permutações são exatamente \(q_0\) e \(q_1\). Além disso:
\[
B(A(z))
=1+\omega^2\omega(1-z)
=1+\omega^3(1-z)=z,
\]
e \(A\circ B=\operatorname{id}\), pois \(\omega^3=-1\).

## 3. As quatro transições de face

Seja \(g_i:T_0\to T_1\) a identificação da face \(i\) de \(T_0\) com a face \(j\) de \(T_1\), conforme as colagens SnapPea da Etapa 138:
\[
(i,j,p_i)=(0,0,0132),(1,2,1230),(2,1,2310),(3,3,2103).
\]

Escrevendo \(g_i(z)=\gamma_i(\bar z)\), as quatro transformações de Möbius \(\gamma_i\) são:
\[
\begin{aligned}
\gamma_0(u)&=\frac{u}{(\omega+1)u-1},\\
\gamma_1(u)&=\frac{1}{u+\omega^2},\\
\gamma_2(u)&=\frac{u+\omega}{u+\omega^2},\\
\gamma_3(u)&=\frac{u}{u-1}.
\end{aligned}
\]
Cada uma foi determinada pelas imagens dos três vértices da face correspondente. A substituição direta confirma as quatro permutações \(p_i\).

A involução \(H\) leva a face \(i\) de \(T_0\) à face \(q_0(i)\) de \(T_1\). A face \(q_0(i)\) de \(T_1\) está colada à face \(k_i\) de \(T_0\), com:
\[
\begin{array}{c|c|c}
i&q_0(i)&k_i\\\hline
0&0&0\\
1&3&3\\
2&1&2\\
3&2&1
\end{array}
\]

A compatibilidade global nas quatro faces é expressa pelas identidades:
\[
\boxed{M\circ g_i^{-1}
=g_0^{-1}\circ g_{k_i}\circ B,\quad i=0,1,2,3.}
\]
As identidades são verificadas por multiplicação das matrizes anti-Möbius/Möbius correspondentes e pela relação \(\omega^2-\omega+1=0\). Portanto, o mapa obtido a partir da face 0 estende-se coerentemente aos quatro vizinhos da triangulação; não é apenas uma transformação que acerta os quatro vértices de um tetraedro isolado.

## 4. A transformação global que realiza H

Escolhemos a elevação de \(H\) que leva \(T_0\) ao tetraedro \(T_1\) adjacente pela face 0. No referencial de \(T_0\), sua transformação é:
\[
M=g_0^{-1}\circ A.
\]
A composição de dois mapas anti-Möbius é Möbius. Simplificando:
\[
\boxed{
M(z)=\frac{\omega(z-1)}{(\omega+1)z-\omega}.
}
\]
Uma matriz representativa é:
\[
N=
\begin{pmatrix}
-\omega&\omega\\
-\omega-1&\omega
\end{pmatrix}.
\]
Temos:
\[
\operatorname{tr}(N)=0,\qquad \det(N)=\omega,
\qquad N^2=-\omega I.
\]
Logo, \(M\) tem ordem exatamente dois em \(PSL(2,\mathbb C)\). É uma isometria hiperbólica orientadora de ordem dois, isto é, uma meia-volta em torno de uma geodésica.

A verificação das quatro identidades da seção anterior mostra que essa meia-volta realiza a involução simplicial marcada \(H\), e não apenas uma simetria de um tetraedro regular.

## 5. Extremos ideais e eixo

Os pontos fixos de \(M\) no bordo ideal satisfazem:
\[
z=\frac{\omega(z-1)}{(\omega+1)z-\omega},
\]
ou:
\[
(\omega+1)z^2-2\omega z+\omega=0.
\]
A fatoração exata é:
\[
(\omega+1)(z-\omega)
\left(z-\frac{1}{1+\omega}\right)=0.
\]
Portanto, os extremos ideais do eixo são:
\[
\boxed{p_+=\omega=\frac12+\frac{\sqrt3}{2}i,\qquad
p_-=\frac1{1+\omega}=\frac12-\frac{\sqrt3}{6}i.}
\]

No modelo do semiespaço superior, o eixo é o semicírculo geodésico no plano vertical \(\operatorname{Re}z=1/2\), com centro na fronteira em:
\[
\left(\frac12,\frac{\sqrt3}{6},0\right)
\]
e raio:
\[
\frac1{\sqrt3}.
\]
Equivalentemente:
\[
\left(y-\frac{\sqrt3}{6}\right)^2+t^2=\frac13,\qquad
x=\frac12,\quad t>0.
\]

## 6. Os dois extremos são pontos parabólicos do cúspide

O ponto \(p_+=\omega\) é um vértice ideal de \(T_0\). Para o segundo extremo, construímos dois elementos de holonomia a partir de laços no grafo dual:
\[
L_1=g_0^{-1}g_1,\qquad L_3=g_0^{-1}g_3.
\]
As fórmulas simplificadas são:
\[
L_1(z)=\frac1{2-z},\qquad
L_3(z)=\frac{\omega z}{z+\omega}.
\]
Logo:
\[
D=L_3^{-1}L_1^2
\]
é um elemento do grupo de deck e:
\[
D(\infty)=L_3^{-1}\left(\frac12\right)
=\frac{\omega}{2\omega-1}
=\frac1{1+\omega}=p_-.
\]
Assim, \(p_-\) também pertence à órbita de um vértice ideal. Os dois extremos do eixo são pontos parabólicos da mesma cúspide. A linha fixa sai da região compacta em ambas as direções e determina uma componente própria do conjunto fixo no exterior truncado.

## 7. Identificação dos dois pontos fixos no toro periférico

A identificação é feita no link truncado, usando as classes de cantos \(Q_i\) e as arestas \(S_i\) da Etapa 139.

### 7.1 Extremidade \(p_+=\omega\)

A transformação:
\[
s_3(z)=\frac1{z-\omega}
\]
leva \(p_+\) a \(\infty\). A outra extremidade é enviada a:
\[
s_3(p_-)=\frac1{p_--\omega}
=\frac{\omega+\omega^2}{2}
=\frac{\sqrt3}{2}i.
\]
O triângulo cusp ao redor do vértice local \((T_0,3)\) tem vértices euclidianos \(0,\omega,\omega^2\). O ponto acima é o ponto médio do lado entre os cantos:
\[
(T_0,3,1),\qquad (T_0,3,2).
\]
Esse lado é a classe \(S_{11}\), cujas extremidades pertencem a \(Q_0\). Seu ponto médio fixo é \(m_{11}\).

### 7.2 Extremidade \(p_-=\frac1{1+\omega}\)

O elemento de deck \(D\) da seção 6 leva \(p_-\) a \(\infty\). O outro extremo, no referencial assim transportado, é:
\[
D^{-1}(\omega)=\frac{3+\omega}{2}.
\]
Para localizar o triângulo cusp correspondente, consideramos a mudança de desenvolvimento:
\[
E_2=g_1^{-1}\circ g_0,\qquad
E_2(z)=2-\frac1z.
\]
Ela leva o vértice local \(1=0\) de \(T_0\) a \(\infty\). Os outros três vértices do triângulo cusp desenvolvido são:
\[
E_2(\infty)=2,\qquad E_2(1)=1,\qquad
E_2(\omega)=1+\omega.
\]
E:
\[
D^{-1}(\omega)=\frac{3+\omega}{2}
=\frac{2+(1+\omega)}2
\]
é o ponto médio do lado entre \(2\) e \(1+\omega\). Esse lado corresponde ao lado local \((T_0,1,2)\), cuja classe no toro é \(S_4\), com ambas as extremidades em \(Q_2\). Seu ponto médio fixo é \(m_4\).

Concluímos que a componente fixa representada pelo eixo de \(M\) tem extremos:
\[
\boxed{m_{11}\quad\text{e}\quad m_4.}
\]
A outra componente do conjunto fixo no exterior truncado termina nos dois pontos restantes \(Q_0,Q_2\), conforme a decomposição do eixo de uma strong inversion em duas componentes após retirar o nó.

## 8. Consequências e limites

- **Determinado:** a involução simplicial \(H\) admite uma elevação hiperbólica explícita de ordem dois.
- **Determinado:** a transformação global é \(M(z)=\omega(z-1)/((\omega+1)z-\omega)\).
- **Determinado:** o eixo tem extremos ideais \(\omega\) e \(1/(1+\omega)\).
- **Determinado:** ambos os extremos são parabólicos, e o eixo projeta-se em uma componente própria do conjunto fixo no exterior truncado.
- **Determinado:** essa componente liga os pontos cusp \(m_{11}\) e \(m_4\).
- **Compatível com a Etapa 139:** os outros dois pontos fixos no toro são \(Q_0,Q_2\), que delimitam a outra componente fixa.
- **Ainda não determinado:** se esta strong inversion corresponde a \(h_1\) ou \(h_2\) na rotulagem de Snape/Sakuma.
- **Ainda não determinado:** qual dos quatro pontos \(Q_0,Q_2,m_4,m_{11}\) é o puncture especial \(*\) na parametrização apontada de KWZ.

A distinção entre as duas inversões continua sendo uma questão de identificação marcada e orientada com os modelos de Sakuma, não de existência do eixo hiperbólico.

## 9. Próxima etapa

Na Etapa 151, devemos comparar a componente fixa \(m_4\leftrightarrow m_{11}\) com os eixos dos modelos \(I_1(2;1)\) e \(I_1(-2;-1)\) de Sakuma/Snape. O teste precisa preservar a orientação de \(S^3\) e transportar a marcação do toro cusp. Em paralelo, a parametrização de fronteira deve localizar o puncture \(*\) entre os quatro pontos fixos; não basta comparar desenhos sem mapa de fronteira.

## 10. Referências

- Charles Daly, *Computer Assisted Projective Rigidity*, 2024, §3.1, Figura 1 e Equações (5)–(12). https://arxiv.org/abs/2408.08405
- SnapPy 3.3.2, “Number theory of hyperbolic 3-manifolds”, formas dos tetraedros de \(m004\). https://snappy.computop.org/snap.html
- SnapPy 3.3.2, “Manifold: the main class”, triangulação canônica e isomorfismos. https://snappy.computop.org/manifold.html
- Kang e Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, §5, Figuras 6–9 e Tabela 1. https://arxiv.org/abs/math/0410541
- Snape, *Homological Invariants of Strongly Invertible Knots*, Definição 1.2.1, Exemplos 1.1.40 e 1.2.12. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- Diário de pesquisa, Etapas 138–149.
