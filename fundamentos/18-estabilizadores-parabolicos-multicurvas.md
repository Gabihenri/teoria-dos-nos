# Estabilizadores parabólicos de componentes de multicurvas e limites da obstrução por inclinações

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** fato publicado incorporado; consequências algébricas demonstradas. Não se afirma realização geométrica no tangle.

## 1. Fato publicado que altera a estratégia

Kotelskiy–Lidman–Moore–Watson–Zibrowius, *Cosmetic operations and Khovanov multicurves*, seção 2.4, Figura 5 e texto associado, observam explicitamente que as curvas de tipo racional \(\mathbf r_n(0)\) são invariantes sob o Dehn twist que envolve os dois pontos inferiores da esfera quatro-pontuada.

Denote esse twist por \(\tau_0\), escolhendo a convenção de inclinação em que ele fixa \(0\). Na ação
\[
\operatorname{Mod}(S^2_{4,*})\cong PSL(2,\mathbb Z),
\]
\(\tau_0\) é um elemento parabólico não trivial. Portanto
\[
\tau_0(\mathbf r_n(0))=\mathbf r_n(0),
\qquad
\langle\tau_0\rangle\cong\mathbb Z
\subseteq
\operatorname{Stab}_G(\mathbf r_n(0)).
\]

Por conjugação, para qualquer inclinação racional \(x\), a componente \(\mathbf r_n(x)\) possui um estabilizador parabólico conjugado:
\[
\langle\tau_x\rangle\cong\mathbb Z.
\]
O mesmo fenômeno decorre para componentes especiais \(\mathbf s_{2n}(x)\) quando a curva-base \(\mathbf s_{2n}(0)\) é preservada pelo twist correspondente; essa extensão deve ser conferida componente a componente e não é assumida aqui.

## 2. Distinção essencial: estabilizador de componente, de multicurva e de tangle

Há três grupos diferentes:
\[
\operatorname{Stab}_G(C),\qquad
\operatorname{Stab}_G(\mathcal I(T)),\qquad
\operatorname{Stab}_G(T).
\]
Se \(\mathcal I\) é natural, então
\[
\operatorname{Stab}_G(T)
\subseteq
\operatorname{Stab}_G(\mathcal I(T)).
\]
A inclusão pode ser estrita. Uma simetria da multicurva é apenas uma condição necessária para que o tangle seja estabilizado; não constrói uma isotopia do tangle.

O fato publicado sobre \(\mathbf r_n(0)\) demonstra que a obstrução baseada em uma única inclinação pode deixar passar um subgrupo infinito. Não demonstra que o tangle que produz essa componente tenha estabilizador infinito.

## 3. Interseção de estabilizadores parabólicos

Se \(x,y\in\mathbb QP^1\), \(x\ne y\), então os estabilizadores parabólicos que fixam individualmente \(x\) e \(y\) têm interseção trivial:
\[
\operatorname{Stab}_G(x)\cap\operatorname{Stab}_G(y)=\{1\}.
\]
Logo, se duas componentes de inclinações distintas forem individualmente reconhecíveis e a ação sobre cada uma obrigar a preservar sua inclinação, a multicurva tem estabilizador trivial.

Se as componentes puderem ser permutadas, o estabilizador da multicurva injeta em \(S_2\), e só pode ser trivial ou de ordem dois, como no Fundamento XVII.

Em contraste, se todas as componentes reconhecidas têm a mesma inclinação \(x\), a obstrução por inclinação permite o grupo parabólico \(\operatorname{Stab}_G(x)\cong\mathbb Z\). Outras decorações, graduações, sistemas locais ou componentes adicionais podem reduzi-lo, mas isso precisa ser verificado.

## 4. Critério algébrico útil para uma multicurva finita

Considere uma multicurva finita
\[
\mathcal C=\{C_1,\ldots,C_m\}
\]
cujas componentes são identificadas por assinaturas preservadas pela ação. Suponha que cada componente \(C_i\) tenha inclinação \(x_i\), e que o estabilizador de cada componente esteja contido no estabilizador parabólico de \(x_i\).

- Se duas componentes individualmente identificadas têm inclinações distintas, então \(\operatorname{Stab}_G(\mathcal C)=\{1\}\).
- Se todas as inclinações coincidem em \(x\), então \(\operatorname{Stab}_G(\mathcal C)\subseteq\operatorname{Stab}_G(x)\cong\mathbb Z\).
- Se há duas inclinações distintas, mas componentes permutáveis, a ação sobre o conjunto de inclinações fornece a alternativa trivial ou ordem dois.

A segunda linha é uma contenção, não igualdade: a estrutura completa da multicurva pode ter estabilizador próprio ou trivial.

## 5. Consequência para a pesquisa

O programa de procurar um tangle com estabilizador não trivial deve começar por separar:

1. multicurvas cujo estabilizador é trivial;
2. multicurvas cujo estabilizador contém um grupo parabólico;
3. multicurvas cujo estabilizador é finito não trivial;
4. tangles para os quais se consegue provar que alguma dessas simetrias do invariante é realizada geometricamente.

O fato de \(\mathbf r_n(0)\) ser preservada por um twist fornece um mecanismo concreto para a segunda classe no nível da curva. Ainda não fornece um exemplo na quarta classe.

## 6. Referência

A. Kotelskiy, T. Lidman, A. H. Moore, L. Watson e C. Zibrowius, “Cosmetic operations and Khovanov multicurves”, *Mathematische Annalen* 389 (2024), 2903–2930. DOI: https://doi.org/10.1007/s00208-023-02697-5. Seção 2.4, Figura 5 e texto imediatamente associado: invariância de \(\mathbf r_n(0)\) sob o Dehn twist que envolve os dois pontos inferiores.
