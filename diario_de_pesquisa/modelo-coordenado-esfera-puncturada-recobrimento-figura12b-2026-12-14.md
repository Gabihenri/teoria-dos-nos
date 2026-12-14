# Modelo coordenado da esfera puncturada e levantamento duplo da Figura 12(b) — 14/12/2026

**Estado:** normalização geométrica da fonte primária estabelecida; modelo de cobertura branqueada identificado; base meridiana abstrata explicitada; palavras \(\alpha_1,\alpha_2\) continuam não definidas na fonte e não são inventadas.

## 1. Identificação coordenada dos quatro punctures

Lewark–Zibrowius, seção 5.2, p. 272, especificam a identificação omitida na leitura inicial da figura. Os quatro punctures da Figura 12(b) são colocados nos pontos
\[
P=\{\pm e^{\pm i\pi/4}\}\subset S^1\subset\mathbb C\subset\mathbb C\cup\{\infty\}=S^2.
\]
O puncture especial é o extremo superior esquerdo, isto é,
\[
p_*=-e^{-i\pi/4}=e^{3i\pi/4}.
\]
Os três punctures não especiais são
\[
p_1=e^{i\pi/4},\qquad p_2=e^{-i\pi/4},\qquad p_3=-e^{i\pi/4}=e^{5i\pi/4},
\]
onde esta numeração é uma convenção nossa, não dos autores. Em coordenadas cartesianas:
\[
p_* =(-\tfrac{1}{\sqrt2},\tfrac{1}{\sqrt2}),\quad
p_1=(\tfrac{1}{\sqrt2},\tfrac{1}{\sqrt2}),\quad
p_2=(\tfrac{1}{\sqrt2},-\tfrac{1}{\sqrt2}),\quad
p_3=(-\tfrac{1}{\sqrt2},-\tfrac{1}{\sqrt2}).
\]
A identificação com \(\partial B^3\setminus\partial T\) é a identidade no círculo \(S^1\times\{0\}\); estende-se de modo que o interior do disco unitário no plano complexo corresponde à parte frontal da esfera, com coordenada \(z>0\). A escolha do puncture especial é a extremidade superior esquerda do tangle, exatamente como indicado pelos autores.

## 2. O que a parametrização codifica no recobrimento

A p. 281, seção 6.3, fixa o recobrimento duplo ramificado
\[
T^2\longrightarrow S^2_{4,*}
\]
com pontos de ramificação nos quatro punctures. O toro é visto como o quociente de \(\mathbb R^2\) por translações inteiras; o recobrimento universal do toro é \(\mathbb R^2\), e a pré-imagem do conjunto de ramificação é a rede \(\mathbb Z^2\). Assim, o plano perfurado relevante é
\[
\mathbb R^2\setminus\mathbb Z^2.
\]

A convenção de Lewark–Zibrowius é:
- o arco esquerdo da parametrização, associado ao vértice \(\bullet\), levanta-se em retas verticais;
- o outro arco, superior, associado ao vértice \(\circ\), levanta-se em retas horizontais.

Isso é uma informação geométrica substancial: a parametrização não é apenas um desenho de cortes; ela determina coordenadas de levantamento que permitem codificar curvas por inclinações e por representantes peg-board. Para curvas racionais \(a_{p/q}\), o levantamento suficientemente pequeno é um segmento reto de inclinação \(p/q\) conectando dois punctures não especiais (Definição 6.5, p. 281).

## 3. Base meridiana: convenção explícita independente

Para registrar uma base de \(\pi_1\), fixamos agora, apenas para o nosso modelo, o ponto-base
\[
x_0=0\in\mathbb C\setminus P.
\]
Escolhemos quatro caminhos radiais \(r_*,r_1,r_2,r_3\) de \(0\) aos quatro punctures, com pequenos ajustes perto das extremidades para evitar os demais punctures. Para cada \(p_j\), um meridiano \(m_j\) é o laço baseado em \(0\) que percorre \(r_j\), dá uma volta positiva em torno de um pequeno círculo centrado em \(p_j\), e retorna por \(r_j^{-1}\).

O grupo é livre de posto três:
\[
\pi_1(S^2\setminus P,x_0)\cong F_3.
\]
Uma escolha de três meridianos, por exemplo \((m_1,m_2,m_3)\), é uma base livre; o quarto é determinado pela relação esférica, cuja escrita ordenada depende da convenção de caminhos-base e da composição de laços. Para evitar ambiguidade, a ordem exata dos fatores só será fixada depois de desenharmos os caminhos-base sem interseções e registrarmos a convenção de leitura (da direita para a esquerda ou da esquerda para a direita).

**Limite da construção:** os caminhos radiais acima definem uma base meridiana válida, mas não são os dois arcos cinzentos da parametrização. Estes últimos têm ambas as extremidades no puncture removido \(p_*\), portanto não são, sem acrescentar caminhos de conexão e uma convenção de truncamento, laços baseados em \(x_0\). Não se pode simplesmente chamá-los \(\alpha_1,\alpha_2\) e escrever palavras de \(F_3\).

## 4. Estatuto de \(\alpha_1,\alpha_2\)

A fonte primária não usa os nomes \(\alpha_1,\alpha_2\) para os arcos parametrizadores nem lhes atribui classes em \(\pi_1\). Para prosseguir legitimamente, precisamos definir em nosso diagrama o que cada \(\alpha_i\) denota: (i) um dos arcos cinzentos truncado junto a \(p_*\), (ii) um caminho fechado obtido com arcos de conexão, ou (iii) um subarco de uma curva imersa \(\gamma\) entre interseções com a parametrização. Essas três possibilidades são objetos diferentes. A palavra em \(F_3\) só se aplica à segunda, depois de fixadas as conexões e a orientação.

## 5. Consequência para o programa

A geometria da fonte agora está coordenada e compatível com a convenção de cobertura usada adiante no artigo. O próximo passo técnico será desenhar um sistema de caminhos-base explícito e um esquema dos dois arcos parametrizadores, e então definir os laços \(\alpha_i\) se isso corresponder ao objeto que a investigação pretende nomear. Separadamente, podemos rastrear os subarcos da curva azul da Figura 12(a) no quiver embutido e obter os rótulos dos diferenciais \(b_\alpha\). Não confundir essa leitura com palavras meridianas.

## 6. Fonte e ressalvas

L. Lewark e C. Zibrowius, “Rasmussen invariants of Whitehead doubles and other satellites”, *J. reine angew. Math.* 816 (2024), 241–296, DOI 10.1515/crelle-2024-0061: Figura 12(b), pp. 271–272; identificação com os extremos do tangle, seção 5.2, p. 272; recobrimento e convenção vertical/horizontal, seção 6.3, p. 281, especialmente Definições 6.3–6.5.

Estudo em andamento; sem alegação de originalidade ou prioridade; bibliografia preliminar. A numeração \(p_1,p_2,p_3\), o ponto-base e os meridianos são convenções de trabalho deste estudo, não notação atribuída aos autores.
