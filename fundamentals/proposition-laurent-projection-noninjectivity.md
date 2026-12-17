# Proposição — critério de injetividade da projeção de Laurent por fibras

## Definição

Seja
\[
F(z,w)=\sum_{(x,y)\in\mathbb N^2}c_{x,y}z^xw^y,
\qquad c_{x,y}\in\mathbb N,
\]
com suporte finito. Sua projeção de Laurent é
\[
\mathcal L(F)(t)=F(t,t^{-1})
=\sum_{d\in\mathbb Z}\left(\sum_{x-y=d}c_{x,y}\right)t^d.
\]
Para cada diferença \(d\), a fibra é \(D_d=\{(x,y):x-y=d\}\).

## Critério

A projeção linear \(\mathcal L\) identifica todos os monômios de uma mesma fibra. Em particular, para um polinômio com coeficientes positivos, se o suporte contém dois pares distintos \((x_1,y_1)\ne(x_2,y_2)\) com
\[
x_1-y_1=x_2-y_2,
\]
então o polinômio não é determinado unicamente por sua projeção de Laurent entre os polinômios de coeficientes inteiros não negativos.

### Demonstração

Os monômios \(z^{x_1}w^{y_1}\) e \(z^{x_2}w^{y_2}\) são enviados ambos a \(t^d\). Como os coeficientes são positivos, podemos retirar uma unidade de \(c_{x_1,y_1}\) e acrescentá-la a \(c_{x_2,y_2}\). O polinômio resultante continua com coeficientes inteiros não negativos, é distinto do original e tem a mesma soma de coeficientes em cada fibra \(D_d\). Portanto, sua projeção é idêntica. \(\square\)

## Certificado na enumeração AH.490

Na classe de incidência \((1,0,1,4)\), a fibra \(d=0\) contém, entre outros, os pares \((2,2)\) e \((3,3)\). Assim, a transformação
\[
F'(z,w)=F(z,w)-z^2w^2+z^3w^3
\]
é distinta, mantém coeficientes não negativos e satisfaz
\[
F'(t,t^{-1})=F(t,t^{-1}).
\]
O censo encontrou 88 fibras multivaloradas, com até cinco pares distintos em uma mesma fibra.

## Limite do resultado

O critério é algébrico para polinômios finitos de coeficientes inteiros não negativos. Não afirma que toda informação adicional seja impossível de comprimir; afirma que a projeção univariada isolada não basta para reconstruir o bivariado quando há colisões. Aplicação atual: estatística de trocas válidas de árvores geradoras no grafo auxiliar, não invariante de nó ou enlace.
