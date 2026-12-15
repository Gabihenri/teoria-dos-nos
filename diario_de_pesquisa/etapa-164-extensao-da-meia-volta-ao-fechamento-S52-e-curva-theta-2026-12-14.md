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

## 3. Teste de extensão ao tangle complementar

Escolhemos a apresentação 2-bridge em duas bolas:
\[
(S^3,K)=(B,t)\cup_{\partial B}(B',t'),
\]
onde \((B,t)\) é o tangle racional de inclinação \(2/5\) e \((B',t')\) é o tangle trivial complementar, com colagem de fronteira escolhida para produzir \(S(5,2)\).

Seja \(\varphi=g|_{\partial B}\) a involução induzida na esfera de quatro furos. Para estender \(g\) ao fechamento, é necessário um tangle trivial complementar \((B',t')\) e uma involução \(g'\) tal que:
\[
g'|_{\partial B'}=\varphi\quad\text{(via a colagem)},\qquad g'(t')=t'.
\]
Além disso, para obter uma strong inversion do nó fechado, o eixo em \(B'\) deve ser colado ao eixo em \(B\) e não pode introduzir novas interseções com \(t'\).

A simetria de uma bola e a trivialidade de \(t'\), isoladamente, não provam essas condições: a ação de \(\varphi\) deve preservar o emparelhamento dos quatro endpoints determinado pelo tangle complementar. Ainda não calculamos a permutação de \(\varphi\) nos quatro punctures nem verificamos qual dos três emparelhamentos ela preserva. Também não verificamos que o emparelhamento preservado seja justamente o que fecha o tangle (2/5) no nó (S(5,2)).

Portanto, a extensão global descrita a seguir é **condicional**. Se existir um tangle trivial complementar (t') com essas propriedades e com a colagem que produz (S(5,2)), então a união das involuções define uma involução (h) do par fechado e o eixo fixo será um círculo. Não registramos ainda essa existência como teorema demonstrado.

## 4. Quociente global: descrição condicional

Sob a hipótese de extensão da Seção 3, o quociente da união equivarianta seria a união dos quocientes das duas bolas:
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
Assim, sob essa hipótese, \(O\cup\gamma\) seria a curva \(\theta\) associada à strong inversion, no sentido da definição de Morimoto–Sakuma–Yokota.

A parte da curva \(\gamma\) situada em \(B/g\), junto com a imagem do eixo, está contida no par quociente:
\[
(B,t\cup s)/g,
\]
que, pelo Lema 2.4, é um tangle racional de inclinação:
\[
\boxed{\frac{\beta/2}{\alpha}=\frac15.}
\]
A parte restante de \(\gamma\) e de \(O\) está no quociente da bola trivial complementar. A colagem dos dois pares fornece a curva \(\theta\) global.

## 5. O que fica identificado e o que depende da extensão

Está efetivamente identificado no interior da bola \(B\):
- \(v_1,v_2\) são as duas interseções do eixo vertical com os fios do tangle \(2/5\);
- o quociente de \((B,t\cup s)\) tem inclinação \(1/5\);
- a imagem do eixo nesse setor é paralela a um arco de inclinação zero.

Somente **se** a extensão da Seção 3 for construída com a colagem correta, então \(v_1,v_2\) serão as duas interseções do eixo com o nó fechado, e suas imagens serão os vértices da curva \(\theta\). Até lá, não os identificamos como vértices globais.

## 6. Limites: o que ainda não foi provado

1. Não foi escrita a permutação explícita dos quatro punctures de \(\partial B\) induzida pela meia-volta, em coordenadas de pillowcase.
2. Não foi fixada a colagem marcada \(\partial B\to\partial B'\) com os quatro endpoints nomeados e orientados. Portanto, não identificamos qual chart de fronteira produz exatamente o rótulo \(S(5,2)\) sem ambiguidade de convenção.
3. A construção não identifica ainda a classe de equivalência orientada com \(I_1(2;1)\) ou \(I_1(-2;-1)\).
4. Não há mapa marcado entre os vértices \(p(v_i)\) e os pontos \(Q_0,Q_2,m_4,m_{11}\) do link cusp da triangulação m004.
5. O resultado não dá a projeção plana completa de \(\theta\), nem a sequência de cruzamentos, os ramos superiores/inferiores ou os índices necessários ao algoritmo de Sakuma.
6. O puncture especial \(*\) de KWZ continua sem identificação.

## 7. Consequência para o plano de pesquisa

A Etapa 164 não fecha ainda a lacuna da extensão global. Ela isola a condição precisa que falta: calcular a permutação de \(\varphi\) nos quatro punctures, verificar os emparelhamentos invariantes e provar que o emparelhamento correspondente produz o fechamento \(S(5,2)\). O quociente (1/5) está demonstrado apenas no setor racional da bola (B).

O próximo trabalho deve ser combinatório e marcado: obter a ação nos quatro endpoints do pillowcase, verificar a extensão ao tangle trivial complementar e comparar a ação com a involução \(H\) já calculada em m004. Só depois disso se deve desenhar a projeção global de \(\theta\) e calcular seus crossings.

## 8. Referências

- K. Morimoto, M. Sakuma e Y. Yokota, “Identifying tunnel number one knots”, *J. Math. Soc. Japan* 48 (1996), 667–688, especialmente §1, Definição de curva θ e Lema 1.2; §2, Figuras 2.1, 2.4–2.5 e Lema 2.4. https://projecteuclid.org/journals/journal-of-the-mathematical-society-of-japan/volume-48/issue-4/Identifying-tunnel-number-one-knots/10.2969/jmsj/04840667.pdf
- M. Snape, *Homological Invariants of Strongly Invertible Knots*, PhD thesis, University of Glasgow, 2018, §1.2.2, Exemplo 1.2.12: \(4_1=S(5,2)\) e os modelos de Sakuma. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- J. Purcell, *Hyperbolic Knot Theory*, §10.1: fechamentos racionais e apresentação 2-bridge. https://users.monash.edu/~jpurcell/book/HypKnotTheory.pdf
- Diário de pesquisa, Etapas 139–163.
