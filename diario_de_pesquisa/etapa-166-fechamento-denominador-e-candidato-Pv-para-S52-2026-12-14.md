# Etapa 166 — Fechamento denominador e seleção de \(P_v\) no chart padrão — 14/12/2026

## 1. Objetivo

Determinar qual emparelhamento de endpoints fecha o tangle racional \(2/5\) no nó figure-eight, e separar a conclusão no chart padrão de Conway/Purcell da identificação ainda pendente com o chart específico de Morimoto–Sakuma–Yokota (MSY).

## 2. Convenção explícita de Purcell

Jessica Purcell, *Hyperbolic Knot Theory*, §10.1, Definições 10.5–10.7, fixa os quatro endpoints do pillowcase como \(NW,NE,SW,SE\) e define:

- fechamento numerador: \(NW\leftrightarrow NE\), \(SW\leftrightarrow SE\);
- fechamento denominador: \(NW\leftrightarrow SW\), \(NE\leftrightarrow SE\).

A mesma seção define um 2-bridge knot/link como o fechamento denominador de um tangle racional. Assim, no chart de Purcell, o fechamento 2-bridge é precisamente:
\[
P_v=\{\{NW,SW\},\{NE,SE\}\}.
\]

A convenção coincide com a notação de emparelhamentos da Etapa 165.

## 3. Aplicação ao figure-eight

Na construção de Purcell, o tangle de fração \(2/5\) é representado pela expansão:
\[
\frac25=[0,2,2].
\]
Pela Definição 10.6, o fechamento denominador produz um 2-bridge link. A Definição 10.7 e o Lema 10.8 dão o diagrama \(K[2,2]\), com dois twist regions de dois cruzamentos. Esse é o diagrama alternante de quatro cruzamentos do figure-eight.

Independentemente, Snape identifica:
\[
4_1=S(5,2),\qquad \frac52=[2,2],
\]
e lista os modelos de inversão forte \(I_1(2;1)\) e \(I_1(-2;-1)\). A expansão \([2,2]\) e o tangle \([0,2,2]\) são compatíveis pela reciprocidade:
\[
[0,2,2]=\frac{1}{[2,2]}=\frac25.
\]

Portanto, **no chart padrão de Purcell**, o fechamento do tangle \(2/5\) que representa \(4_1=S(5,2)\) é \(P_v\), e não \(P_d\).

## 4. Compatibilidade com a meia-volta vertical

Na notação da Etapa 165:
\[
\sigma_g=(NW\ NE)(SW\ SE).
\]
O emparelhamento \(P_v\) é preservado como conjunto, mas os seus dois arcos são trocados:
\[
\{NW,SW\}\longleftrightarrow\{NE,SE\}.
\]
Assim, no modelo simétrico de fechamento denominador, os dois arcos complementares podem ser posicionados como um par permutado e disjunto do eixo vertical. O eixo não ganha novas interseções com o tangle complementar.

Isso seleciona \(P_v\) entre \(P_v\) e \(P_d\) **quando a marcação da fronteira é a de Purcell**. Não se trata apenas de invariância abstrata do emparelhamento: usamos a definição publicada de fechamento denominador e o diagrama \(K[2,2]\).

## 5. Comparação com o chart MSY: lacuna restante

MSY, Figura 2.1(b), representa o tangle \(2/5\) em seu próprio chart e o Lema 2.4 usa a rotação vertical \(g\). Entretanto, a figura e o texto consultados não fornecem uma tabela que identifique os quatro endpoints do chart MSY com \(NW,NE,SW,SE\) do chart de Purcell.

A igualdade de fração identifica o tipo de tangle racional abstrato, mas não basta para transportar uma marcação específica de fronteira: o grupo de mapeamento da esfera de quatro furos pode alterar a rotulagem e permutar os três emparelhamentos. Para concluir que o fechamento MSY corresponde literalmente a \(P_v\), ainda precisamos construir o homeomorfismo de fronteira marcado entre os dois charts e verificar que ele conjuga as duas meias-voltas.

Consequentemente, a afirmação rigorosa desta etapa é:

- \(P_v\) é o fechamento denominador que produz o figure-eight no chart de Purcell;
- \(P_v\) é compatível com a meia-volta vertical no modelo padrão, com os dois arcos complementares permutados e fora do eixo;
- a identificação \(P_v^{\mathrm{Purcell}}=P_v^{\mathrm{MSY}}\) ainda não foi provada por um mapa marcado.

Não selecionamos \(P_d\) para o fechamento padrão. Ele permanece apenas um emparelhamento abstrato invariável sob a dupla transposição, não o fechamento denominador usado na construção de Purcell.

## 6. Consequências para a construção do quociente

Com o chart padrão de Purcell, podemos combinar:
1. o tangle \(2/5\);
2. o fechamento denominador \(P_v\);
3. a meia-volta vertical que permuta os dois arcos do tangle complementar;
4. o quociente local MSY de inclinação \(1/5\) no setor do tangle \(2/5\), condicionado à identificação das convenções de chart.

O quociente global da strong inversion ainda exige o mapa marcado de fronteira, porque precisamos colar o quociente do tangle racional ao quociente do tangle complementar com os quatro endpoints identificados. Não inferimos a curva \(\theta\) global nem os seus cruzamentos nesta etapa.

## 7. Estado dos resultados

- **Confirmado em Purcell:** 2-bridge links são fechamentos denominadores; o emparelhamento é \(P_v\).
- **Confirmado em Purcell:** \([0,2,2]=2/5\), cujo fechamento denominador é o diagrama \(K[2,2]\) do figure-eight.
- **Compatibilidade local:** \(\sigma_g\) troca os dois arcos de \(P_v\), permitindo tangle complementar disjunto do eixo.
- **Não demonstrado:** que o chart marcado de MSY identifica os seus endpoints com os rótulos de Purcell sem uma permutação adicional.
- **Não demonstrado:** equivalência orientada da involução resultante com \(I_1(2;1)\), \(I_1(-2;-1)\), \(H\) ou \(G\).
- **Não calculado:** mapa global do pillowcase, curva \(\theta\) marcada, crossings, índices e \(\eta\).

## 8. Próxima etapa

A Etapa 167 deve construir o homeomorfismo marcado entre o chart MSY da Figura 2.1(b) e o pillowcase padrão de Purcell. Precisamos registrar a imagem de cada endpoint e verificar a conjugação da meia-volta vertical. Se a conjugação preservar a rotulagem, \(P_v\) fica identificado também no modelo MSY; se induzir uma permutação, devemos transportar o emparelhamento por essa permutação, sem reaproveitar rótulos visualmente.

## 9. Referências

- J. S. Purcell, *Hyperbolic Knot Theory*, §10.1, Definições 10.5–10.7 e Lema 10.8, pp. 197–198. https://users.monash.edu/~jpurcell/book/HypKnotTheory.pdf
- K. Morimoto, M. Sakuma e Y. Yokota, “Identifying tunnel number one knots”, *J. Math. Soc. Japan* 48 (1996), 667–688, Figura 2.1(b), Lema 2.4, pp. 670–673. https://projecteuclid.org/journals/journal-of-the-mathematical-society-of-japan/volume-48/issue-4/Identifying-tunnel-number-one-knots/10.2969/jmsj/04840667.pdf
- M. Snape, *Homological Invariants of Strongly Invertible Knots*, PhD thesis, University of Glasgow, 2018, §1.2.2, Example 1.2.12. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- Diário de pesquisa, Etapas 162–165.
