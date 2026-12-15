# Etapa 164 — Extensão da meia-volta ao fechamento de S(5,2) e construção da curva θ — 14/12/2026

## 1. Objetivo

Completar a construção iniciada na Etapa 163: estender a meia-volta vertical do tangle racional de fração \(2/5\) ao fechamento 2-bridge que representa o figure-eight \(4_1=S(5,2)\), e descrever o quociente global sem confundi-lo com o quociente de apenas uma bola.

## 2. Dados documentais

Morimoto–Sakuma–Yokota (1996), §2, Figuras 2.1(b) e 2.4–2.5 e Lema 2.4:
- usam explicitamente o tangle racional de inclinação \(\beta/\alpha\);
- identificam a rotação vertical \(g\);
- para \(\beta\) par, \(g\) preserva os dois fios e o conjunto fixo encontra o tangle em dois pontos \(v_1,v_2\);
- acrescentando o arco complementar \(s=\operatorname{cl}(\operatorname{Fix}(g)-v_1v_2)\), o quociente é racional de inclinação \((\beta/2)/\alpha\), com a imagem do eixo paralela à inclinação zero.

A Figura 2.1(b) representa o tangle \(2/5\). A construção padrão de um nó 2-bridge fecha um tangle racional por um tangle trivial complementar. O fechamento exato depende do chart de fronteira; por isso, não se deve chamar automaticamente a operação de numerator ou denominator closure sem declarar a convenção adotada.

## 3. Extensão equivarianta ao tangle complementar

Escolhemos a apresentação 2-bridge em duas bolas:
\[
(S^3,K)=(B,t)\cup_{\partial B}(B',t'),
\]
onde \((B,t)\) é o tangle racional de inclinação \(2/5\) e \((B',t')\) é o tangle trivial complementar, com colagem de fronteira escolhida para produzir \(S(5,2)\).

A meia-volta vertical \(g\) induz uma involução \(\varphi\) na esfera de quatro furos \(\partial B\). O tangle trivial admite um modelo equivarianto para essa mesma involução de fronteira: representar a bola complementar como uma bola de rotação, prolongar \(\varphi\) pela meia-volta correspondente e posicionar os dois arcos triviais simetricamente, disjuntos do eixo fixo. A extensão \(g'\) preserva \(t'\) e seu eixo fixo encontra \(t'\) em nenhum ponto.

Colando \(g\) e \(g'\) pela mesma ação \(\varphi\), obtemos uma involução \(h\) do par fechado \((S^3,K)\). O conjunto fixo é a união do eixo em \(B\) com o eixo em \(B'\), colados nos dois pontos em que o eixo encontra a esfera de decomposição. Logo é um círculo. Como:
\[
\operatorname{Fix}(g)\cap t=\{v_1,v_2\},\qquad
\operatorname{Fix}(g')\cap t'=\varnothing,
\]
temos:
\[
\operatorname{Fix}(h)\cap K=\{v_1,v_2\}.
\]
Portanto \(h\) é uma strong inversion do fechamento 2-bridge escolhido.

**Status lógico:** esta é uma construção explícita por colagem equivarianta de modelos padrão. Ela prova a existência de uma extensão para o fechamento compatível com \(\varphi\). Para identificar essa extensão com uma das duas classes orientadas de Sakuma, ainda será necessário fixar a colagem marcada e comparar a orientação de \(S^3\) e a direção do eixo.

## 4. Quociente global e curva θ

O quociente da união equivarianta é a união dos quocientes das duas bolas:
\[
S^3/h=(B/g)\cup_{\partial B/\varphi}(B'/g').
\]
A imagem do círculo fixo é um círculo \(O\), pois cada eixo fixo em uma bola vira um arco e os dois arcos são colados nas extremidades.

A imagem do nó é:
\[
\gamma=p(K),\qquad p:S^3\longrightarrow S^3/h.
\]
Como a involução preserva cada fio de \(t\), o quociente de cada fio é um arco. Os dois fios, unidos aos arcos de fechamento em \(B'\), produzem um único arco \(\gamma\) com extremos em:
\[
p(v_1),\ p(v_2)\in O.
\]
Assim, \(O\cup\gamma\) é a curva \(\theta\) associada à strong inversion, no sentido da definição de Morimoto–Sakuma–Yokota.

A parte da curva \(\gamma\) situada em \(B/g\), junto com a imagem do eixo, está contida no par quociente:
\[
(B,t\cup s)/g,
\]
que, pelo Lema 2.4, é um tangle racional de inclinação:
\[
\boxed{\frac{\beta/2}{\alpha}=\frac15.}
\]
A parte restante de \(\gamma\) e de \(O\) está no quociente da bola trivial complementar. A colagem dos dois pares fornece a curva \(\theta\) global.

## 5. O que fica efetivamente identificado

Sob a colagem equivarianta descrita:
- \(v_1,v_2\) são exatamente as duas interseções do eixo com o nó fechado;
- \(p(v_1),p(v_2)\) são os dois vértices da curva \(\theta\);
- \(O\) é o círculo do eixo no quociente;
- \(\gamma\) é a aresta adicional, imagem do nó;
- o setor racional proveniente do tangle \(2/5\) tem quociente \(1/5\);
- a imagem do eixo nesse setor é paralela a um arco de inclinação zero.

Isso supera a formulação provisória da Etapa 163: os pontos \(v_1,v_2\) deixam de ser apenas candidatos a vértices quando a extensão compatível é escolhida.

## 6. Limites: o que ainda não foi provado

1. Não foi escrita a permutação explícita dos quatro punctures de \(\partial B\) induzida pela meia-volta, em coordenadas de pillowcase.
2. Não foi fixada a colagem marcada \(\partial B\to\partial B'\) com os quatro endpoints nomeados e orientados. Portanto, não identificamos qual chart de fronteira produz exatamente o rótulo \(S(5,2)\) sem ambiguidade de convenção.
3. A construção não identifica ainda a classe de equivalência orientada com \(I_1(2;1)\) ou \(I_1(-2;-1)\).
4. Não há mapa marcado entre os vértices \(p(v_i)\) e os pontos \(Q_0,Q_2,m_4,m_{11}\) do link cusp da triangulação m004.
5. O resultado não dá a projeção plana completa de \(\theta\), nem a sequência de cruzamentos, os ramos superiores/inferiores ou os índices necessários ao algoritmo de Sakuma.
6. O puncture especial \(*\) de KWZ continua sem identificação.

## 7. Consequência para o plano de pesquisa

A reconstrução da Etapa 164 fecha a lacuna topológica local: existe uma extensão natural da meia-volta vertical do tangle \(2/5\) a um fechamento 2-bridge compatível, e o quociente global é obtido colando o setor racional \(1/5\) ao quociente do tangle trivial complementar.

O próximo trabalho deve ser combinatório e marcado, não outra busca por uma fração: escrever a ação nos quatro endpoints do pillowcase, fixar a colagem e comparar essa ação com a involução \(H\) já calculada em m004. Só depois disso se deve tentar desenhar a projeção de \(\theta\) e calcular seus crossings.

## 8. Referências

- K. Morimoto, M. Sakuma e Y. Yokota, “Identifying tunnel number one knots”, *J. Math. Soc. Japan* 48 (1996), 667–688, especialmente §1, Definição de curva θ e Lema 1.2; §2, Figuras 2.1, 2.4–2.5 e Lema 2.4. https://projecteuclid.org/journals/journal-of-the-mathematical-society-of-japan/volume-48/issue-4/Identifying-tunnel-number-one-knots/10.2969/jmsj/04840667.pdf
- M. Snape, *Homological Invariants of Strongly Invertible Knots*, PhD thesis, University of Glasgow, 2018, §1.2.2, Exemplo 1.2.12: \(4_1=S(5,2)\) e os modelos de Sakuma. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- J. Purcell, *Hyperbolic Knot Theory*, §10.1: fechamentos racionais e apresentação 2-bridge. https://users.monash.edu/~jpurcell/book/HypKnotTheory.pdf
- Diário de pesquisa, Etapas 139–163.
