# O grupo de Whitehead de \(C_7\): posto, unidades de Bass e limites do cálculo

## 1. Questão matemática

O capítulo 21 mostrou que \(L(7,1)\) e \(L(7,2)\) são homotopicamente equivalentes, mas não simples-homotopicamente equivalentes. Para uma equivalência homotópica específica
\[
f:L(7,1)\longrightarrow L(7,2),
\]
a obstrução é
\[
\tau(f)\in\operatorname{Wh}(C_7).
\]
Este capítulo determina a estrutura abstrata do grupo-alvo e constrói unidades explícitas no anel de grupo. Isso prepara o cálculo de \(\tau(f)\), mas não o substitui: ainda precisamos fixar uma equivalência celular concreta e sua matriz de cadeias.

## 2. O anel de grupo

Escreva
\[
C_7=\langle t\mid t^7=1\rangle,\qquad
\mathbb Z[C_7]\cong\mathbb Z[t]/(t^7-1).
\]
A aplicação de aumento é
\[
\varepsilon:\mathbb Z[C_7]\to\mathbb Z,\qquad
\varepsilon\!\left(\sum_{j=0}^6a_jt^j\right)=\sum_{j=0}^6a_j.
\]
O grupo de Whitehead é
\[
\operatorname{Wh}(C_7)=K_1(\mathbb Z[C_7])/
\langle[\pm t^j]\mid j\in\mathbb Z\rangle.
\]
Assim, unidades triviais \(\pm t^j\) representam a classe zero.

## 3. Posto de \(\operatorname{Wh}(C_7)\)

Para um grupo cíclico finito de ordem \(n\), o teorema de cálculo do posto de Bass–Milnor–Serre dá
\[
\operatorname{rank}\operatorname{Wh}(C_n)
=\frac{\varphi(n)}2-1
\]
quando \(n>2\). Como \(\varphi(7)=6\),
\[
\boxed{\operatorname{Wh}(C_7)\cong\mathbb Z^2.}
\]
Aqui a afirmação é sobre o grupo abstrato: ele é livre abeliano de posto dois. Ela não identifica automaticamente a coordenada de uma torção particular.

Uma forma de entender o posto é por meio dos três pares de caracteres complexos não reais de \(C_7\), agrupados por conjugação. A contribuição de unidades reais reduz o posto por uma dimensão, deixando duas direções independentes.

## 4. Unidades de Bass

Para \(k,m\) inteiros positivos com \(k\) coprimo com \(7\) e \(k^m\equiv1\pmod7\), uma unidade de Bass é dada por
\[
u_{k,m}(t)=
(1+t+\cdots+t^{k-1})^m+
\frac{1-k^m}{7}(1+t+\cdots+t^6).
\]
O coeficiente \((1-k^m)/7\) é inteiro pela hipótese de congruência. O teorema de Bass garante que esses elementos são unidades do anel de grupo.

Dois exemplos admissíveis são:
\[
u_{2,3}(t)=(1+t)^3-(1+t+\cdots+t^6),
\]
pois \(2^3\equiv1\pmod7\), e
\[
u_{3,6}(t)=(1+t+t^2)^6-104(1+t+\cdots+t^6),
\]
pois \(3^6=729\equiv1\pmod7\).

Para o primeiro,
\[
u_{2,3}(t)=2t+2t^2-t^4-t^5-t^6,
\qquad \varepsilon(u_{2,3})=1.
\]
A aplicação de aumento igual a 1 é uma verificação necessária, mas isoladamente não prova que um elemento seja unidade. A invertibilidade decorre do teorema de Bass, não apenas da avaliação em \(t=1\).

Essas unidades fornecem elementos concretos de \(K_1(\mathbb Z[C_7])\). Para obter classes em \(\operatorname{Wh}(C_7)\), toma-se a classe módulo as unidades triviais \(\pm t^j\).

**Cuidado:** não afirmamos que os dois exemplos acima formam uma base integral de \(\operatorname{Wh}(C_7)\). Demonstrar que uma família é base exige uma análise de independência e índice/regulador, não apenas exibir duas unidades.

## 5. Como a torção de uma equivalência seria calculada

Se \(f:X\to Y\) é uma equivalência homotópica celular e \(\pi_1(Y)\cong C_7\), considera-se o cilindro de mapeamento \(M_f\) e o complexo celular relativo levantado ao recobrimento universal:
\[
C_*(\widetilde M_f,\widetilde X).
\]
Esse complexo é acíclico e sua torção determina
\[
\tau(f)\in\operatorname{Wh}(C_7).
\]
Na prática, depois de escolher bases celulares levantadas, reduz-se o complexo a diferenciais invertíveis entre módulos livres e toma-se a classe \(K_1\) do produto alternado dessas matrizes.

Para um complexo reduzido a uma única matriz invertível \(A\), a contribuição é \([A]\in K_1(\mathbb Z[C_7])\), com sinal dependente da dimensão e da convenção. A classe em \(\operatorname{Wh}\) é obtida ao quocientar as unidades triviais.

O capítulo 20 calculou torções de Reidemeister após aplicar caracteres unidimensionais a um complexo celular. Esse procedimento não fornece, por si só, a matriz integral sobre \(\mathbb Z[C_7]\) de uma equivalência \(f\). É precisamente essa informação que falta para calcular \(\tau(f)\).

## 6. Aplicação ao par \(L(7,1)\), \(L(7,2)\)

O critério homotópico é satisfeito:
\[
1\cdot2\equiv2^2\pmod7.
\]
Logo existe uma equivalência homotópica entre esses espaços. O critério simples-homotópico falha, pois
\[
2\not\equiv\pm1^{\pm1}\pmod7.
\]
Portanto, nenhuma equivalência homotópica entre eles pode ter torção de Whitehead nula. Em particular, para toda equivalência homotópica celular \(f\) entre esses espaços,
\[
\boxed{\tau(f)\ne0\in\operatorname{Wh}(C_7).}
\]

Esta é uma conclusão rigorosa sobre a não nulidade, obtida pelo teorema de classificação simples-homotópica. Ainda não determinamos as duas coordenadas inteiras de \(\tau(f)\) numa base escolhida de \(\operatorname{Wh}(C_7)\).

## 7. Verificador aritmético

O programa \`simulacoes/whitehead_c7.py\`:
- calcula \(\varphi(n)\) e o posto previsto para grupos cíclicos;
- constrói os polinômios das unidades de Bass indicadas;
- verifica a congruência \(k^m\equiv1\pmod7\), a integralidade do coeficiente e o aumento;
- registra explicitamente que essas verificações não calculam \(K_1\), não provam uma base e não calculam \(\tau(f)\).

A prova de que as unidades são invertíveis é o teorema algébrico citado, não o teste computacional.

## 8. Estado epistemológico e próximo problema

| Afirmação | Estado |
|---|---|
| \(\operatorname{Wh}(C_7)\cong\mathbb Z^2\) | Teorema clássico aplicado |
| Fórmulas de \(u_{2,3}\) e \(u_{3,6}\) | Construção algébrica exata |
| Não nulidade de \(\tau(f)\) para equivalências entre \(L(7,1)\) e \(L(7,2)\) | Consequência do critério simples-homotópico |
| Coordenadas de \(\tau(f)\) numa base explícita | Ainda não calculadas |
| Identificação de uma base integral de Bass e matriz da equivalência | Próxima etapa |

O problema seguinte é escolher uma equivalência celular explícita, escrever o mapa induzido nas cadeias do recobrimento universal e reduzir a matriz resultante a uma expressão em unidades de Bass. Sem essa construção, fornecer duas coordenadas inteiras seria inventar um cálculo.

## Referências

- H. Bass, *Algebraic K-Theory*, W. A. Benjamin, 1968.
- H. Bass, A. Heller e R. G. Swan, “The Whitehead group of a polynomial extension”, *Publications Mathématiques de l'IHÉS* 22 (1964), 61–79.
- A. Ranicki, *Notes on Reidemeister torsion*, discussão da classificação homotópica de espaços lens e do papel da torção. [PDF](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/torsion.pdf).
- A. Ranicki, *High-dimensional knot theory*, apêndices e capítulos sobre torção de Whitehead.
- J. Milnor, “Whitehead torsion”, *Bulletin of the American Mathematical Society* 72 (1966), 358–426.
- M. Cohen, *A Course in Simple-Homotopy Theory*, Springer, 1973.
