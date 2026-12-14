# Etapa 99 — Critério homológico para reconstruir a matriz da rotação — 14/12/2026

## 1. Objetivo

As Etapas 61 e 84 calcularam a ação de um quarto de volta no chart toroidal padrão, mas não identificaram essa rotação com a operação geométrica usada na construção de \(T_b\). A Etapa 80 obteve, sob duas correspondências de slopes, a matriz candidata
\[
A=\begin{pmatrix}0&1\\-1&4\end{pmatrix}.
\]
Esta etapa formula um critério verificável para decidir se uma identificação geométrica de fronteira realmente induz essa matriz.

## 2. Base homológica e convenção de slopes

No duplo recobrimento ramificado \(T^2\to S^2_4\), escolha uma base ordenada
\[
e_0=(1,0),\qquad e_\infty=(0,1)
\]
de \(H_1(T^2;\mathbb Z)\), com interseção algébrica positiva igual a 1. A classe de slope \(p/q\) corresponde ao vetor primitivo
\[
v_{p/q}=(q,p)=q e_0+p e_\infty.
\]
Essa é a convenção compatível com KWZ24 §5.3: uma matriz
\[
A=\begin{pmatrix}q&r\\p&s\end{pmatrix},\quad qs-pr=1,
\]
envia a direção horizontal (slope 0) para slope \(p/q\).

Uma classe de mapeamento que fixa o puncture distinguido levanta-se, na marcação escolhida, a uma classe linear do toro; sua ação em homologia é representada por uma matriz de \(SL(2,\mathbb Z)\), definida projetivamente módulo \(\pm I\).

## 3. Lema de reconstrução

**Lema.** Seja \(f\) uma classe de mapeamento orientada que fixa o puncture distinguido, e seja
\[
A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in SL(2,\mathbb Z)
\]
sua ação na base \((e_0,e_\infty)\). Se
\[
f(0)=\frac{p_0}{q_0},\qquad
f(\infty)=\frac{p_\infty}{q_\infty},
\]
com os vetores primitivos orientados escolhidos de modo compatível com a orientação, então
\[
A=
\begin{pmatrix}
q_0&q_\infty\\
p_0&p_\infty
\end{pmatrix},
\qquad
q_0p_\infty-q_\infty p_0=1.
\]

**Demonstração.** Como \(e_0\) representa slope zero, sua imagem é o vetor primitivo \((q_0,p_0)\), que é a primeira coluna de \(A\). Analogamente, \(e_\infty\) é enviado a \((q_\infty,p_\infty)\), a segunda coluna. A preservação da interseção algébrica dá determinante 1. As duas colunas determinam a matriz em \(SL(2,\mathbb Z)\), e em \(PSL(2,\mathbb Z)\) a ambiguidade global de sinal é irrelevante. \(\square\)

A condição de determinante não é decorativa: ela é o teste de consistência de que as imagens continuam formando uma base unimodular. Na esfera quatro-puncturada, as curvas essenciais correspondentes a slopes com determinante 1 têm número mínimo de interseções geométricas igual a 2; no toro levantado, a interseção geométrica é 1.

## 4. Aplicação à matriz candidata da Etapa 80

Para
\[
A=\begin{pmatrix}0&1\\-1&4\end{pmatrix},
\]
as colunas são
\[
A e_0=(0,-1),\qquad A e_\infty=(1,4).
\]
Logo,
\[
f(0)=\infty,\qquad f(\infty)=4,
\]
e
\[
f(t)=4-\frac1t.
\]
A verificação de slopes já usada na Etapa 80 é recuperada:
\[
f(\infty)=4,\qquad f(4)=\frac{15}{4}.
\]
A inversa é
\[
A^{-1}=\begin{pmatrix}4&-1\\1&0\end{pmatrix},
\qquad f^{-1}(t)=\frac{t}{4t-1},
\]
e satisfaz \(f^{-1}(4)=\infty\), \(f^{-1}(15/4)=4\).

Assim, se a identificação geométrica transporta a curva-base horizontal para slope \(\infty\) e a vertical para slope 4, com a orientação compatível, a matriz da transformação é necessariamente a candidata da Etapa 80. Se a correspondência observada for no sentido inverso, deve-se usar \(A^{-1}\).

## 5. Como obter os dados geometricamente

Para aplicar o lema à construção de \(T_b\), o procedimento correto é:

1. Fixar no tangle original a marcação \((*,\alpha,\beta)\): puncture distinguido e os dois arcos parametrizadores de KWZ24.
2. Levantar as classes apropriadas ao duplo recobrimento toroidal, identificando explicitamente quais ciclos representam \(e_0\) e \(e_\infty\).
3. Aplicar a rotação espacial ao tangle e transportar, junto com ele, o puncture e os arcos.
4. Reidentificar a fronteira rotacionada com a parametrização padrão, sem apagar o transporte dos arcos.
5. Determinar as classes homológicas dos dois ciclos resultantes e escrever seus vetores primitivos.
6. Verificar que o determinante das duas colunas é +1 (ou ajustar a convenção de orientação, se a identificação for invertida).
7. Comparar as colunas obtidas com \((0,-1)\) e \((1,4)\), até sinal global.

**Cuidado:** os dois arcos pontilhados da parametrização de Khovanov não devem ser automaticamente tratados como ciclos fechados em \(H_1(T^2)\). Primeiro é preciso especificar seus levantamentos e como eles determinam os ciclos da base. O lema aplica-se aos ciclos homológicos já identificados, não a desenhos de arcos sem essa construção.

## 6. O que foi estabelecido e o que falta

**Demonstrado nesta etapa:**
- duas imagens de uma base homológica, se conhecidas com orientação, determinam a matriz;
- o determinante 1 é o teste de compatibilidade;
- a matriz candidata da Etapa 80 equivale às imagens \(0\mapsto\infty\) e \(\infty\mapsto4\);
- a direção inversa é representada por \(A^{-1}\).

**Não demonstrado:**
- que a rotação de §7.8 transporta os ciclos-base exatamente para essas duas classes;
- qual é a identificação concreta dos ciclos-base no diagrama de \(T_{4_1}\);
- se a rotação física, após a reidentificação de fronteira, corresponde a \(A\), \(A^{-1}\) ou a outra classe conjugada.

O resultado é um critério de reconstrução, não a identificação final da rotação de \(T_b\).

## 7. Referências

- Kotelskiy, Watson e Zibrowius, “Thin links and Conway spheres”, §5.3 e §7.8, *Compositio Mathematica* 160 (2024), DOI 10.1112/S0010437X24007152.
- Farb e Margalit, *A Primer on Mapping Class Groups*, seção sobre a esfera com quatro punctures e o duplo recobrimento toroidal.
- Etapas 61, 80, 84 e 98 deste diário.
