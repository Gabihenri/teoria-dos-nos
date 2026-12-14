# Etapa 100 — Mesma permutação módulo 2: matriz candidata e quarto de volta — 14/12/2026

## 1. Pergunta

A matriz condicional da Etapa 80,
\[
A=\begin{pmatrix}0&1\\-1&4\end{pmatrix},
\]
pode ser distinguida da rotação padrão de quarto de volta no toro apenas pela permutação dos quatro pontos de ramificação? A resposta é não, na marcação toroidal padrão.

## 2. Duas transformações

Na convenção de slopes \(s=p/q\), com vetor \((q,p)\), considere
\[
S=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
U=\begin{pmatrix}1&0\\1&1\end{pmatrix}.
\]
A matriz \(S\) induz
\[
s\longmapsto-\frac1s,
\]
enquanto \(U\) induz \(s\mapsto s+1\). A matriz candidata satisfaz a fatoração exata
\[
A=U^4S
=\begin{pmatrix}1&0\\4&1\end{pmatrix}
\begin{pmatrix}0&1\\-1&0\end{pmatrix}
=\begin{pmatrix}0&1\\-1&4\end{pmatrix}.
\]
Logo,
\[
f_A(s)=4-\frac1s,
\qquad
f_S(s)=-\frac1s.
\]
As transformações não são iguais em \(\mathrm{PSL}(2,\mathbb Z)\). Diferem pela composição com quatro unidades do twist \(U\).

## 3. Redução módulo 2

Os quatro pontos de 2-torção do toro são representados por
\[
P_0=(0,0),\quad P_1=(1,0),\quad
P_2=(0,1),\quad P_3=(1,1)
\]
em \((\mathbb Z/2)^2\). São os quatro pontos de ramificação do quociente pela involução elíptica.

Reduzindo as matrizes:
\[
\overline S=
\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
\overline A=
\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
Assim, ambas induzem a mesma aplicação
\[
(x,y)\longmapsto(y,x)\pmod2.
\]
Em particular:
\[
P_0\mapsto P_0,\quad
P_1\leftrightarrow P_2,\quad
P_3\mapsto P_3.
\]
A conclusão é válida para a identificação padrão dos quatro pontos de ramificação com \((\mathbb Z/2)^2\). Ela não identifica, por si só, esses pontos com os endpoints \(T_0,T_1,B_0,B_1\) da apresentação Morse do kht++.

## 4. Por que as permutações não distinguem as matrizes

A diferença entre as duas matrizes é
\[
AS^{-1}=U^4=
\begin{pmatrix}1&0\\4&1\end{pmatrix}
\equiv I\pmod2.
\]
Portanto, \(U^4\) age trivialmente nos quatro pontos de 2-torção, embora não seja a identidade em \(\mathrm{SL}(2,\mathbb Z)\). É um elemento não trivial do subgrupo de congruência principal \(\Gamma(2)\).

Consequentemente, conhecer a permutação dos quatro punctures determina apenas a redução da ação no recobrimento módulo 2; não determina a matriz integral nem a ação sobre todos os slopes.

Um teste que distingue as duas possibilidades é:
\[
S(\infty)=0,
\qquad
A(\infty)=4.
\]
Ambas enviam \(0\) para \(\infty\), mas não enviam o segundo ciclo-base ao mesmo slope. É precisamente por isso que o conhecimento de duas imagens homológicas integrais, e não só a permutação dos punctures, é necessário.

## 5. Consequência para a investigação de T_b

Se a rotação geométrica de §7.8, expressa na marcação toroidal padrão, tiver a mesma permutação de punctures que \(S\), isso será compatível tanto com \(S\) quanto com a candidata \(A=U^4S\). A permutação não elimina a possibilidade de um twist adicional de quatro unidades.

Isso explica por que uma reconstrução baseada apenas nos quatro endpoints pode falhar mesmo quando a correspondência de punctures está correta. O dado que falta é o transporte integral de uma classe de ciclo, ou equivalentemente a imagem de uma segunda inclinação independente.

**Não concluímos** que a rotação de §7.8 seja \(A\), \(S\), ou uma conjugada. A igualdade módulo 2 é uma comparação algébrica entre duas candidatas no mesmo chart.

## 6. Classificação

- **Demonstrado:** \(A=U^4S\).
- **Demonstrado:** \(A\) e \(S\) têm a mesma redução módulo 2 e a mesma permutação dos quatro pontos de ramificação no chart padrão.
- **Demonstrado:** a diferença \(U^4\) é não trivial em \(\mathrm{PSL}(2,\mathbb Z)\), embora aja trivialmente nos pontos de 2-torção.
- **Não determinado:** qual das matrizes, ou qual conjugada, representa a rotação espacial de \(T_b\).
- **Não determinado:** a identificação entre os quatro pontos de ramificação e os endpoints da palavra Morse kht++.
- **Sem alegação de novidade.**

## 7. Referências

- Kotelskiy, Watson e Zibrowius, “Thin links and Conway spheres”, §5.3, §7.8, *Compositio Mathematica* 160 (2024), DOI 10.1112/S0010437X24007152.
- Etapas 78, 79, 80, 89, 90 e 99 deste diário.
