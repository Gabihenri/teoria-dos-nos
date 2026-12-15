# Etapa 169 — Convenção de fechamento e comparação do tangle racional \(2/5\) com \(4_1\) — 14/12/2026

## 1. Objetivo e critério

Fixar, com fonte explícita, a convenção de construção e fechamento usada para o tangle racional \(2/5\), identificar o nó obtido no chart de Purcell e comparar essa identificação com a notação \(S(5,2)\) de Morimoto–Sakuma–Yokota (MSY). A etapa também corrige uma inferência excessiva da Etapa 168 sobre permutações de endpoints.

A conclusão deve distinguir:
- o que está demonstrado no chart explicitamente rotulado de Purcell;
- o que decorre da notação de slope \(2/5\) usada por MSY;
- o que ainda depende de uma identificação marcada entre os charts.

## 2. Convenção de Purcell

Em *Hyperbolic Knot Theory*, §10.1, Purcell define a fração por fração contínua
\[
[a_n,\ldots,a_1]=a_n+\frac{1}{a_{n-1}+\cdots+1/a_1}.
\]
Os quatro pontos do pillowcase são rotulados \(NW,NE,SW,SE\). A construção começa:
- se o comprimento da fração contínua é par, pelo emparelhamento vertical \(P_v=\{\{NW,SW\},\{NE,SE\}\}\);
- se é ímpar, pelo emparelhamento horizontal \(P_h=\{\{NW,NE\},\{SW,SE\}\}\).

Purcell fixa os tangles triviais:
\[
0=[0]\quad\leftrightarrow\quad P_h,\qquad
\infty=[0,0]\quad\leftrightarrow\quad P_v.
\]
A convenção é explícita em §10.1, pp. 196–197.

Para
\[
\frac25=[0,2,2],
\]
o comprimento é ímpar. A construção começa em \(P_h\). Os dois blocos de torção têm número par de meias-voltas; cada bloco retorna a conectividade dos endpoints ao emparelhamento que tinha antes do bloco. Portanto, a conectividade final do tangle é
\[
P_h=\{\{NW,NE\},\{SW,SE\}\}.
\]

Purcell define:
- fechamento numerador: acrescentar arcos sem cruzamento \(NW\!-\!NE\) e \(SW\!-\!SE\);
- fechamento denominador: acrescentar arcos sem cruzamento \(NW\!-\!SW\) e \(NE\!-\!SE\).

O fechamento denominador é, por definição, o 2-bridge link associado ao tangle (Definições 10.5–10.7). No caso \(2/5\), a união do emparelhamento \(P_h\) do tangle com \(P_v\) do fechamento é um único ciclo; logo, o fechamento é um nó, não um enlace de duas componentes.

## 3. Identificação do fechamento

A fração contínua \([0,2,2]\) produz o diagrama padrão de dois blocos de torção com dois cruzamentos cada. O diagrama alternante resultante é o nó figura-oito \(4_1\). A identificação é compatível com:
- a identificação padrão do nó de dois pontes \(S(5,2)\) com \(4_1\);
- a apresentação \(J(2,2)\) como figura-oito em Purcell, §0.2 e Figura 0.10;
- a caracterização do figure-eight pela forma de Schubert \(S(5,2)\).

Assim, no chart e na convenção de Purcell,
\[
\boxed{\operatorname{denom}(T(2/5))\cong 4_1.}
\]

Não se deve confundir essa afirmação com a afirmação de que o fechamento numerador do mesmo tangle também é \(4_1\): numerador e denominador são operações distintas e dependem do emparelhamento adicional escolhido na fronteira.

## 4. Comparação com MSY

MSY, §2, p. 672, escreve explicitamente que a caixa \(\beta/\alpha\) representa um tangle racional de slope \(\beta/\alpha\). A Figura 2.1(b) mostra o tangle \(2/5\). O Lema 2.4 considera a rotação vertical \(g\) quando \(\beta\) é par; para \((\alpha,\beta)=(5,2)\), \(g\) preserva as duas componentes do tangle e encontra o eixo em dois pontos. Isso confirma a leitura de paridade usada nas etapas anteriores.

MSY usa ainda a notação de 2-bridge \(S(\alpha,\beta)\). A forma \(S(5,2)\) é a forma de Schubert correspondente ao figure-eight \(4_1\). Portanto, a identificação do tipo de nó é coerente entre a notação de MSY e o fechamento denominador calculado no chart de Purcell.

**Limite de identificação marcada:** MSY não fornece, nas passagens consultadas, uma tabela explícita que associe individualmente seus quatro endpoints aos rótulos \(NW,NE,SW,SE\) de Purcell, nem uma declaração textual de que o emparelhamento denominado por eles como fechamento denominador seja transportado exatamente para \(P_v\) sob uma identificação específica dos charts. A coincidência do slope \(2/5\) e do tipo de nó \(S(5,2)=4_1\) não substitui essa identificação marcada. Assim, a conclusão segura é a igualdade do tipo de nó no fechamento padrão de Purcell e a compatibilidade com a notação \(S(5,2)\) de MSY; a correspondência endpoint a endpoint permanece condicional.

## 5. Correção da inferência de permutações na Etapa 168

A Etapa 168 afirmou que, sob uma identificação preservadora de orientação que leva a conectividade do tangle a \(P_h\), a ambiguidade restante pertence a \(V_4\), e daí concluiu que \(P_v\) não poderia ser trocado por \(P_d\).

A conclusão não decorre apenas da preservação da orientação da esfera. O grupo de permutações induzidas por homeomorfismos orientadores de \(S^2\) nos quatro pontos marcados pode conter permutações ímpares. O estabilizador de \(P_h\) em \(S_4\) é o grupo diedral de ordem oito, não apenas \(V_4\). O subgrupo \(V_4\) é a interseção desse estabilizador com \(A_4\), mas não há justificativa para impor essa paridade à permutação dos quatro pontos apenas porque o homeomorfismo preserva a orientação da esfera.

Uma permutação ímpar que preserva \(P_h\) como conjunto pode trocar \(P_v\) e \(P_d\). Logo, o argumento da Etapa 168 que excluía essa troca deve ser retirado como conclusão incondicional.

Permanece válido o seguinte fato: uma vez fixada a identificação do par de componentes do tangle com \(P_h\), a involução que troca os dois endpoints de cada componente atua por \((NW\ NE)(SW\ SE)\). Isso, porém, não fixa por si só qual dos dois emparelhamentos cruzados \(P_v\) ou \(P_d\) representa o fechamento escolhido em outro chart.

A correção não altera a identificação independente, no chart de Purcell, de \(\operatorname{denom}(T(2/5))\) com \(4_1\).

## 6. Conclusões classificadas

1. **Convenção fixada:** Purcell usa \(0=P_h\), \(\infty=P_v\), fechamento numerador \(P_h\) e fechamento denominador \(P_v\).
2. **Cálculo de conectividade:** \(2/5=[0,2,2]\) tem conectividade \(P_h\) no chart de Purcell.
3. **Identificação do nó:** o fechamento denominador de Purcell é o 2-bridge knot \(S(5,2)\), isto é, o figure-eight \(4_1\).
4. **Compatibilidade com MSY:** MSY nomeia o tangle pela mesma fração \(\beta/\alpha=2/5\) e a classe 2-bridge correspondente é \(S(5,2)\); a identificação do tipo de nó é compatível.
5. **Ressalva mantida:** não foi reconstruída uma identificação marcada dos quatro endpoints entre as figuras de MSY e o chart de Purcell. A Etapa 168 excedeu o que a orientação, isoladamente, permite concluir sobre \(P_v\) versus \(P_d\); essa inferência está corrigida aqui.
6. **Escopo:** esta etapa não prova novidade, prioridade ou originalidade. A bibliografia permanece preliminar e o estudo continua em andamento.

## 7. Referências consultadas

- J. S. Purcell, *Hyperbolic Knot Theory*, §10.1, pp. 195–198, especialmente a construção do tangle e as Definições 10.5–10.7. https://users.monash.edu/~jpurcell/book/HypKnotTheory.pdf
- K. Morimoto, M. Sakuma e Y. Yokota, “Identifying tunnel number one knots”, *Journal of the Mathematical Society of Japan* 48 (1996), 667–688, §2, pp. 672–674, Figura 2.1(b) e Lema 2.4. DOI: https://doi.org/10.2969/jmsj/04840667
- D. McCoy, *Alternating Surgeries*, PhD thesis, University of Glasgow, 2016, §5.2, Figura 5.5 (referência para a leitura pelo double cover, sem usá-la para inferir a identificação marcada dos endpoints nesta etapa). https://theses.gla.ac.uk/7396/
- *The Khovanov Homology of Rational Tangles*, §1.3, Exemplo 1.3.5, para a forma \(5/2=[2,2]\) do figure-eight. https://openresearch-repository.anu.edu.au/bitstreams/2d31141c-04b8-4b4b-99d3-14f9834d3eae/download

