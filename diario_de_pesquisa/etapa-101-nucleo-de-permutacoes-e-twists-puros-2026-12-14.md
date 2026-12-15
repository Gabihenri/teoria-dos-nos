# Etapa 101 — Núcleo das permutações e twists puros — 14/12/2026

## 1. Pergunta

A Etapa 100 mostrou que
\[
S=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
A=\begin{pmatrix}0&1\\-1&4\end{pmatrix}
\]
têm a mesma redução módulo 2. Esta etapa identifica o significado topológico da diferença e distingue a ação apontada da ação não apontada na esfera com quatro punctures.

## 2. Grupo completo versus estabilizador do puncture distinguido

No duplo recobrimento ramificado \(T^2\to S^2_4\), os quatro punctures correspondem aos quatro pontos de 2-torção. A ação induzida por um homeomorfismo do toro pode ser escrita, no modelo afim, como
\[
x\longmapsto Mx+t,
\qquad M\in GL(2,\mathbb Z),\quad
t\in (\tfrac12\mathbb Z/\mathbb Z)^2.
\]
A parte linear permuta os três pontos não nulos de 2-torção; as translações pelos pontos de 2-torção podem mover também o ponto que foi escolhido como origem.

Cantat–Loray descrevem a estrutura por produto semidireto entre o grupo modular e o grupo de translações de ordem 4, e identificam o estabilizador do puncture correspondente à origem com a parte linear. No subgrupo orientado, a parte linear é \(PSL(2,\mathbb Z)\). Assim:
- a ação completa não apontada pode mover o puncture escolhido como origem;
- o grupo apontado relevante para a parametrização de slopes fixa esse puncture e é descrito por \(PSL(2,\mathbb Z)\);
- dentro desse grupo apontado, a permutação dos outros três punctures é a redução módulo 2.

Esta distinção é compatível com KWZ24: a equivariância de §5.2 é formulada para a esfera não apontada, enquanto a parametrização de slopes de §5.3 usa o grupo apontado.

## 3. Sequência exata no caso apontado

A redução módulo 2 dá
\[
PSL(2,\mathbb Z)\longrightarrow
PSL(2,\mathbb F_2)\cong S_3.
\]
O grupo \(PSL(2,\mathbb F_2)\) permuta os três pontos não nulos de \((\mathbb F_2)^2\), mantendo a origem, que representa o puncture distinguido. O núcleo é o subgrupo de congruência de nível 2:
\[
\Gamma(2)=
\ker\bigl(PSL(2,\mathbb Z)\to PSL(2,\mathbb F_2)\bigr).
\]
Logo, no grupo apontado, duas classes de mapeamento induzem a mesma permutação dos punctures restantes exatamente quando sua diferença pertence a \(\Gamma(2)\).

O grupo \(\Gamma(2)\) é livre de posto 2. Uma escolha de geradores parabólicos, na convenção matricial adotada neste estudo, é
\[
U^2=\begin{pmatrix}1&0\\2&1\end{pmatrix},
\qquad
S U^2S^{-1}=\begin{pmatrix}1&-2\\0&1\end{pmatrix},
\]
onde
\[
U=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\qquad
S=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]
As matrizes são congruentes à identidade módulo 2. Elas geram o subgrupo de congruência em \(PSL(2,\mathbb Z)\); a escolha de inversos ou conjugação depende da convenção de orientação e da base.

## 4. Diferença entre a rotação padrão e a matriz candidata

A matriz candidata da Etapa 80 satisfaz
\[
A=U^4S.
\]
Portanto,
\[
AS^{-1}=U^4=(U^2)^2
=\begin{pmatrix}1&0\\4&1\end{pmatrix}.
\]
O fator que distingue as duas matrizes pertence a \(\Gamma(2)\). Assim, ele fixa individualmente os quatro pontos de 2-torção no modelo apontado, mas não age trivialmente sobre os slopes.

Na convenção de slopes \(s=p/q\), com vetor \((q,p)\):
\[
S(s)=-\frac1s,
\qquad
A(s)=4-\frac1s.
\]
Por exemplo:
\[
S(1)=-1,\qquad A(1)=3.
\]
Logo, uma curva de slope 1 distingue as duas ações, embora a permutação dos punctures não as distinga.

O elemento \(U^2\) é o parabolismo de nível 2 correspondente, na identificação padrão da esfera quatro-puncturada, a um twist de Dehn puro em torno de uma curva essencial. Portanto, \(U^4\) representa o quadrado desse twist. A afirmação sobre o número de twists é relativa à normalização de slopes e à base aqui fixadas.

## 5. Consequência geométrica para os arcos parametrizadores

A informação que falta não é mais apenas a permutação dos quatro endpoints. Precisamos detectar o número de voltas/twists puros acumulados durante o transporte dos arcos parametrizadores.

Se, após a rotação e a reidentificação, a marcação diferir da rotação padrão por dois twists de Dehn no sentido de \(U^2\), a matriz será \(A=U^4S\). Se não houver esse twist adicional, será \(S\). Se o sentido for oposto, surgirá a potência inversa correspondente.

Essa comparação exige classes relativas dos arcos e uma curva essencial de referência. Não basta comparar apenas seus endpoints ou a homologia módulo 2.

## 6. Classificação

- **Confirmado:** no modelo toroidal, o grupo completo não apontado admite também translações pelos pontos de 2-torção; o estabilizador do puncture distinguido é a parte linear.
- **Confirmado:** no grupo apontado orientado, a permutação dos outros três punctures é dada pela redução módulo 2, com núcleo \(\Gamma(2)\).
- **Demonstrado:** \(AS^{-1}=U^4=(U^2)^2\in\Gamma(2)\).
- **Demonstrado:** a diferença entre as candidatas é invisível na permutação dos punctures, mas altera slopes, por exemplo \(1\mapsto-1\) versus \(1\mapsto3\).
- **Não determinado:** se a rotação de §7.8 de KWZ24 transporta a marcação com esse twist puro adicional.
- **Não determinado:** a matriz efetiva da rotação usada na construção de \(T_b\).
- **Sem alegação de novidade.**

## 7. Referências

- S. Cantat e F. Loray, “Holomorphic dynamics, Painlevé VI equation and character varieties”, §§2.2.1–2.2.2. O texto descreve o recobrimento toroidal, as translações pelos pontos de 2-torção, o estabilizador de um puncture e os subgrupos modulares de congruência.
- S. Cantat, C. Dupont e F. Martin-Baillon, “Dynamics on Markov surfaces: classification of stationary measures”, *Ergodic Theory and Dynamical Systems* 46 (2026), 2969–2992, DOI 10.1017/etds.2026.10329, §1.2.
- A. Kotelskiy, L. Watson e C. Zibrowius, “Thin links and Conway spheres”, §§5.2–5.3 e §7.8, *Compositio Mathematica* 160 (2024), DOI 10.1112/S0010437X24007152.
- Etapas 78–80, 84, 99 e 100 deste diário.
