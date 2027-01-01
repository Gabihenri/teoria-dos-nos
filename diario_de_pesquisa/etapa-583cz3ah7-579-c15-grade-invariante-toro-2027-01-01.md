# AH.7.579-C15 — grade racional invariante e critério de subdivisão

**Data:** 01/01/2027

## Construção

Considere o toro \(T^4=\mathbb R^4/\mathbb Z^4\) e a aplicação afim
\[
f(x)=Hx+\frac a2\pmod{\mathbb Z^4}.
\]
Nos três modelos, \(H^2=I\), \(Ha=a\) e \(a\in\mathbb Z^4\), de modo que \(f^2(x)=x+a=x\) no toro.

A grade \(G_N=(N^{-1}\mathbb Z^4)/\mathbb Z^4\), para \(N\) par, é preservada por \(f\): em coordenadas inteiras módulo \(N\), a ação é \(x\mapsto Hx+(N/2)a\pmod N\). Para \(N=2\), o verificador enumera os 16 vértices e confirma que a aplicação é uma involução permutacional nos três modelos.

## O que isso permite

A grade finita é apenas um conjunto de vértices; não é, por si só, uma triangulação compatível. Para obter uma estrutura simplicial equivariável, toma-se uma decomposição poliédrica racional finita do toro e seu refinamento comum com a imagem afim. Como a ação tem ordem dois, a união das órbitas de células e o refinamento comum são finitos e invariantes. A subdivisão baricêntrica fornece um complexo simplicial finito com ação simplicial.

Pela ação livre já estabelecida em AH.457, o quociente desse complexo modela o espaço plano \(T^4/\langle f\rangle\).

## Limites

O argumento estabelece um critério construtivo de existência, mas o verificador só certifica a invariância da grade de vértices e a identidade \(f^2=1\) no toro. Ele não gera a lista de células do refinamento, não calcula matrizes de fronteira, não constrói comparação com o bar e não determina \(H_3(\mathbb F_2)\).

## Próxima etapa

AH.580: tornar explícito o refinamento poliédrico comum, codificando faces e incidências e verificando a ação simplicial antes de calcular homologia.
