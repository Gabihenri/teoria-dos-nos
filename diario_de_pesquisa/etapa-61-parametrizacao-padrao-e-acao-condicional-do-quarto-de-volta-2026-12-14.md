# Etapa 61 — parametrização padrão e ação condicional do quarto de volta — 14/12/2026

**Estado:** parametrização padrão identificada e coordenada conceitualmente; ação em slopes calculada para a rotação padrão do plano; ainda não se demonstrou que a rotação usada na soma de \(T_b\) coincide, com as mesmas marcações, com essa rotação padrão.

## 1. Correção explícita da Etapa 60

A Etapa 60 afirmou que as Figuras 13(b) e 13(c) não poderiam ser usadas para \(T_{4_1}\) e \(T_b\), pois as curvas nelas desenhadas pertencem ao tangle pretzel \(P_{2,-3}\). Essa afirmação precisava de uma distinção:

- as curvas sólidas e tracejadas desenhadas são invariantes específicos de \(P_{2,-3}\);
- os dois arcos pontilhados são a parametrização padrão da esfera quatro-puncionada, e não uma parametrização exclusiva do pretzel.

O texto do Exemplo 5.4 diz que a identificação de \(S^2_{4,*}\) com \(\partial B^3\setminus\partial T\) é feita usando a parametrização de fronteira mostrada na Figura 13(a), e que a parametrização padrão é indicada pelos dois arcos pontilhados nas Figuras 13(b) e 13(c). Portanto, esses arcos podem ser usados como convenção de referência para outros tangles, desde que se declare a identificação da fronteira e o extremo distinguido. A Etapa 60 fica corrigida nesse ponto.

## 2. Dados primários recuperados

A Figura 13(a) mostra o tangle pretzel e a parametrização da sua fronteira. As Figuras 13(b) e 13(c) mostram a esfera quatro-puncionada no modelo plano, com os dois arcos pontilhados. O Exemplo 5.4 esclarece que essa é a parametrização padrão da superfície.

O Teorema 5.2 afirma a equivariância dos invariantes \(\widetilde{\mathrm{Kh}}\) e \(\widetilde{\mathrm{BN}}\) sob a ação de \(\operatorname{Mod}(S^2_4)\). O texto da seção 7 também descreve a ação do grupo de classes de mapeamento no recobrimento plano \(\mathbb R^2\setminus\mathbb Z^2\), gerado por dois cisalhamentos do plano.

## 3. Modelo linear da rotação padrão de 90 graus

Fixemos no recobrimento plano a orientação usual: eixo \(x\) para a direita e eixo \(y\) para cima. Um slope \(p/q\) é representado pelo vetor primitivo
\[
v_{p/q}=\begin{pmatrix}q\\p\end{pmatrix},
\]
de modo que a reta de slope zero é horizontal e a de slope \(p/q\) tem direção \((q,p)\). Essa convenção concorda com a parametrização por matrizes descrita na literatura: uma matriz
\[
A=\begin{pmatrix}q&r\\p&s\end{pmatrix},\qquad qs-pr=1,
\]
leva a reta horizontal à reta de slope \(p/q\).

A rotação anti-horária de 90 graus no plano é representada por
\[
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
Logo,
\[
Jv_{p/q}=\begin{pmatrix}-p\\q\end{pmatrix}.
\]
Se \(p\ne0\), o novo slope é a razão da segunda coordenada pela primeira:
\[
\boxed{\quad p/q\longmapsto -q/p=-1/(p/q).\quad}
\]
Os casos-limite são \(0\mapsto\infty\) e \(\infty\mapsto0\). Como \(J^2=-I\), sua classe em \(\operatorname{PSL}(2,\mathbb Z)\) tem ordem dois.

A rotação horária produz \(J^{-1}=-J\), que representa a mesma classe projetiva em \(\operatorname{PSL}(2,\mathbb Z)\). Portanto, a ação projetiva de uma rotação padrão de 90 graus é
\[
[s]\longmapsto[-1/s].
\]

## 4. Limite lógico: não identificar ainda essa matriz com a rotação de T_b

O cálculo acima é uma consequência exata da rotação de 90 graus no plano de coordenadas escolhido. Contudo, a frase da seção 7.8 — uma das cópias de \(T_{4_1}\) é rotacionada por \(\pi/2\) antes da soma de tangles — não especifica textualmente:
- o eixo físico da rotação no modelo tridimensional;
- a orientação da parametrização de cada esfera de fronteira;
- qual dos quatro extremos é identificado com o puncture especial \(*\) em cada cópia;
- se a identificação da fronteira da soma preserva ou inverte a orientação dos arcos parametrizadores.

Assim, \(s\mapsto-1/s\) é o candidato rigoroso para a rotação padrão de 90 graus no modelo plano, mas ainda não está demonstrado que seja a ação efetiva da operação de soma usada para construir \(T_b\). Não aplicamos essa transformação aos slopes de \(T_{4_1}\) para afirmar que recuperamos os dados de \(T_b\).

## 5. Consequência para a próxima reconstrução

A parametrização padrão está agora disponível como estrutura de referência. A próxima tarefa não é procurar outra parametrização: é construir uma identificação marcada para cada cópia de \(T_{4_1}\) na soma:
1. marcar os quatro extremos de cada cópia;
2. marcar o extremo distinguido \(*\);
3. transportar os dois arcos parametrizadores pela rotação;
4. identificar os extremos que são colados na soma;
5. comparar a orientação induzida nos dois modelos de fronteira.

Somente após esse transporte será possível decidir se a ação efetiva é \(J\), \(J^{-1}\), uma conjugada de \(J\) pelas marcações escolhidas, ou uma composição com a reflexão/mirror da convenção de colagem.

## 6. Fontes primárias

A. Kotelskiy, L. Watson e C. Zibrowius, “Thin links and Conway spheres”, *Compositio Mathematica* 160 (2024), 1467–1524, DOI 10.1112/S0010437X24007152:
- Figura 13(a) e Exemplo 5.4, p. 1498: parametrização da fronteira e dois arcos pontilhados padrão;
- Teorema 5.2, p. 1498: equivariância sob \(\operatorname{Mod}(S^2_4)\);
- seção 7, p. 1501: ação do grupo de classes de mapeamento no recobrimento plano por cisalhamentos;
- Tabela 1, p. 1512: diagrama e dados de \(T_{4_1}\);
- Tabela 2, p. 1519 e seção 7.8: diagrama de \(T_b\) e construção como soma de duas cópias de \(T_{4_1}\), com uma rotacionada por \(\pi/2\).

## 7. Classificação e ressalvas

- **Fato textual:** a parametrização por dois arcos pontilhados é a parametrização padrão de \(S^2_{4,*}\).
- **Fato algébrico demonstrado:** no modelo plano com eixos fixados, a rotação anti-horária de 90 graus age por \(J\) e envia slopes \(s\) a \(-1/s\).
- **Não demonstrado:** a identificação da rotação tridimensional da construção de \(T_b\) com essa ação linear sem conjugação.
- **Não demonstrado:** a correspondência dos rótulos de perfurações A3, B2, C2, C3, D2, E2 e E3 com os quatro extremos do modelo publicado. São sete rótulos de trabalho cuja origem geométrica ainda precisa ser recuperada.

Pesquisa em andamento; sem alegação de originalidade ou prioridade; bibliografia preliminar. Esta trilha pertence exclusivamente ao estudo de teoria dos nós.
