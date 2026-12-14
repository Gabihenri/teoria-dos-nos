# Etapa 78 — Mudança do puncture distinguido: conjugação por 2-torção — 14/12/2026

## 1. Modelo de quatro punctures via o toro

Zibrowius considera o recobrimento
\[
\mathbb R^2\setminus\mathbb Z^2\longrightarrow T^2\setminus 4
\longrightarrow S^2\setminus 4,
\]
e a ação natural de SL(2,Z) no recobrimento. A Observação 3.2 identifica os geradores matriciais com half-twists na esfera quatro-pontuada e afirma que a ação de PSL(2,Z) fixa o puncture correspondente ao primeiro tangle end.

Os quatro pontos de ordem dois do toro são modelados por
\[
E[2]=(\mathbb Z/2)^2.
\]
Escrevemos:
\[
P_0=(0,0),\quad P_1=(1,0),\quad
P_2=(0,1),\quad P_3=(1,1).
\]
Na carta original, P0 é o puncture distinguido.

## 2. Redução módulo 2 dos geradores

As matrizes da Observação 3.2 são:
\[
M_1=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\qquad
M_2=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
\]
Reduzindo módulo 2:
\[
\bar M_1(x,y)=(x,x+y),\qquad
\bar M_2(x,y)=(x+y,y).
\]
Logo:
- \bar M_1 fixa P0 e P2 e troca P1 com P3;
- \bar M_2 fixa P0 e P1 e troca P2 com P3.

A imagem em GL(2,F2) é GL(2,F2), de ordem 6, isomorfo a S3. Ela atua nos três punctures diferentes do distinguido.

## 3. Troca do puncture distinguido: conjugação correta

Seja t∈E[2]. A translação \(\tau_t(x)=x+t\) no toro com t de ordem dois comuta com a involução elíptica \(x\mapsto-x\), pois \(t=-t\) em E[2]. Portanto, ela desce ao quociente e permuta os quatro punctures.

A ação que fixa t é obtida conjugando a ação que fixa P0:
\[
f_{i,t}=\tau_t\circ M_i\circ\tau_{-t}.
\]
Como t=-t em E[2], em coordenadas globais:
\[
\boxed{f_{i,t}(x)=M_i x+(I-M_i)t.}
\]
Essa fórmula fixa t:
\[
f_{i,t}(t)=M_i t+(I-M_i)t=t.
\]

Na carta recentrada \(y=x-t\), a mesma ação volta a ser linear:
\[
\boxed{y\longmapsto M_i y.}
\]
Portanto, não é correto afirmar que os geradores conjugados deixam de fixar a nova origem. O erro seria conjugar na ordem inversa ou expressar a ação original numa carta deslocada sem transportar também o grupo estabilizador.

## 4. Fórmulas explícitas

Escreva t=(a,b), com a,b∈F2. Para M1:
\[
(I-M_1)t=(0,a),
\quad f_{1,t}(x,y)=(x,x+y+a).
\]
Para M2:
\[
(I-M_2)t=(b,0),
\quad f_{2,t}(x,y)=(x+y+b,y).
\]
Essas são fórmulas em coordenadas globais originais. Elas fixam t. Em coordenadas locais centradas em t, ambas são as matrizes lineares M1 e M2.

| Puncture fixado t | f1,t em coordenadas globais | f2,t em coordenadas globais |
|---|---|---|
| P0=(0,0) | (x,y)↦(x,x+y) | (x,y)↦(x+y,y) |
| P1=(1,0) | (x,y)↦(x,x+y+1) | (x,y)↦(x+y,y) |
| P2=(0,1) | (x,y)↦(x,x+y) | (x,y)↦(x+y+1,y) |
| P3=(1,1) | (x,y)↦(x,x+y+1) | (x,y)↦(x+y+1,y) |

## 5. Interpretação e limites

A mudança do puncture distinguido pode ser tratada por uma translação de 2-torção no toro, que desce ao quociente. A representação dos geradores:
- é afim nas coordenadas globais originais;
- é linear e idêntica à forma original na carta recentrada no novo puncture.

A conjugação transporta o subgrupo estabilizador de P0 para o subgrupo estabilizador de t. Isso explica como escolher outro puncture distinguido sem inventar novos geradores.

O cálculo ainda não identifica qual P_i corresponde a T0, T1, B0 ou B1 nas figuras KWZ/kht++. Tampouco determina a isotopia da rotação de pi/2 usada para construir T_b. Para isso precisamos da identificação geométrica das posições e da orientação da parametrização.

Também se deve separar:
- a ação de SL(2,Z) no toro e sua redução em E[2];
- a ação em slopes racionais, dada por transformações de Möbius;
- a identificação de qual ponto de E[2] é o primeiro endpoint;
- a transformação de marcação produzida pela rotação tridimensional do tangle.

O cálculo módulo 2 detecta a permutação dos punctures, mas não determina sozinho a ação completa em slopes.

## 6. Consequência para a discrepância 0 versus 4

A troca do puncture distinguido, feita pela conjugação geométrica acima, não altera a matriz linear M que atua na homologia do toro quando usamos a carta recentrada. Logo, a mera troca do puncture distinguido não explica, por si só, o deslocamento de slope 0 para 4.

A diferença 0→4 exige uma mudança efetiva na base de slopes (por exemplo, um twist ou outra reparametrização não trivial), ou uma convenção distinta já incorporada nas duas fontes. Não se pode atribuí-la apenas à escolha de puncture.

## 7. Fontes

- Zibrowius, *On symmetries of peculiar modules*, Observation 3.2, ação de SL(2,Z) no recobrimento e puncture fixado: https://arxiv.org/abs/1909.04267
- Kotelskiy, Watson, Zibrowius, *Thin links and Conway spheres*, seção 3: https://doi.org/10.1112/S0010437X24007152

## 8. Classificação

- **Demonstrado algebricamente:** redução módulo 2 dos dois geradores.
- **Demonstrado algebricamente:** imagem GL(2,F2)≅S3 sobre os três punctures não distinguidos.
- **Demonstrado algebricamente:** conjugação por translação de 2-torção e fórmula afim global para o subgrupo que fixa outro puncture.
- **Correção interna:** na carta centrada no novo puncture, os geradores conjugados continuam lineares; a fórmula afim aparece apenas nas coordenadas globais originais.
- **Não determinado:** correspondência entre P_i e endpoints kht++/KWZ.
- **Não determinado:** isotopia da rotação de pi/2 de §7.8.
- **Excluído como explicação isolada:** mera troca do puncture distinguido não produz o deslocamento de slope 0→4.

Sem alegação de novidade; trata-se de consequência explícita da ação já descrita na literatura.
