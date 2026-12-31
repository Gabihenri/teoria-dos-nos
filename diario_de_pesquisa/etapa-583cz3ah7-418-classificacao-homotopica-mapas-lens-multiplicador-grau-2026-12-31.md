# Etapa 583-CZ.3-AH.7.418 — classificação homotópica por multiplicador e grau

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo

Fechar a lacuna da etapa 417: determinar se mapas lens construídos independentemente, mas com o mesmo multiplicador no grupo fundamental e o mesmo grau, pertencem à mesma classe de homotopia. Isso permite comparar uma construção Davis–Kirk com a composição geométrica pela conjugação complexa, sem supor que as fórmulas celulares coincidam.

## 2. Teorema de classificação utilizado

Wolfgang Lück, *A Basic Introduction to Surgery Theory*, Teorema 2.31(1), estabelece que, para dois espaços lens (L(V),L(W)) de mesma dimensão (n\geq3), a aplicação
\[
e\times\deg:[L(V),L(W)]\longrightarrow \mathbb Z/|G|\times\mathbb Z,
\qquad [f]\longmapsto(e(f),\deg(f))
\]
é injetiva.

Aqui (e(f)) é o expoente do endomorfismo induzido em (G=C_p): (g\mapsto g^{e(f)}). A prova escolhe levantamentos equivariantes à cobertura universal e constrói uma homotopia equivariante; a obstrução final é a diferença dos graus dos levantamentos. Quando os graus coincidem, essa obstrução é zero.

Referência: Wolfgang Lück, *A Basic Introduction to Surgery Theory*, §2.4, Teorema 2.31(1), pp. 41–43 (manuscrito de 2004): https://www.math.uni-bonn.de/people/lueck/data/ictp.pdf.

## 3. Aplicação à inversão do multiplicador

Seja (f:L(p,q)\to L(p,q')) um mapa de grau (+1) com
\[
f_*(g)=(g')^a.
\]
A conjugação complexa simultânea
\[
\bar c(z_1,z_2)=(\overline z_1,\overline z_2)
\]
induz um homeomorfismo de grau (+1) no espaço lens de origem e transforma (g\mapsto g^{-1}). Portanto
\[
(f\circ\bar c)_*(g)=(g')^{-a},\qquad
\deg(f\circ\bar c)=+1.
\]

Considere agora qualquer outro mapa (h:L(p,q)\to L(p,q')) construído independentemente, também com
\[
h_*(g)=(g')^{-a},\qquad \deg(h)=+1.
\]
Os mapas (h) e (f\circ\bar c) têm o mesmo par
\[
(e,\deg)=(-a,1)\in(\mathbb Z/p)^*\times\mathbb Z.
\]
Pela injetividade do Teorema 2.31(1),
\[
\boxed{h\simeq f\circ\bar c.}
\]

Assim, a ressalva da etapa 417 fica resolvida para mapas entre espaços lens tridimensionais de mesmo grupo cíclico, quando multiplicador e grau coincidem.

## 4. Consequência para a torção de Whitehead

A torção de Whitehead é invariante por homotopia de equivalências. Como \,\(\bar c\)\) é um homeomorfismo e, portanto, uma equivalência simples, sua torção é zero. Pela fórmula de composição,
\[
\tau(f\circ\bar c)=\tau(f)+f_*\tau(\bar c)=\tau(f),
\]
com a identificação usual do grupo de Whitehead induzida por (f).

Como (h\simeq f\circ\bar c), segue
\[
\boxed{\tau(h)=\tau(f).}
\]

**Conclusão:** para mapas de grau (+1) com multiplicadores opostos, a igualdade de torção vale não apenas para o par especialmente construído por composição, mas para quaisquer representantes celulares dessas classes de homotopia. A classificação homotópica fornece precisamente a ponte que faltava.

## 5. Escopo e ressalvas

- O teorema usado requer espaços lens de mesma dimensão e a mesma identificação do grupo cíclico (G).
- A comparação exige igualdade do expoente (e(f)) e do grau; igualdade apenas do multiplicador não basta.
- Para mapas de grau (-1), o mesmo argumento vale se ambos os mapas comparados tiverem esse mesmo grau, compondo com a conjugação que preserva grau.
- Não se conclui que multiplicadores não relacionados por sinal produzam a mesma torção.
- Não foram refeitos os cálculos explícitos de C7, C11 ou C13, nem executada CI remota.

## 6. Estado final da questão

A dependência lógica das etapas 416–417 está fechada:
1. a involução padrão de \,\(\operatorname{Wh}(C_p)\)\) é trivial;
2. a conjugação complexa realiza geometricamente (g\mapsto g^{-1}), preservando o grau;
3. o Teorema 2.31(1) identifica todos os mapas com o mesmo multiplicador e grau na mesma classe de homotopia;
4. a invariância homotópica da torção conclui a igualdade para representantes independentes.

A conclusão é um teorema para o regime descrito, não uma extrapolação numérica dos três exemplos.
