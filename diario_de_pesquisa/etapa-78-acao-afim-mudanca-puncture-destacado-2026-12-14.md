# Etapa 78 — Ação afim ao mudar o puncture distinguido — 14/12/2026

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
A identificação de um desses pontos com o primeiro endpoint depende da parametrização escolhida; neste cálculo P0 é o distinguido.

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

A imagem da ação em GL(2,F2) é GL(2,F2), de ordem 6, isomorfo a S3. Isso é consistente com a ação sobre os três punctures diferentes do distinguido.

## 3. Mudança do puncture usado como origem

Agora escolhemos outro ponto t=(a,b) em E[2] como origem das coordenadas. A nova coordenada é y=x-t. Se a ação original é x↦Mx, então:
\[
y'=M(y+t)-t=My+(M-I)t.
\]
Portanto, a ação na nova carta é afim, não necessariamente linear:
\[
\boxed{y\longmapsto My+(M-I)t.}
\]

Para M1:
\[
(M_1-I)t=(0,a),
\quad
f_{1,t}(x,y)=(x,x+y+a).
\]
Para M2:
\[
(M_2-I)t=(b,0),
\quad
f_{2,t}(x,y)=(x+y+b,y).
\]
Todas as coordenadas e operações nesta seção são em F2.

Isso mostra precisamente como a fórmula muda quando se troca o puncture distinguido, mantendo a mesma transformação geométrica no toro e apenas mudando a origem da carta.

## 4. Tabela para os quatro possíveis punctures distinguidos

| Origem t | Gerador 1 | Gerador 2 |
|---|---|---|
| P0=(0,0) | (x,y)↦(x,x+y) | (x,y)↦(x+y,y) |
| P1=(1,0) | (x,y)↦(x,x+y+1) | (x,y)↦(x+y,y) |
| P2=(0,1) | (x,y)↦(x,x+y) | (x,y)↦(x+y+1,y) |
| P3=(1,1) | (x,y)↦(x,x+y+1) | (x,y)↦(x+y+1,y) |

Em cada linha, ambos os mapas fixam a origem (0,0) da nova carta, como devem fazer, pois t era o puncture escolhido como distinguido.

## 5. Interpretação e limites

Este cálculo resolve uma questão conceitual: quando o puncture distinguido muda, a representação dos geradores na carta centrada nesse puncture é conjugada por uma translação de 2-torção e aparece como ação afim.

Ele **não** identifica ainda qual P_i corresponde a T0, T1, B0 ou B1 nas figuras KWZ/kht++. Tampouco determina a isotopia da rotação de pi/2 usada para construir T_b. Para isso precisamos da identificação geométrica das posições e da orientação da parametrização.

Também é importante separar:
- a ação de SL(2,Z) no toro e sua redução em E[2];
- a ação em slopes racionais, dada por transformações de Möbius;
- a identificação de qual ponto de E[2] representa o primeiro endpoint;
- a transformação de marcação produzida pela rotação tridimensional do tangle.

O cálculo módulo 2 só detecta a permutação dos quatro punctures. Ele não determina a parte pura da classe de mapeamento nem a ação completa em slopes.

## 6. Teste contra a discrepância 0 versus 4

A translação de origem descrita acima não altera, por si só, a matriz linear M que atua nos vetores de homologia do toro; ela altera a expressão afim na coordenada dos punctures. Assim, a troca do puncture distinguido, isoladamente, não explica a mudança de slope 0 para 4.

A diferença 0→4 exige uma mudança efetiva na base de slopes (por exemplo, um twist ou outra reparametrização não trivial), ou uma convenção distinta já incorporada nas duas fontes. Não se pode atribuí-la apenas à escolha de origem em E[2].

## 7. Fontes

- Zibrowius, *On symmetries of peculiar modules*, Observation 3.2, ação de SL(2,Z) no recobrimento e puncture fixado: https://arxiv.org/abs/1909.04267
- Kotelskiy, Watson, Zibrowius, *Thin links and Conway spheres*, seção 3: https://doi.org/10.1112/S0010437X24007152

## 8. Classificação

- **Demonstrado algebricamente:** redução módulo 2 dos dois geradores.
- **Demonstrado algebricamente:** imagem GL(2,F2)≅S3 sobre os três punctures não distinguidos.
- **Demonstrado algebricamente:** fórmula afim para mudar o puncture escolhido como origem.
- **Não determinado:** correspondência entre P_i e endpoints kht++/KWZ.
- **Não determinado:** isotopia da rotação de pi/2 de §7.8.
- **Excluído como explicação isolada:** mera mudança de origem em E[2] não produz o deslocamento de slope 0→4.

Sem alegação de novidade; trata-se de consequência explícita da ação já descrita na literatura.
