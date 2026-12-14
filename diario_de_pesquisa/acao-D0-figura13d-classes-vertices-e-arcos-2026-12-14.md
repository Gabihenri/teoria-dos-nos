# Ação de D₀ na parametrização levantada: classes de vértices e imagens de linhas — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** cálculo afim exato e leitura visual da Figura 13(d); identificação ponto a ponto dos dois arcos no quociente ainda não concluída.

## 1. Leitura direta da Figura 13

Foi inspecionada a página 1498 do artigo *Thin links and Conway spheres*, Figura 13(c–d), em PDF de alta resolução.

- A Figura 13(c) mostra os dois arcos pontilhados que parametrizam (S^2_{4,*}).
- A Figura 13(d) mostra o levantamento dessa parametrização ao recobrimento (mathbb R^2\setminusmathbb Z^2), com as regiões não adjacentes e suas pré-imagens sombreadas.
- A Figura 14(d), na página seguinte, mostra os lifts de (r_n(0)) e (s_{2n}(0)).
- O texto de §6.1 explicita que os punctures especiais são representados por quadrados marcados e que os arcos parametrizadores terminam nos vértices desses quadrados.

A fonte não identifica textualmente cada vértice por coordenadas; portanto, não atribuímos ainda rótulos individuais aos extremos dos dois arcos.

## 2. Ação exata no conjunto de vértices

Fixe
\[
D_0(x,y)=(x+2y,y).
\]
Um vértice de quadrado marcado tem coordenadas
\[
v=(m+\varepsilon_x/2,n+\varepsilon_y/2),
\quad m,n\in\mathbb Z,\quad
\varepsilon_x,\varepsilon_y\in\{\pm1\}.
\]
Logo
\[
D_0(v)-v=(2n+\varepsilon_y,0).
\]
Como (2n+\varepsilon_y) é ímpar, o deslocamento pertence à classe ((1,0)) em (mathbb Z^2/2mathbb Z^2).

A conclusão combinatória correta é: no quociente do conjunto de vértices pela rede de deck (2mathbb Z^2), (D_0) age por uma translação não trivial horizontal de ordem dois. Em particular, nenhum vértice dessa classe é fixado ponto a ponto por esse levantamento de (D_0).

Isso não determina, sem a escolha explícita dos extremos na Figura 13(c), qual extremo é levado a qual extremo, nem se os dois arcos são permutados ou cada arco é levado a um representante isotópico distinto.

## 3. Imagens de retas horizontais e verticais

Para uma reta horizontal (H_c={(x,c):x\in\mathbb R}),
\[
D_0(H_c)=H_c,
\]
pois (D_0(x,c)=(x+2c,c)), e a translação ao longo da própria reta não altera seu conjunto.

Para uma reta vertical (V_c={(c,y):y\in\mathbb R}),
\[
D_0(V_c)=\{(c+2y,y):y\in\mathbb R\},
\]
que é uma reta de inclinação (1/2) na convenção usual (y) versus (x) (equivalentemente, vetor diretor ((2,1))).

Assim, se uma família de lifts de arcos contém segmentos horizontais, seus suportes lineares são preservados como conjuntos; segmentos verticais, em geral, são inclinados pelo shear. A aplicação aos arcos parametrizadores concretos exige conferir quais segmentos da Figura 13(d) são os lifts dos arcos, e não confundir os limites das regiões sombreadas com os próprios arcos.

## 4. O que podemos e não podemos concluir

**Demonstrado pelo cálculo:**
- (D_0) preserva (mathbb Z^2), portanto preserva o conjunto dos punctures não especiais no recobrimento.
- (D_0) preserva o conjunto dos vértices semi-inteiros dos quadrados especiais.
- A ação sobre as classes de vértices módulo (2mathbb Z^2) é não trivial: deslocamento ((1,0)).
- Retas horizontais são preservadas como conjuntos; retas verticais são sheared.

**Ainda não demonstrado:**
- A imagem isotópica de cada um dos dois arcos pontilhados no quociente.
- A permutação exata dos extremos dos arcos.
- A bijeção dos geradores de uma cópia específica de (s_2(0)).
- A igualdade ou diferença das graduações, e qualquer valor para o shift absoluto.

O deslocamento de vértices é um dado de lift, não uma obstrução automática à isotopia dos arcos no quociente: para transformar esse dado em obstrução é necessário fixar endpoints, classes de caminhos e a ação do grupo de deck.

## 5. Referência primária e localização

A. Kotelskiy, L. Watson e C. Zibrowius, *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), 1467–1524, DOI 10.1112/S0010437X24007152.

- §5.1, Figura 13(c): parametrização por dois arcos pontilhados.
- §5.3, Figura 13(d): levantamento da parametrização.
- §6.1, p. 1501, texto após Figura 14: puncture especial como quadrados marcados; arcos terminam nos vértices.
- §6.1, Lema 6.1 e Corolário 6.4: (delta(x')-delta(x)=-2e(arphi)).

PDF: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf/thin-links-and-conway-spheres.pdf

## Conclusão

A análise da figura e o cálculo afim refinam o resultado anterior: (D_0) não fixa as classes dos vértices marcados, mas age nelas por uma translação horizontal não trivial de ordem dois. A ação nos suportes lineares também é explícita. A passagem desse cálculo para a imagem dos dois arcos no quociente continua pendente; não se deduz daqui invariância graduada nem shift nulo.
