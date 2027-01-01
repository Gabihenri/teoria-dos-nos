# AH.7.580-C15 — arranjo periódico de hiperplanos

**Data:** 01/01/2027

## Construção exata

No recobrimento \(\mathbb R^4\), considere a involução afim \(f(x)=Hx+a/2\). Começamos com a família periódica de hiperplanos coordenados
\[
x_i=k/2,\qquad k\in\mathbb Z,\quad i=1,\ldots,4.
\]
Sua imagem por \(f\) é
\[
\sum_j H_{ij}x_j=(k-a_i)/2.
\]
Como \(k\) percorre todos os inteiros, em cada direção linha de \(H\) aparecem os dois deslocamentos módulo inteiros. A união da família coordenada com sua imagem é finita módulo \(\mathbb Z^4\), racional e \(f\)-invariante: \(f\) troca as duas famílias e \(f^2\) é uma translação integral.

As componentes do complemento do arranjo, juntamente com suas faces, determinam uma decomposição poliédrica periódica finita no toro. Um refinamento baricêntrico da estrutura de faces poderá torná-la simplicial.

## Verificação e limite

O verificador confirma exatamente \(H^2=I\), \(Ha=a\) e a inclusão das duas famílias no arranjo finito de classes de hiperplanos. Ele não enumera as células de dimensão quatro, não prova regularidade de cada interseção, não produz o poset de faces nem as matrizes de fronteira. Portanto, esta etapa é um avanço na construção da decomposição, mas ainda não constitui o complexo celular finito requerido.

## Próxima etapa

AH.581: construir o poset de faces do arranjo no quociente toroidal, com representantes racionais, incidências e ação de \(f\); verificar que a subdivisão baricêntrica induz uma ação simplicial livre.
