# AH.7.736-C15 — centralizadores nos quocientes nilpotentes

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53123843965`; job `verify` e etapa de verificação concluídos com sucesso).

Seja \(Q_k=\Gamma/N\), \(N=2^kD\), \(A_k=\Lambda/N\) e
\[
L_k=\{w\in\Lambda:(H-I)w\in N\}.
\]
Então \(Z(Q_k)=L_k/N\), conforme AH.735.

Para uma translação \(t_v\), o comutador com o gerador de holonomia
é trivial no quociente exatamente quando \((H-I)v\in N\). Portanto
\[
C_{Q_k}(t_v)=
\begin{cases}
Q_k,&v\in L_k,\\
A_k,&v\notin L_k.
\end{cases}
\]

Para um elemento da classe de holonomia \(x=t_vg\), a multiplicação
normalizada dá
\[
(t_w)(t_vg)=(t_vg)(t_w)
\iff (H-I)w\in N,
\]
e
\[
(t_wg)(t_vg)=(t_vg)(t_wg)
\iff (H-I)(w-v)\in N.
\]
Logo
\[
\boxed{C_{Q_k}(t_vg)=L_k\;\sqcup\;(v+L_k)g
=\langle L_k,t_vg\rangle.}
\]
Esse centralizador é abeliano: \(L_k\) é um grupo de translações
abeliano e, pela definição, cada elemento de \(L_k\) comuta com
\(t_vg\). A descrição vale para M1, M2 e M3, todo \(k\ge1\).

A classificação mostra dois comportamentos para centralizadores de
translações (o grupo inteiro ou o subgrupo de translações) e um tipo
explícito para elementos na classe de holonomia. Não se conclui ainda
uma classificação completa de todos os subgrupos abelianos maximais.

## Limites

O verificador confirma as identidades matriciais de comutação para os
três modelos. A dedução das formas dos centralizadores usa a lei de
grupo semidireta e o quociente por \(N\). Não identifica a colagem
original C15 nem resolve \(Wh(C_{15})\).
