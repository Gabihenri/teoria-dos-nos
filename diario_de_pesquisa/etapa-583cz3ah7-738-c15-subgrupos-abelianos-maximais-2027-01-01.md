# AH.7.738-C15 — subgrupos abelianos maximais de \(Q_k\)

**Data:** 2027-01-01  
**Estado:** demonstração estrutural registrada; CI dedicada pendente.

Escreva \(Q_k=\Gamma/N\), \(N=2^kD\), \(A_k=\Lambda/N\) e
\[
L_k=\{w\in\Lambda:(H-I)w\in N\}.
\]
Como \(D=(H-I)\Lambda\) tem posto 2 e \(H-I\) induz
\(\Lambda/L_k\cong D/2^kD\), temos
\[
[\Lambda:L_k]=2^{2k}.
\]
Além disso \(D\subseteq L_k\), pois \((H-I)D=-2D\subseteq2^kD\)
para \(k\ge1\).

Há dois tipos de subgrupos abelianos maximais:

1. O subgrupo de translações \(A_k\). Ele é auto-centralizador:
nenhum elemento com holonomia centraliza todas as translações, pois
isso exigiria \(D\subseteq2^kD\), falso.
2. Para cada classe \(v+L_k\in\Lambda/L_k\), o subgrupo
\[
B_v=L_k/N\;\sqcup\;(v+L_k)g/N
=\langle L_k/N,t_vgN\rangle.
\]
Pela AH.736, \(B_v=C_{Q_k}(t_vg)\), logo é abeliano e
auto-centralizador. Qualquer subgrupo abeliano que contenha um
elemento com holonomia está contido nesse centralizador; portanto
os \(B_v\) são precisamente os maximais abelianos desse tipo.

Duas classes \(v+L_k\) diferentes produzem subgrupos diferentes.
Assim, existem exatamente
\[
\boxed{1+2^{2k}}
\]
subgrupos abelianos maximais: \(A_k\) e os \(2^{2k}\) subgrupos
\(B_v\).

Todos são normais. Para \(B_v\), conjugação por translação altera
\(v\) por um elemento de \(D\subseteq L_k\); conjugação por \(g\)
substitui \(v\) por \(Hv\), e \(Hv-v\in D\subseteq L_k\).
O subgrupo \(A_k\) é normal por construção.

O resultado vale para M1, M2 e M3 e todo \(k\ge1\). A CI testa as
identidades matriciais e a estrutura de reticulado para \(k=1,\ldots,8\);
a contagem geral decorre da prova de índice acima.

## Limites

Não se afirma que os três modelos sejam a própria colagem C15.
Não há conclusão sobre \(Wh(C_{15})\) nem sobre equivalência topológica.
