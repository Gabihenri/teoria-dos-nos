# Proposição — codificação univariada injetiva do suporte bivariado por radix

## Definição

Seja \(F(z,w)=\sum c_{x,y}z^xw^y\) um polinômio finito com suporte em \(0\le x\le M\), \(y\ge0\), e coeficientes inteiros não negativos. Escolha uma base inteira \(B>M\) e defina
\[
R_B(F)(q)=F(q,q^B)=\sum c_{x,y}q^{x+By}.
\]

## Teorema

A aplicação \((x,y)\mapsto x+By\) é injetiva no domínio \(0\le x<B\), \(y\ge0\). Portanto, \(R_B(F)\) determina unicamente \(F\) nesse domínio: para cada expoente \(n\), a divisão euclidiana fornece
\[
x=n\bmod B,\qquad y=\lfloor n/B\rfloor.
\]

### Demonstração

Se \(x_1+By_1=x_2+By_2\), então \(x_1-x_2=B(y_2-y_1)\). Como \(0\le x_1,x_2<B\), temos \(|x_1-x_2|<B\), logo \(x_1=x_2\) e \(y_1=y_2\). Assim, não há colisões entre monômios distintos; os coeficientes são recuperados exatamente pela divisão euclidiana. \(\square\)

## Aplicação ao censo AH.489–AH.490

O verificador AH.492 determina o maior primeiro expoente observado \(M\), usa \(B=M+1\), e constrói \(R_B(F_s)\) para as oito classes. A auditoria exige que o suporte codificado tenha exatamente o mesmo número de pares distintos do suporte bivariado, e que cada expoente decodifique ao par original.

## Interpretação

Esta é uma serialização univariada sem perda, não uma compressão garantida: o número de coeficientes não nulos permanece igual e o grau pode crescer. Ela preserva mais informação que a especialização Laurent \(F(t,t^{-1})\), mas não reduz por si só o volume de dados. O resultado refere-se às funções geradoras combinatórias de trocas de árvores geradoras do grafo auxiliar; não é invariante de nó ou enlace nem distribuição probabilística.
