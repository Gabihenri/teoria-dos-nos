# Escala do recobrimento e critério de rede para os arcos Khovanov — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** identificação de coordenadas e critério demonstrados; deslocamentos dos dois arcos concretos ainda não determinados.

## 1. Duas apresentações coordenadas do mesmo toro

Há uma diferença de escala que precisa ficar explícita ao comparar o cálculo de homologia relativa com as Figuras 13–14 de *Thin links and Conway spheres*.

No cálculo anterior, usamos
\[
T^2=\mathbb R^2/\mathbb Z^2,\qquad
B=\{(0,0),(1/2,0),(0,1/2),(1/2,1/2)\}.
\]
Na apresentação gráfica do artigo, o recobrimento intermediário é desenhado no plano \(\mathbb R^2\setminus\mathbb Z^2\), com o puncture especial representado por quadrados marcados e os outros punctures por pontos da rede. A escala gráfica correspondente para o toro é
\[
T^2_{\rm art}=\mathbb R^2/(2\mathbb Z)^2,
\]
com os quatro pontos de ramificação representados pelas quatro classes de paridade da rede \(\mathbb Z^2/(2\mathbb Z)^2\).

As coordenadas estão relacionadas por
\[
(X,Y)=(2x,2y).
\]
A matriz não muda sob essa dilatação:
\[
D_0(X,Y)=(X+2Y,Y).
\]
Portanto, os dois modelos são compatíveis, mas os vetores de deslocamento numérico diferem por um fator 2 quando expressos nas respectivas coordenadas.

## 2. Critério para um arco no modelo do artigo

Seja \(\alpha\) um dos arcos parametrizadores, e escolha um levantamento no plano com extremos
\[
P=(P_1,P_2),\qquad Q=(Q_1,Q_2).
\]
Alinhe o início do levantamento de \(D_0(\alpha)\) com \(P\). O extremo final transformado é
\[
D_0(Q)-D_0(P)+P.
\]
A diferença em relação a \(Q\) é
\[
(D_0-I)(Q-P)=\bigl(2(Q_2-P_2),0\bigr).
\]
Como os extremos são vértices de quadrados no desenho do artigo, suas coordenadas pertencem à rede inteira. Assim, \(Q_2-P_2\in\mathbb Z\), e o deslocamento é uma translação horizontal par, isto é, um elemento do grupo de deck \(2\mathbb Z^2\) do recobrimento do toro puncturado.

Em unidades do gerador horizontal do grupo de deck, a obstrução é
\[
\boxed{\nu(\alpha)=Q_2-P_2.}
\]
Se \(\nu(\alpha)\ne0\), a classe relativa do arco muda por \(\nu(\alpha)\) voltas horizontais. Se \(\nu(\alpha)=0\), este teste homológico não detecta mudança; não se conclui homotopia.

## 3. O que as Figuras 13(d) e 14(d) permitem concluir

A Figura 13(d) mostra a parametrização levantada e identifica os extremos dos arcos com vértices dos quadrados do puncture especial. A Figura 14(d) mostra os lifts das curvas \(s_{2n}(0)\) e \(r_n(0)\), com os punctures não especiais como pontos da rede e o puncture especial como quadrados marcados.

Essas figuras estabelecem a convenção geométrica e a escala da rede. Porém, a Figura 14(d) não desenha os arcos parametrizadores sobre os lifts de \(s_{2n}(0)\), e a Figura 13(d) é uma ilustração esquemática para \(P_{2,-3}\). Não se pode extrair dela, sem uma reconstrução da identificação entre as cartas, o valor de \(Q_2-P_2\) para cada arco abstrato da parametrização.

## 4. Consequência metodológica

O próximo cálculo não deve começar por contar cruzamentos visuais do arco com o anel. Deve primeiro fixar:
1. qual vértice da rede é o lift inicial de cada arco;
2. qual vértice é o lift final escolhido;
3. a identificação desses extremos com os três punctures não especiais da esfera;
4. a classe de deck associada à translação horizontal produzida pelo twist.

Só então podemos avaliar \(\nu(a_1)\) e \(\nu(a_2)\). A escolha de outro lift do caminho altera ambos os extremos pela mesma translação e não altera \(Q_2-P_2\), desde que a escolha seja coerente.

## 5. Conclusão e limites

**Demonstrado:** o modelo normalizado do cálculo anterior e o modelo de rede das figuras diferem por dilatação de fator 2; a ação do twist é a mesma matriz; o deslocamento relativo de um arco é \(2(Q_2-P_2)\), que corresponde a \(Q_2-P_2\) geradores horizontais de deck no modelo do artigo.

**Não demonstrado:** os valores de \(\nu(a_1)\) e \(\nu(a_2)\) para os dois arcos parametrizadores efetivos. Também não se obtém ainda qualquer shift absoluto de graduação Khovanov.

## Referência

Kotelskiy, A.; Watson, L.; Zibrowius, C., *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), §5.3, Figura 13(d)–(e), Figura 14(d), §6.1, DOI: 10.1112/S0010437X24007152.
