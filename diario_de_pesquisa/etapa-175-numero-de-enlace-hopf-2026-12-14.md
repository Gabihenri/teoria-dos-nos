# Etapa 175 — Número de enlace e enlace de Hopf — 14/12/2026

## 1. Objetivo

Definir o número de enlace de duas componentes orientadas, demonstrar que a fórmula diagramática é inteira e independente do diagrama, e usar o enlace de Hopf como primeiro exemplo de aplicação.

## 2. Definição diagramática

Seja \(L=K_1\cup K_2\) um enlace orientado de duas componentes, e seja \(D\) um diagrama orientado regular. Denotamos por \(C_{12}(D)\) o conjunto de cruzamentos mistos, isto é, cruzamentos em que os dois ramos pertencem a componentes distintas.

Usando a convenção de sinais fixada na Etapa 174, definimos:
\[
\operatorname{lk}(K_1,K_2)
=\frac12\sum_{c\in C_{12}(D)}\varepsilon(c).
\]
Cruzamentos de uma componente consigo mesma não entram na soma.

## 3. Por que a soma é par?

Esquecendo momentaneamente os sinais, o número de cruzamentos mistos é o número de interseções transversais entre as duas curvas fechadas projetadas no plano. Como ciclos de dimensão um no plano, sua interseção algébrica módulo 2 é zero: \(H_1(\mathbb R^2;\mathbb Z_2)=0\). Logo o número de interseções transversais é par.

Como cada sinal \(\varepsilon(c)\) é \(+1\) ou \(-1\), ambos congruentes a \(1\) módulo 2, a soma assinada tem a mesma paridade que o número de cruzamentos mistos. Portanto, a soma é par e:
\[
\operatorname{lk}(K_1,K_2)\in\mathbb Z.
\]

Esta é uma justificativa homológica da integridade. Também é possível explicá-la geometricamente por entradas e saídas de uma curva através de outra, usando o teorema da curva de Jordan.

## 4. Invariância por Reidemeister

A fórmula não depende do diagrama escolhido:

- **RI:** o cruzamento criado ou removido é um cruzamento próprio de uma única componente; não pertence a \(C_{12}(D)\). A soma mista não muda.
- **RII:** se os dois ramos pertencem a componentes diferentes, os dois cruzamentos criados/removidos têm sinais opostos e contribuição total zero. Se pertencem à mesma componente, nenhum entra na soma.
- **RIII:** cada cruzamento tem um correspondente antes e depois do movimento, com o mesmo sinal e o mesmo par de componentes. A soma não muda.

Isotopias planares também preservam a soma. Pelo teorema de Reidemeister, a quantidade definida é independente do diagrama e é um invariante de enlaces orientados:
\[
\operatorname{lk}(K_1,K_2)\in\mathbb Z.
\]

## 5. Orientações

Inverter a orientação de exatamente uma das componentes troca o sinal de todos os cruzamentos mistos:
\[
\operatorname{lk}(-K_1,K_2)
=-\operatorname{lk}(K_1,K_2).
\]
O mesmo vale ao inverter apenas \(K_2\). Inverter as duas componentes simultaneamente preserva o número:
\[
\operatorname{lk}(-K_1,-K_2)
=\operatorname{lk}(K_1,K_2).
\]

O sinal depende, portanto, das orientações escolhidas. O valor absoluto não muda com a reversão de orientação de uma ou ambas as componentes.

## 6. Enlace de Hopf

No diagrama orientado padrão do enlace de Hopf, podemos escolher as orientações de modo que os dois cruzamentos mistos tenham sinal \(+1\). Então:
\[
\operatorname{lk}(H)=\frac12(1+1)=1.
\]
Invertendo a orientação de exatamente uma componente, o valor passa a \(-1\). Invertendo ambas, permanece \(+1\).

O enlace trivial de duas componentes separadas tem número de enlace zero. Como o número de enlace é invariante, o enlace de Hopf não é isotópico ao enlace trivial.

A identificação do Hopf como não trivial está, assim, demonstrada sem recorrer a polinômios.

## 7. Limitação do invariante

A recíproca é falsa:
\[
\operatorname{lk}(L)=0
\quad\not\Rightarrow\quad
L\text{ é o enlace trivial}.
\]
O enlace de Whitehead é um exemplo clássico de enlace não trivial com número de enlace zero. O invariante detecta uma forma de ligação algébrica entre duas componentes, mas não captura toda a topologia do enlace.

## 8. Enlaces com mais componentes

Para um enlace orientado \(L=K_1\cup\cdots\cup K_m\), definimos o número de enlace de cada par:
\[
\operatorname{lk}(K_i,K_j),\qquad i<j.
\]
A coleção desses valores pode ser organizada na matriz de enlace, simétrica, com zeros na diagonal para a matriz não enquadrada:
\[
\Lambda_{ij}=
\begin{cases}
\operatorname{lk}(K_i,K_j),&i\ne j,\\
0,&i=j.
\end{cases}
\]
Também se encontra na literatura o número de enlace total \(\sum_{i<j}\operatorname{lk}(K_i,K_j)\). Ele não substitui a informação par a par da matriz.

## 9. Classificação

- **Definição estabelecida:** número de enlace pela metade da soma dos sinais dos cruzamentos mistos.
- **Integridade:** demonstrada pela paridade da interseção de dois ciclos fechados no plano.
- **Invariância:** demonstrada verificando RI, RII e RIII.
- **Aplicação:** Hopf tem número de enlace \(\pm1\), enquanto o unlink de duas componentes tem número zero; portanto, são distintos.
- **Limitação:** número de enlace zero não implica trivialidade; Whitehead é contraexemplo.
- **Originalidade/prioridade:** nenhuma reivindicação. Resultado clássico.
- **Bibliografia:** preliminar e não exaustiva.

## 10. Referências

- R. Hepworth, *Knots Notes*, Definição 1.16, Exemplo 1.17 e Teorema 1.19: fórmula diagramática, Hopf, Whitehead e prova por movimentos de Reidemeister. https://homepages.abdn.ac.uk/r.hepworth/pages/files/Knots_Notes.pdf
- J. Roberts, *Knots*, seção 3.1: número de enlace e prova da invariância. https://mathweb.ucsd.edu/~justin/Roberts-Knotes-Jan2015.pdf
- A. Lobb, *Geometry and Topology* (notas de curso), Definição 2.14 e Lema 2.15: número de enlace e invariância. https://maths.dur.ac.uk/users/andrew.lobb/gt2014_BAD/notes.pdf
- nLab, “Linking number”: definição, orientação e propriedades. https://ncatlab.org/nlab/show/linking%2Bnumber

Bibliografia preliminar e não exaustiva.

## 11. Próxima etapa

Etapa 176 — Matriz de enlace, propriedades do enlace de Hopf e limites do número de enlace. Compararemos exemplos com números iguais e enlaces não equivalentes, preparando a entrada nos invariantes polinomiais.
