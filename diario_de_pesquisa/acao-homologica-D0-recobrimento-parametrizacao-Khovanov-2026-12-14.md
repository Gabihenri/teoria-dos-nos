# Ação homológica de D₀ no recobrimento e limite do cálculo dos arcos — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** cálculo linear demonstrado; ação nos arcos parametrizadores Khovanov ainda não determinada.

## 1. Matriz e ação em homologia

A matriz que define o twist é
\[
D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix},
\qquad D_0(x,y)=(x+2y,y).
\]
No toro de recobrimento, com base homológica \(e_x=(1,0)\), \(e_y=(0,1)\), a ação é
\[
D_{0*}(e_x)=e_x,\qquad D_{0*}(e_y)=e_y+2e_x.
\]
Equivalentemente, para uma classe de deslocamento \((a,b)\in H_1(T^2;\mathbb Z)\),
\[
(a,b)\longmapsto(a+2b,b).
\]
O cálculo é simplesmente a multiplicação da matriz por vetores-coluna.

Além disso, \(D_0\equiv I\pmod 2\). Portanto, a ação induzida nos quatro pontos de 2-torção do toro é trivial. Isso é compatível com a descrição da ação no quociente quatro-pontuado que fixa os punctures marcados.

## 2. Consequência e limite

O cálculo distingue duas afirmações:
- a classe horizontal é fixa;
- uma classe com componente vertical não nula, em geral, não é fixa como classe homológica: seu deslocamento horizontal muda por \(2b\).

Isso é relevante para caminhos relativos usados na parametrização, mas ainda não calcula a ação nos dois arcos pontilhados de Khovanov. Para fazer esse cálculo é necessário:
1. identificar, na Figura 13(c), os arcos propriamente ditos, seus endpoints e suas classes relativas;
2. levantar cada arco ao recobrimento correto \(\mathbb R^2\setminus\mathbb Z^2\), respeitando os vértices dos quadrados que representam o puncture especial;
3. aplicar \(D_0\) aos caminhos levantados e comparar as classes relativas com os arcos originais, permitindo apenas transformações de deck justificadas;
4. distinguir homologia relativa de homotopia relativa: igualdade homológica é necessária, mas não suficiente para isotopia dos arcos.

A Figura 13(d/e) sombreia faces e pré-imagens de faces. A seção 5.3 afirma isso explicitamente; não se deve identificar essas regiões sombreadas com os arcos parametrizadores. A seção 6.1 informa que os arcos terminam nos vértices dos quadrados, mas não fornece em texto as classes relativas dos arcos.

## 3. Relação com a graduação

O artigo estabelece, para um domínio de conexão efetivamente identificado,
\[
\delta(x')-\delta(x)=-2e(\varphi).
\]
Logo, depois de obter a ação dos arcos e a correspondência de geradores, o próximo cálculo deve comparar os domínios correspondentes e suas medidas de Euler. A matriz em homologia, sozinha, não determina \(e(\varphi)\) nem o shift absoluto.

## 4. Conclusões classificadas

**Demonstrado**
- A ação matricial no recobrimento é \((a,b)\mapsto(a+2b,b)\).
- \(D_0\) fixa a classe horizontal e modifica a classe vertical por \(2e_x\).
- \(D_0\equiv I\pmod 2\), portanto fixa os quatro pontos de 2-torção.

**Ainda não demonstrado**
- As classes relativas exatas dos dois arcos Khovanov.
- Se cada arco é homotópico a sua imagem por \(D_0\), relativamente aos endpoints.
- A bijeção de geradores e a correspondência dos domínios.
- A preservação das diferenças de graduação e o shift absoluto.

## 5. Fonte

A. Kotelskiy, L. Watson e C. Zibrowius, *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), §5.3, Figura 13 e §6.1, Figura 14.
https://doi.org/10.1112/S0010437X24007152

A ação da matriz no recobrimento é um cálculo direto; a interpretação geométrica dos arcos deve seguir as Figuras 13(c–e) e a descrição textual das seções citadas.
