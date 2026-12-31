# Etapa 583-CZ.3-AH.7.505-C15 — restrição da forma de interseção pela dualidade de Poincaré

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7505_c15_intersection_form_constraints.py\`

## 1. Hipóteses estabelecidas

Cada \(M_i\) é uma variedade fechada, conexa e orientável de dimensão quatro. Já temos \(H^2(M_i;\mathbb Z)\cong\mathbb Z^2\oplus T_i\), com \(T_i\) finito, e \(z=x_1\smile x_2\) tem projeção livre primitiva (AH.471/502). Pela AH.504, \(z^2=0\).

## 2. Consequência da dualidade

A forma de interseção sobre
\[
L_i=H^2(M_i;\mathbb Z)/\operatorname{Tor}
\]
é unimodular e simétrica, por dualidade de Poincaré e universal coefficients. Seja \(\bar z\in L_i\) a classe primitiva isotrópica. Como \(L_i\) é unimodular, existe \(w\in L_i\) com \(\bar z\cdot w=1\) (após trocar o sinal de \(w\)). A dupla \((\bar z,w)\) é uma base integral: se o índice do sublattice fosse \(d>1\), o determinante da matriz de Gram seria divisível por \(d^2\), contradizendo unimodularidade.

Logo, em uma base integral adequada:
\[
Q_i=\begin{pmatrix}0&1\\1&m_i\end{pmatrix},\qquad m_i\in\mathbb Z.
\]
O determinante é \(-1\), e a assinatura é \((1,1)\). O valor/paridade de \(m_i\) não é determinado nesta etapa. A forma é par se \(m_i\) é par e ímpar se \(m_i\) é ímpar; isso exige informação adicional (por exemplo, \(w_2(M_i)\) ou uma avaliação geométrica).

## 3. Limites

A componente torsional não participa da forma de interseção inteira com valores em \(H^4\cong\mathbb Z\), pois qualquer homomorfismo de um grupo finito para \(\mathbb Z\) é zero. Esta etapa não calcula o produto de \(z\) com o outro gerador de \(H^2\) como classe em \(H^3\), nem a paridade \(m_i\).

**Demonstrado:** forma livre unimodular, isotrópica primitiva \(\bar z\), forma normal \(\left(\begin{smallmatrix}0&1\\1&m_i\end{smallmatrix}\right)\), assinatura \((1,1)\).

**Em aberto:** paridade/valor de \(m_i\), produtos \(H^1\times H^2\) restantes e produtos torsionais.
