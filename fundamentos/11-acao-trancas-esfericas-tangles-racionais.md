# Exemplo explícito: ação não trivial de trança esférica sobre tangles racionais

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** exemplo demonstrado usando a classificação de Conway dos tangles racionais e a ação do grupo de mapeamento da esfera com quatro pontos marcados. A convenção de inclinação é explicitada.

## 1. Configuração

Considere uma bola \(B^3\) cuja fronteira \(S^2\) contém quatro pontos marcados e rotulados
\[
P=\{p_1,p_2,p_3,p_4\}.
\]
Um tangle racional é uma união de dois arcos próprios disjuntos que, como tangle não marcado, é equivalente ao tangle trivial. A marcação dos quatro pontos na fronteira torna a classe relativa não trivialmente classificável.

Escolha a convenção usual de Conway para a inclinação \(r\in\mathbb Q\cup\{\infty\}\). Denote por \(Q_r\) a classe do tangle racional de inclinação \(r\). O tangle trivial escolhido como referência será \(Q_0\).

A classificação de Conway afirma que as classes de isotopia relativa aos quatro pontos marcados dos tangles racionais correspondem bijetivamente às inclinações racionais projetivas. Em particular,
\[
Q_0\not\sim_{\partial}Q_2.
\]

## 2. Movimento puro das quatro extremidades

Considere uma curva simples fechada \(\gamma\subset S^2\setminus P\) que separa \(\{p_1,p_2\}\) de \(\{p_3,p_4\}\). Seja
\[
D_\gamma:S^2\to S^2
\]
um Dehn twist positivo em torno de \(\gamma\), com suporte em um anel que não contém os pontos marcados.

O Dehn twist fixa cada \(p_i\). Entretanto, como elemento do grupo de mapeamento da esfera com quatro pontos marcados, ele não é isotópico à identidade relativamente a \(P\). Ele pode ser realizado por um laço de configurações puras: durante a isotopia da esfera iniciada na identidade, os pontos permanecem individualmente identificados e retornam às posições iniciais.

Assim, temos uma trança esférica pura cuja permutação final dos quatro pontos é a identidade, mas cuja classe de mapeamento relativa aos pontos marcados não é trivial.

## 3. Ação sobre as inclinações

A esfera com quatro pontos marcados possui grupo de mapeamento relacionado a \(PSL(2,\mathbb Z)\). Na convenção de inclinações de Conway, os geradores podem ser escolhidos para agir por transformações fracionárias
\[
S(r)=-\frac1r,\qquad T(r)=r+1.
\]
O subgrupo puro corresponde, na representação projetiva, ao subgrupo de congruência de nível 2. O Dehn twist em torno de uma curva que separa dois pontos de dois pontos atua, com uma escolha compatível de orientação e coordenadas, por
\[
T^2(r)=r+2.
\]
Portanto,
\[
D_\gamma(Q_0)=Q_2.
\]

Se a orientação do twist ou a identificação inicial das inclinações for invertida, a fórmula pode aparecer como \(r\mapsto r-2\); o fato essencial é que \(0\) é levado a uma inclinação inteira não nula, e não a \(0\).

## 4. Por que as classes relativas são diferentes

Pela classificação de Conway,
\[
Q_0\not\sim_{\partial}Q_2,
\]
pois \(0\ne2\) como elementos de \(\mathbb Q\cup\{\infty\}\).

Há também uma interpretação pela cobertura dupla ramificada. A cobertura dupla de \(B^3\) ramificada sobre um tangle racional é um toro sólido. A inclinação do tangle determina a inclinação meridional correspondente na fronteira do toro sólido. Uma isotopia relativa aos quatro pontos marcados preservaria essa inclinação meridional. Como as inclinações \(0\) e \(2\) são distintas, os tangles não são equivalentes relativamente à fronteira marcada.

Logo, a trança pura descrita acima atua não trivialmente sobre a classe relativa do tangle trivial:
\[
[Q_0]\longmapsto[Q_2]\ne[Q_0].
\]

## 5. Compatibilidade com a normalização das extremidades móveis

Durante o movimento, as extremidades percorrem um laço \(q(t)\) no espaço de configurações ordenadas \(F_4(S^2)\). A isotopia de fronteira \(g_t\) pode ser estendida a uma isotopia ambiente \(G_t\) da bola.

Se o tangle for transportado por essa isotopia,
\[
T_t=G_t(Q_0),
\]
então as extremidades retornam às posições iniciais e
\[
T_1=G_1(Q_0)=Q_2.
\]
A normalização do Fundamento X fornece
\[
\widehat T_t=G_t^{-1}(T_t)=Q_0.
\]

Não há contradição: \(\widehat T_t\) é constante porque removemos o movimento de fronteira. A comparação entre \(T_0\) e \(T_1\) usando a identificação fixa original da fronteira registra a ação não trivial do difeomorfismo final \(G_1|_{S^2}\), que fixa os quatro pontos mas não é isotópico à identidade relativamente a eles.

Esse é precisamente o mecanismo pelo qual um laço de extremidades pode alterar a classe relativa observada na identificação inicial/final fixa.

## 6. Conclusão e alcance

**Exemplo demonstrado:** existe um laço puro de quatro extremidades na esfera cuja monodromia atua não trivialmente sobre classes relativas de tangles racionais: \(Q_0\mapsto Q_2\).

**O que não foi demonstrado:**
- que toda trança pura age não trivialmente;
- que a ação do grupo de tranças esféricas sobre todas as classes de tangles é fiel;
- que a mesma construção seja não trivial para qualquer tangle inicial;
- uma classificação do estabilizador de \(Q_0\);
- a versão correspondente para tangles não racionais ou para extremidades móveis no espaço físico sem uma identificação de fronteira fixada.

A conclusão depende da convenção de inclinações e da classificação de Conway. A fórmula \(r\mapsto r+2\) é apresentada na convenção escolhida; uma convenção alternativa pode trocar o sinal ou conjugar a ação.

## Referências

- P. R. Cromwell, *Knots and Links*, Cambridge University Press, 2004, capítulo 8, “Rational Tangles”, DOI: [10.1017/CBO9780511809767.010](https://doi.org/10.1017/CBO9780511809767.010). Classificação de tangles racionais por inclinações e operações de torção/rotação.
- F. Bonahon e L. C. Siebenmann, *The Classification of Montesinos Pairs*, seção 1.2, “Rational Tangle Substitutions”: inclinação como classificador de projeções de tangles racionais. Texto: https://dornsife.usc.edu/francis-bonahon/wp-content/uploads/sites/205/2023/06/BonSieb-compressed.pdf.
- “On the virtually cyclic dimension of mapping class groups of punctured spheres”, *Algebraic & Geometric Topology* 18 (2018), seção 2.2: grupos de tranças esféricas, subgrupo puro e sua relação com grupos de mapeamento de esferas marcadas.
- “Thin links and Conway spheres”, *Compositio Mathematica* (2024), definição 3.3 e discussão da ação de \(PSL(2,\mathbb Z)\) nas inclinações de tangles racionais.
