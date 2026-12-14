# Ação explícita do twist horizontal em homologia relativa do toro — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** cálculo demonstrado para uma base explícita de caminhos relativos; identificação com os arcos pontilhados da parametrização Khovanov ainda pendente.

## 1. Modelo e convenções

Considere o toro \(T^2=\mathbb R^2/\mathbb Z^2\), com os quatro pontos de ramificação
\[
B=\{b_{00},b_{10},b_{01},b_{11}\}
=\left\{(0,0),(1/2,0),(0,1/2),(1/2,1/2)\right\}.
\]
O automorfismo linear
\[
D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix},
\qquad D_0(x,y)=(x+2y,y)
\]
fixa cada ponto de \(B\) no toro, pois \(D_0\equiv I\pmod 2\).

Escolha \(b_{00}\) como ponto-base. Para \(b_{10},b_{01},b_{11}\), escolha os caminhos retos \(\rho_{10},\rho_{01},\rho_{11}\) cujos levantamentos começam em \(P=(0,0)\) e terminam, respectivamente, em
\[
Q_{10}=(1/2,0),\quad Q_{01}=(0,1/2),\quad Q_{11}=(1/2,1/2).
\]
Denote suas classes em \(H_1(T^2,B;\mathbb Z)\) por \(r_{10},r_{01},r_{11}\). Denote por \(e_x,e_y\) as classes absolutas dos ciclos horizontal e vertical positivos.

## 2. Cálculo da ação

A imagem levantada de cada caminho começa ainda em \(P=(0,0)\), pois \(D_0(P)=P\), e termina em \(D_0(Q)\). Os extremos são:
\[
D_0(Q_{10})=(1/2,0),\quad
D_0(Q_{01})=(1,1/2),\quad
D_0(Q_{11})=(3/2,1/2).
\]

Comparando com os levantamentos escolhidos dos caminhos de referência, obtemos:
- para \(r_{10}\), nenhum deslocamento de rede;
- para \(r_{01}\), deslocamento final \((1,0)\);
- para \(r_{11}\), deslocamento final \((1,0)\).

A diferença entre o caminho transformado e o caminho de referência é, portanto, o ciclo horizontal unitário nos dois últimos casos:
\[
\boxed{
D_*r_{10}=r_{10},\qquad
D_*r_{01}=r_{01}+e_x,\qquad
D_*r_{11}=r_{11}+e_x.
}
\]

Na homologia absoluta, a ação matricial dá diretamente
\[
\boxed{D_*e_x=e_x,\qquad D_*e_y=e_y+2e_x.}
\]

Esses cinco elementos formam uma base de \(H_1(T^2,B;\mathbb Z)\): pela sequência exata do par, há uma extensão de \(H_1(T^2;\mathbb Z)\cong\mathbb Z^2\) por \(\widetilde H_0(B;\mathbb Z)\cong\mathbb Z^3\), e as classes dos três caminhos de \(b_{00}\) aos outros pontos levantam uma base do quociente. Assim, as fórmulas acima determinam a ação inteira em homologia relativa nessa base.

## 3. Relação com a fórmula geral dos lifts

Para um caminho relativo \(\alpha\) cujo levantamento tem extremos \(P,Q\), alinhando o início do lift de \(D_0(\alpha)\) com \(P\), a diferença dos extremos finais é
\[
(D_0-I)(Q-P)=(2(Q_2-P_2),0).
\]
Nos três caminhos escolhidos, \(Q_2-P_2\) vale \(0,1/2,1/2\), respectivamente. Recuperamos assim os deslocamentos \(0,e_x,e_x\) calculados diretamente.

## 4. O que foi efetivamente provado

1. O twist fixa pontualmente os quatro pontos de ramificação no toro.
2. Apesar disso, sua ação em \(H_1(T^2,B;\mathbb Z)\) não é trivial.
3. Na base explícita acima, dois dos três caminhos relativos mudam por adição do ciclo horizontal.
4. A parte absoluta e a parte relativa da ação são compatíveis com a mesma matriz \(D_0\).

## 5. Limite de aplicação ao complexo de Khovanov

Esta base foi escolhida para tornar a ação relativa calculável. Ainda não demonstramos que \(r_{10},r_{01},r_{11}\) coincidam, sob a identificação geométrica correta, com os dois arcos pontilhados da Figura 13(c) de Kotelskiy–Watson–Zibrowius. A parametrização Khovanov usa dois arcos específicos; não se pode escolher uma base conveniente e declarar que ela é essa parametrização.

O próximo passo é construir uma identificação explícita entre a carta da Figura 13(c)–(e), o recobrimento toroidal e os caminhos desta base, ou reconstruir diretamente os dois arcos no modelo \(\mathbb R^2/\mathbb Z^2\). Até lá, o cálculo não determina a ação nos geradores concretos, a equivalência bigraduada nem o shift absoluto.

## Referência

Kotelskiy, A.; Watson, L.; Zibrowius, C., *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), §§5.1, 5.3 e 6.1, DOI: 10.1112/S0010437X24007152.
