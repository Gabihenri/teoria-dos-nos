# Auditoria da fórmula relativa no recobrimento — twist horizontal — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** fórmula corrigida e justificada; aplicação numérica aos arcos da Figura 13(c) pendente.

## 1. O que a Figura 13 efetivamente permite afirmar

A Figura 13(c) mostra a parametrização pontilhada usada para identificar a esfera quatro-pontuada com o modelo de fronteira do tangle. A Figura 13(d)–(e) mostra o levantamento dessa parametrização ao plano perfurado. O texto da §6.1 acrescenta que os arcos terminam nos vértices dos quadrados que representam o puncture especial. A figura, porém, é o exemplo do tangle pretzel \(P_{2,-3}\); não é uma tabela de coordenadas dos arcos para todos os modelos nem fornece diretamente os vetores de deslocamento dos dois arcos.

A descrição do recobrimento e a ação matricial do mapping class group são dadas na §5.3: o recobrimento duplo é \(T^2\to S^2_{4,*}\), e o isomorfismo \(\operatorname{Mod}(T^2)\cong SL(2,\mathbb Z)\) induz a ação em \(\operatorname{Mod}(S^2_{4,*})\).

## 2. Derivação correta da ação em homologia relativa

Seja \(B\subset T^2\) o conjunto dos quatro pontos de ramificação e seja \(D\) o automorfismo linear do toro induzido por
\[
D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix}.
\]
Como \(D_0\equiv I\pmod 2\), ele fixa pontualmente os quatro pontos de \(B\) no toro \(\mathbb R^2/\mathbb Z^2\). Portanto, age em \(H_1(T^2,B;\mathbb Z)\).

Considere um caminho relativo \(\alpha\) de \(p\in B\) a \(q\in B\). Escolha um levantamento \(\widetilde\alpha\) com extremos \(P,Q\in\mathbb R^2\), e escreva
\[
v=Q-P=(x,y).
\]
Para comparar \(D(\alpha)\) com \(\alpha\) como caminhos com os mesmos extremos no toro, escolha o levantamento de \(D(\alpha)\) cujo ponto inicial é novamente \(P\). Seu ponto final é
\[
D(Q)-D(P)+P.
\]
A diferença entre esse ponto final e \(Q\) é
\[
(D(Q)-D(P)+P)-Q=(D-I)(Q-P)=(2y,0).
\]
Como \(p,q\) são pontos de ramificação e \(D\) os fixa no toro, essa diferença é um vetor da rede \(\mathbb Z^2\). A diferença de cadeias \(D(\alpha)-\alpha\) é fechada e representa precisamente a classe de deck horizontal correspondente a esse vetor.

Assim, sob essas convenções,
\[
D_*[\alpha]-[\alpha]=(2y,0)\in H_1(T^2;\mathbb Z)
\]
via a inclusão \(H_1(T^2;\mathbb Z)\to H_1(T^2,B;\mathbb Z)\).

Como a inclusão é injetiva (a aplicação \(H_1(T^2)\to H_1(T^2,B)\) é injetiva na sequência exata do par, pois \(H_1(B)=0\)), se \(2y\ne0\), a classe relativa muda. Logo os caminhos não são homólogos, e portanto não são homotópicos relativamente às extremidades.

## 3. O que o critério não afirma

- O valor de \(y\) depende do caminho levantado e das escolhas coerentes dos lifts das extremidades; não pode ser lido de uma curva de multicurva diferente.
- Se \(2y=0\), a diferença em homologia relativa é zero, mas isso não implica homotopia: o grupo fundamental pode detectar uma diferença não abeliana.
- O cálculo acima é no toro duplamente ramificado. Para usá-lo nos arcos pontilhados, é necessário confirmar que cada arco é representado pelo caminho relativo escolhido e que a ação matricial adotada corresponde ao mesmo lift do mapping class.
- A conclusão topológica sobre os arcos não determina a graduação Khovanov. Esta exige os domínios de conexão e suas medidas de Euler.

## 4. Aplicação concreta ainda não fechada

A leitura da Figura 13 permite localizar a parametrização e suas extremidades especiais, mas não fornece os dados combinatórios necessários para declarar os vetores \(v_1,v_2\) dos dois arcos. Não atribuímos valores a \(y_1,y_2\) sem reconstruir os caminhos no toro com os lifts dos extremos fixados.

O cálculo seguinte deve ser feito por uma tabela explícita:
\[
\begin{array}{c|c|c|c}
\text{arco}&P_j&Q_j&2(Q_{j,2}-P_{j,2})\\
a_1&\cdots&\cdots&\cdots\\
a_2&\cdots&\cdots&\cdots
\end{array}
\]
A última coluna é o vetor horizontal de deck que mede a diferença relativa. Se for não nula, a obstrução homológica está provada para aquele arco.

## 5. Referências

Kotelskiy, A.; Watson, L.; Zibrowius, C., *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), §5.3, Figura 13(d)–(e), §6.1, DOI: 10.1112/S0010437X24007152.
