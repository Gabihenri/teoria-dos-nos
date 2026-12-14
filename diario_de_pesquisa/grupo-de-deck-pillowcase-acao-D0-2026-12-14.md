# Grupo de deck do modelo pillowcase e ação de D₀ — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** cálculo algébrico demonstrado no modelo pillowcase; não determina sozinho a isotopia relativa dos arcos parametrizadores.

## 1. O recobrimento

O modelo padrão da esfera quatro-pontuada é o quociente do toro por sua involução hiperbólica:
\[
S^2_{4,*}\cong
\bigl(\mathbb R^2/(2\mathbb Z)^2\bigr)/(z\sim-z),
\]
com os quatro pontos de ramificação removidos. A pré-imagem desses quatro pontos é a rede \(\mathbb Z^2\), de modo que o espaço de cobertura pode ser escrito como
\[
\mathbb R^2\setminus\mathbb Z^2.
\]

O grupo de deck é gerado por
\[
T_{(2m,2n)}(x,y)=(x+2m,y+2n),
\qquad (m,n)\in\mathbb Z^2,
\]
e
\[
J(x,y)=(-x,-y).
\]
A ação é livre no espaço com a rede removida. O quociente é a esfera com quatro punctures.

## 2. A matriz D₀ preserva o grupo de deck

Considere
\[
D_0(x,y)=(x+2y,y).
\]
Para qualquer vetor de translação \((2m,2n)\),
\[
D_0(2m,2n)=(2m+4n,2n)\in(2\mathbb Z)^2.
\]
Como \(D_0\) tem determinante 1, sua inversa também preserva \((2\mathbb Z)^2\). Além disso,
\[
D_0\circ J=J\circ D_0,
\]
pois toda transformação linear comuta com a involução central. Portanto, \(D_0\) normaliza (na verdade, preserva) o grupo de deck e induz uma transformação bem definida no quociente pillowcase.

## 3. Ação nos quatro punctures

Os punctures correspondem às classes de \(\mathbb Z^2/(2\mathbb Z)^2\), com a identificação por \(z\sim-z\). Como
\[
D_0(x,y)=(x+2y,y)\equiv(x,y)\pmod{2},
\]
cada classe de puncture é fixa. Em particular, a classe marcada como puncture especial é preservada.

Esse fato também mostra por que não se deve confundir a fixação dos punctures com a fixação ponto a ponto dos arcos parametrizadores: a ação nos caminhos entre os punctures pode ser não trivial.

## 4. Efeito em classes de deslocamento

No toro,
\[
(a,b)\longmapsto(a+2b,b).
\]
Logo, a classe horizontal é fixa, enquanto uma classe com componente vertical não nula recebe uma contribuição horizontal. Esse cálculo é compatível com a ação no recobrimento e fornece um teste necessário para qualquer classe relativa de caminho que venha a ser identificada.

## 5. O que ainda não decorre

A preservação do grupo de deck e a fixação dos quatro punctures não determinam:
- as classes relativas dos dois arcos pontilhados de Khovanov;
- a homotopia relativa dos arcos com suas imagens;
- a permutação dos vértices específicos dos quadrados usados para representar o puncture especial;
- a correspondência de geradores ou os domínios de conexão;
- a graduação e o shift absoluto.

A matriz linear envia quadrados locais em paralelogramos. A comparação com os quadrados escolhidos na figura exige uma isotopia local adicional, que não deve ser presumida como identidade nos vértices.

## 6. Conclusão

**Demonstrado:** o grupo de deck do modelo pillowcase é \((2\mathbb Z)^2\rtimes\langle J\rangle\), com \(J(x,y)=(-x,-y)\), e \(D_0\) induz uma transformação bem definida no quociente, fixando as quatro classes de punctures.

**Em aberto:** a ação de \(D_0\) nos dois arcos parametrizadores e a comparação graduada. O resultado presente fornece o grupo correto no qual essa comparação deve ser feita, mas não a substitui.

## Referência

Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, §5.3, Figuras 13–14 e §6.1. A descrição textual identifica o recobrimento como \(\mathbb R^2\setminus\mathbb Z^2\), com punctures especiais representados por quadrados.
https://doi.org/10.1112/S0010437X24007152
