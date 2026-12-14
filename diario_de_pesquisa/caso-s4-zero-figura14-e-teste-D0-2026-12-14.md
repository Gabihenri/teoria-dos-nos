# Caso s₄(0): leitura geométrica da Figura 14 e limite do teste de D₀ — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** representante de referência localizado; comparação de isotopia após D₀ ainda não concluída.

## 1. Fonte primária e definição efetiva

A seção 5.3 de Kotelskiy–Watson–Zibrowius, *Thin links and Conway spheres*, define, para cada (n\in\mathbb N), as curvas especiais (s_{2n}(0)) por meio de lifts (widetilde s_{2n}(0)) indicados na Figura 14(d). Os casos (n=1,2,3) aparecem na Figura 14(a)–(c). Portanto, (s_4(0)) é o caso (n=2), não uma curva escolhida independentemente: seu representante de referência é o desenho superior da Figura 14(b), e seu lift é o desenho superior da Figura 14(d).

A Figura 14(d) registra, no lift de (s_{2n}(0)), dois blocos marcados por (2n) punctures, com marcas especiais (quadrados no modelo do recobrimento) e não especiais (pontos) alternadas. Para (s_4(0)), cada bloco contém quatro punctures. A figura fornece a ordem e o padrão visual do representante, mas não uma parametrização por coordenadas, uma palavra em geradores de grupo fundamental ou uma lista de segmentos orientados.

Referência: A. Kotelskiy, L. Watson e C. Zibrowius, *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), §5.3, Figura 14, pp. 1500–1501. DOI: https://doi.org/10.1112/S0010437X24007152.

## 2. O que a linearidade realmente fornece

O texto afirma que cada componente de \(\widetilde{\mathrm{Kh}}(T)\) pode ser isotopada para uma vizinhança arbitrariamente pequena de uma reta de slope racional no recobrimento. Isso é uma afirmação de linearidade no sentido definido pelos autores: existência de um lift homotópico a uma reta apropriada. Não significa que a curva imersa desenhada seja literalmente uma reta, nem que a sua estrutura de imersão, ordem de cruzamentos ou parametrização seja dispensável.

A mesma seção define (s_{2n}(p/q)) como imagem de (s_{2n}(0)) pela ação de uma matriz \(\begin{psmallmatrix}q&r\\p&s\end{psmallmatrix}\) com (qs-pr=1). Para o slope zero, o estabilizador é não trivial; portanto, a descrição por slope, isoladamente, não identifica a órbita da curva sob todos os representantes matriciais. Isso é compatível com a cautela registrada no documento sobre o estabilizador de slope zero.

## 3. Aplicação formal de D₀ ao lift

Na convenção matricial do artigo, o elemento em estudo é
\[
D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix},
\qquad D_0(x,y)=(x+2y,y).
\]

A aplicação é explícita e pode ser aplicada ponto a ponto ao lift desenhado de \(s_4(0)\). Ela preserva a coordenada vertical e fixa os pontos do eixo \(y=0\). Também preserva o conjunto \(\mathbb Z^2\), pois
\[
(m,n)\longmapsto(m+2n,n).
\]
Esses fatos não provam que a curva levantada seja isotópica à sua imagem: os trechos da curva fora do eixo são deslocados, e a comparação deve ocorrer no plano puncturado, respeitando as marcas especiais e a projeção para \(S^2_{4,*}\).

## 4. O teste que falta para s₄

Para concluir ou refutar
\[
D_0(s_4(0))\simeq s_4(0),
\]
é necessário converter o traçado superior da Figura 14(d) em um representante combinatório inequívoco. O teste deve:

1. especificar os vértices/endpoints e os punctures atravessados ou contornados por cada trecho;
2. decompor o lift em caminhos orientados no plano puncturado;
3. aplicar \(D_0\) a cada caminho;
4. comparar a classe de homotopia livre e, separadamente, a regular homotopia da imersão;
5. registrar a ordem dos cruzamentos e a correspondência dos pontos de interseção com os dois arcos parametrizadores.

A figura publicada é suficiente para localizar o representante geométrico de referência, mas não fornece por si só coordenadas nem uma palavra formal pronta para executar os itens 2–5. Não se deve inventá-las por aproximação visual.

## 5. Consequências graduadas

Mesmo que a comparação geométrica não graduada resulte em isotopia, isso não determina a equivalência bigraduada. A fórmula
\[
\delta(x')-\delta(x)=-2e(\varphi)
\]
exige a identificação dos geradores correspondentes e dos domínios de conexão. Sem esses dados, não há cálculo legítimo do shift relativo ou absoluto.

## Conclusão

**Estabelecido pela fonte:** (s_4(0)) é o caso (n=2) da família especial; a Figura 14(b) dá seu representante no quatro-punctured sphere e a Figura 14(d) dá o lift de referência. O padrão de punctures e a ação linear de (D_0) estão identificados.

**Ainda em aberto:** a palavra/caminho combinatório exato do lift, a classe de homotopia de sua imagem por (D_0), a regular homotopia e qualquer equivalência bigraduada. A preservação do eixo horizontal, do conjunto de punctures e do slope zero não resolve esses pontos.

Este registro substitui inferências baseadas apenas no slope por um teste explícito centrado no representante (s_4(0)) da Figura 14.


## Atualização posterior — 14/12/2026

A conclusão desta nota de que a comparação geométrica de (D_0(s_4(0))) permanecia em aberto foi superada por uma prova de suporte disjunto, baseada na Figura 5(b) de *Cosmetic operations and Khovanov multicurves*. Ver [Fixação geométrica de s₄(0) pelo twist D₀](fixacao-geometrica-s4-zero-twist-D0-2026-12-14.md). A parte graduada continua em aberto.
