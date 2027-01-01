# AH.7.570-C15 — normalização integral da forma de interseção livre

**Data:** 01/01/2027

## Ponto de partida

AH.505 mostrou que, no reticulado livre \(L_i=H^2(M_i;\mathbb Z)/\operatorname{Tor}\), existe uma base \((\bar z,w)\), com \(z=x_1\smile x_2\), na qual a forma de interseção tem matriz
\[
Q_i=\begin{pmatrix}0&1\\1&m_i\end{pmatrix}.
\]
AH.506 estabeleceu que os três 4-variedades são spin, logo \(w_2(M_i)=0\).

## Paridade pelo mapa de Wu

Para uma variedade orientada de dimensão quatro, a classe de Wu \(v_2=w_2+w_1^2\) coincide com \(w_2\). Como \(M_i\) é spin, \(v_2=0\). A fórmula de Wu fornece, para todo \(x\in H^2(M_i;\mathbb Z_2)\),
\[
\langle x^2,[M_i]\rangle
=\langle Sq^2(x),[M_i]\rangle
=\langle v_2x,[M_i]\rangle=0.
\]
Em particular, a redução de \(w\) tem auto-interseção nula módulo dois, portanto \(m_i\equiv0\pmod2\).

## Redução explícita à forma hiperbólica

Escreva \(m_i=2k_i\) e defina \(w'=w-k_i\bar z\). Como \(\bar z^2=0\) e \(\bar z\cdot w=1\),
\[
(w')^2=m_i-2k_i=0,\qquad \bar z\cdot w'=1.
\]
A mudança de base tem determinante um e a nova matriz é
\[
\boxed{Q_i\cong U=
\begin{pmatrix}0&1\\1&0\end{pmatrix}.}
\]
Assim, a forma de interseção no quociente livre é par, unimodular, indefinida, de assinatura \((1,1)\), e isométrica integralmente à forma hiperbólica em M1, M2 e M3.

## Limites

O resultado determina a forma de interseção no reticulado livre, não os pareamentos de ligação envolvendo a torção de \(H^2\) e \(H^3\), nem todos os produtos de graus superiores. A torção de Whitehead em \(C_{15}\) continua não resolvida.

## Verificador

\`verificadores/ah7570_c15_hyperbolic_intersection_form.py\`.

## Homologação

**Homologada computacionalmente:** CI `53065902289` (job `164321737858`) concluiu com `success` no commit `a497ac3db236f59c5682cd279eceb618edd3d3d6`, executando também as regressões de AH.505 e AH.506. O verificador confirmou, nos três modelos, a paridade de (m_i) e a mudança integral de base para (U=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)).
