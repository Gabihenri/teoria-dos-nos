# Ação relativa no recobrimento toroidal para o twist horizontal — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** fórmula de ação no recobrimento estabelecida; classes relativas dos dois arcos ainda não codificadas numericamente.

## 1. Dado geométrico confirmado na fonte

A Figura 13(c) de Kotelskiy–Watson–Zibrowius mostra os dois arcos pontilhados que parametrizam a esfera quatro-pontuada para a construção de \(\widetilde{Kh}\). A Figura 13(d) mostra o recobrimento \(\mathbb R^2\setminus\mathbb Z^2\), e a §6.1 especifica que o puncture especial é representado por quadrados marcados, os outros punctures por pontos, e os arcos parametrizadores terminam nos vértices dos quadrados. A Figura 14(d) mostra os lifts de \(s_{2n}(0)\) e \(r_n(0)\), mas não fornece uma codificação algébrica dos dois arcos da Figura 13(c).

A ação do mapping class group é induzida pelo recobrimento duplo toroidal. Assim, para o twist horizontal em questão, a matriz é
\[
D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix}.
\]

## 2. Ação sobre caminhos relativos no toro

Considere o toro \(T^2=\mathbb R^2/\mathbb Z^2\), com o conjunto \(B\) dos quatro pontos de ramificação. A matriz \(D_0\) é identidade módulo 2, portanto fixa cada ponto de \(B\) no toro. Ela induz uma ação em
\[
H_1(T^2,B;\mathbb Z).
\]

Se \(\widetilde\alpha\) é um caminho levantado entre dois pontos de ramificação e escolhemos lifts dos extremos em \(\mathbb R^2\), escreva seu vetor de deslocamento como
\[
v=(x,y).
\]
A transformação linear leva o deslocamento a
\[
D_0v=(x+2y,y),
\]
e, portanto,
\[
D_0v-v=(2y,0).
\]
Como os extremos são pontos de ramificação, suas coordenadas são semi-inteiras módulo a rede; a diferença \(2y\) é compatível com uma translação inteira horizontal. A diferença entre as classes relativas é, assim, detectada pela classe de deck horizontal correspondente.

**Critério:** se, para o lift escolhido e com os extremos identificados de modo coerente, \(2y\ne0\), então a classe relativa do caminho muda sob \(D_0\). Isso obstrui homotopia relativa dos arcos na esfera. Se \(2y=0\), este teste não detecta mudança; não prova isotopia, pois pode haver informação não abeliana.

A formulação deve ser aplicada com cuidado: caminhos com extremidades em pontos de ramificação exigem fixar os lifts dos extremos e a convenção de deck transformations. Não se pode ler \(y\) apenas como uma coordenada visual sem essa escolha.

## 3. Relação com a fórmula de transvecção

No toro, a ação em homologia absoluta é exatamente
\[
(a,b)\longmapsto(a+2b,b).
\]
O termo adicional \(2b\) é a transvecção horizontal. Para um caminho relativo, a mesma diferença aparece como classe fechada horizontal quando os extremos são fixados no conjunto de ramificação. Isso dá uma versão computável da obstrução homológica: a componente vertical do deslocamento do lift controla a mudança horizontal.

No quociente quatro-pontuado, o core do twist separa dois punctures de dois punctures; sua classe é essencial. O cálculo no toro evita ambiguidades de sinais da fórmula de interseção no quociente, desde que se mantenham fixas as convenções de lift e orientação.

## 4. Limite atual e tarefa concreta

A fonte confirma os endpoints dos arcos nos vértices dos quadrados, mas não lista os vetores \((x_j,y_j)\) dos lifts dos dois arcos parametrizadores. A Figura 13(c) é esquemática e a Figura 13(d) apresenta os lifts da parametrização sem fornecer uma tabela de extremidades e escolhas de deck transformations.

Portanto, não atribuímos ainda valores a \(y_1,y_2\). A próxima etapa é reconstruir cada arco como caminho relativo no toro duplamente ramificado, fixar os lifts dos seus extremos e calcular \(2y_j\). Só depois será possível afirmar se o teste já prova que \(D_0(a_j)\) não é homotópico a \(a_j\).

## 5. Consequência para a graduação

Este cálculo decide apenas a classe topológica dos arcos. Não determina o shift absoluto de \(\delta\). Para isso, continuam necessários os domínios entre os geradores e suas medidas de Euler:
\[
\delta(x')-\delta(x)=-2e(\varphi).
\]
A identificação dos arcos no recobrimento é uma etapa anterior, não substitui o cálculo dos domínios nem dos rótulos dos diferenciais.

## Referência

Kotelskiy, A.; Watson, L.; Zibrowius, C., *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), pp. 1497–1501, Figuras 13(c)–(d), 14(d), DOI: 10.1112/S0010437X24007152.
