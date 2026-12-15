# Etapa 168 — Double cover toroidal, ação da meia-volta e emparelhamento do tangle \(2/5\) — 14/12/2026

## 1. Objetivo

Usar o double cover ramificado da esfera de quatro punctures para entender a ação da meia-volta vertical \(g\), registrar a classe meridiana do tangle \(2/5\) e determinar o que a informação de orientação e conectividade permite transportar entre os charts de MSY e Purcell.

## 2. Double cover da fronteira e base homológica

O double cover de \(S^2\) ramificado nos quatro endpoints é um toro \(T^2\). Os quatro endpoints levantam-se aos quatro pontos de 2-torsão:
\[
T^2[2]=\left\{(0,0),\left(\tfrac12,0\right),
\left(0,\tfrac12\right),\left(\tfrac12,\tfrac12\right)\right\}
\]
em coordenadas de qualquer base integral escolhida.

O double cover ramificado de um tangle racional é um solid torus. Duncan McCoy, §5.2, Figura 5.5, fixa uma base \(([\widetilde\mu],[\widetilde\lambda])\) para \(H_1(\partial V;\mathbb Z)\), com
\[
\widetilde\mu\cdot\widetilde\lambda=-1,
\]
e mostra que a classe que limita um disco meridiano no double cover de \(R(p/q)\) é
\[
p[\widetilde\mu]+q[\widetilde\lambda].
\]
Logo, na convenção de McCoy, o tangle \(R(2/5)\) tem meridiano:
\[
\boxed{m_{2/5}=2[\widetilde\mu]+5[\widetilde\lambda].}
\]

Essa fórmula é uma descrição homológica do slope. Ela não nomeia, por si só, os quatro pontos de ramificação.

## 3. A meia-volta e os quatro pontos de ramificação

MSY, Lema 2.4, considera \(g\) como rotação de \(\pi\) em torno do eixo vertical. Para \(\beta\) par, afirma que \(g\) preserva individualmente as duas componentes do tangle e que o eixo encontra o tangle em exatamente dois pontos.

Como os quatro endpoints estão fora do eixo de rotação, a ação na fronteira não fixa endpoint algum. Como cada componente do tangle é preservada, os dois endpoints de cada componente são trocados entre si. Portanto, a permutação dos quatro endpoints é exatamente o emparelhamento determinado pelas duas componentes do tangle.

Para \(2/5\), \(\beta=2\) é par. Assim, a meia-volta de MSY troca os endpoints dentro de cada um dos dois pares que formam a conectividade do tangle. Esta conclusão usa simultaneamente a hipótese de preservação das componentes no Lema 2.4 e a geometria da rotação; não depende de interpretar visualmente as linhas sólidas e tracejadas da figura.

## 4. Conectividade do tangle \(2/5\) no chart de Purcell

Purcell, §10.1, constrói o tangle de fração
\[
\frac25=[0,2,2].
\]
Como a expansão tem comprimento ímpar, a construção começa com os dois arcos horizontais:
\[
P_h=\{\{NW,NE\},\{SW,SE\}\}.
\]
Os dois blocos de torção têm dois cruzamentos cada. Um número par de torções retorna a conectividade dos endpoints ao emparelhamento inicial. Portanto, a conectividade final do tangle \(2/5\) no chart de Purcell é \(P_h\).

Isso também é coerente com a regra de conectividade dos tangles racionais: \(2/5\equiv0/1\pmod 2\), e \(R(0/1)\) tem conectividade horizontal. A afirmação pode ser lida diretamente na construção de Purcell, sem depender apenas dessa regra de paridade.

Consequentemente, no chart de Purcell, a ação de uma meia-volta que preserva as duas componentes e troca os endpoints de cada componente é:
\[
\boxed{\sigma_g=(NW\ NE)(SW\ SE).}
\]
Ou seja, a permutação encontrada na Etapa 165 coincide com a conectividade do próprio tangle \(2/5\), não com a conectividade do tangle complementar.

## 5. O papel do grupo de Klein das quatro permutações

Há três emparelhamentos perfeitos de quatro endpoints:
\[
P_h=\{\{NW,NE\},\{SW,SE\}\},
\]
\[
P_v=\{\{NW,SW\},\{NE,SE\}\},
\qquad
P_d=\{\{NW,SE\},\{NE,SW\}\}.
\]

O subgrupo de \(A_4\) que preserva \(P_h\) como conjunto é
\[
V_4=\{1,(NW\ NE)(SW\ SE),(NW\ SW)(NE\ SE),
(NW\ SE)(NE\ SW)\}.
\]
Cada um dos quatro elementos de \(V_4\) preserva individualmente os três emparelhamentos \(P_h,P_v,P_d\). Isso se verifica diretamente aplicando cada permutação aos seis endpoints.

Portanto, se os charts MSY e Purcell são identificados por um homeomorfismo **preservador de orientação** que leva a conectividade do tangle MSY à conectividade horizontal \(P_h\), a ambiguidade restante na identificação dos quatro endpoints pertence a \(V_4\). Essa ambiguidade não troca \(P_v\) com \(P_d\): os três emparelhamentos são transportados individualmente.

Como Purcell define o fechamento denominador por
\[
P_v=\{\{NW,SW\},\{NE,SE\}\},
\]
segue que, sob essa identificação orientada e a mesma convenção de slope, o fechamento denominador é transportado ao emparelhamento \(P_v\) também no chart MSY.

**Condição explícita:** a conclusão anterior pressupõe que a convenção de orientação e de slope \(\beta/\alpha\) usada na caixa de MSY coincide com a convenção \(2/5\) de Purcell/McCoy. As fontes dão a mesma fração e a mesma construção racional, mas não imprimem uma matriz de coordenadas entre os charts. Por isso, registramos a identificação do emparelhamento no nível de conectividade e da orientação, não uma bijeção nomeada dos quatro endpoints.

## 6. Ação no toro: o que a homologia vê e o que não vê

A meia-volta na esfera de quatro punctures levanta ao toro duplo. As duas escolhas de lift diferem pela involução deck \(-I\). Para uma involução orientadora de ordem dois no pillowcase cuja ação nos quatro pontos de ramificação é uma dupla transposição, os lifts correspondentes podem ser escritos, após escolha de coordenadas afins, como uma translação por um ponto não nulo de \(T^2[2]\) e sua composição com \(-I\).

Em homologia, as duas ações são:
\[
I\quad\text{ou}\quad -I.
\]
Assim, a classe meridiana é preservada como slope não orientado:
\[
m_{2/5}\longmapsto \pm(2[\widetilde\mu]+5[\widetilde\lambda]).
\]

Isso é uma verificação de compatibilidade, mas não escolhe sozinho a translação específica em \(T^2[2]\). A homologia integral vê apenas a ação \(\pm I\); para localizar qual dos três vetores não nulos de 2-torsão representa a meia-volta, precisamos manter a identificação dos quatro pontos de ramificação. A conectividade do tangle fornece o emparelhamento associado, mas ainda não dá os nomes individuais dos pontos no chart MSY.

## 7. Conclusões da etapa

1. O double cover ramificado da fronteira é um toro e o tangle \(2/5\) tem classe meridiana \(2\widetilde\mu+5\widetilde\lambda\) na convenção de McCoy.
2. Pelo Lema 2.4 de MSY, como \(\beta=2\) é par, \(g\) preserva cada fio e troca os endpoints de cada fio.
3. No chart de Purcell, a conectividade de \(R(2/5)=[0,2,2]\) é \(P_h\); logo a ação de endpoints é \((NW\ NE)(SW\ SE)\).
4. O estabilizador orientador de \(P_h\) é \(V_4\), que fixa os três emparelhamentos individualmente. Portanto, uma identificação orientada que preserve a conectividade não pode trocar \(P_v\) e \(P_d\).
5. Sob a compatibilidade de orientação e slope dos dois charts, o fechamento denominador MSY corresponde a \(P_v\), não a \(P_d\).
6. A matriz exata de mudança de coordenadas e a identificação individual dos quatro pontos de ramificação MSY continuam não determinadas. Também não se identificou ainda o lift específico da meia-volta com \(H\) ou \(G\) em \(m004\).

## 8. Próxima etapa

A Etapa 169 deve verificar a convenção de orientação/slope diretamente nas figuras e nas definições citadas por MSY (referências [Z] e [BuZ]) e, se possível, escrever a matriz \(A\in GL(2,\mathbb Z)\) que leva a base de double cover MSY à base de McCoy/Purcell. O teste é:
\[
A(2,5)^T=\pm(2,5)^T
\]
se as bases representarem o mesmo tangle \(2/5\), com os ajustes de sinal explicitados. Se a matriz não for determinada pelas fontes, devemos registrar a obstrução sem inventar coordenadas.

## 9. Referências

- K. Morimoto, M. Sakuma e Y. Yokota, “Identifying tunnel number one knots”, *J. Math. Soc. Japan* 48 (1996), 667–688, §2, Figura 2.1(b), Lema 2.4, pp. 670–673. https://projecteuclid.org/journals/journal-of-the-mathematical-society-of-japan/volume-48/issue-4/Identifying-tunnel-number-one-knots/10.2969/jmsj/04840667.pdf
- J. S. Purcell, *Hyperbolic Knot Theory*, §10.1, especialmente linhas de construção do tangle e Definições 10.5–10.7, pp. 159–162. https://users.monash.edu/~jpurcell/book/10TwoBridge2.pdf
- D. McCoy, *Alternating surgeries*, PhD thesis, University of Glasgow, 2016, §5.2, Figura 5.5 e §5.3, pp. 74–76. https://theses.gla.ac.uk/7396/1/2016CoyPhD.pdf
- Diário de pesquisa, Etapas 163–167.
