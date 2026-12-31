# Etapa 583-CZ.3-AH.7.460-C15 — diferencial \(d_2^{0,2}\) por contração com a classe de extensão

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7460_c15_d2_02_contraction.py\`

## 1. Problema

Na sequência de Cartan–Leray
\[
E_2^{p,q}=H^p(C_2,H^q(T^4;\mathbb Z))
\Longrightarrow H^{p+q}(M_i;\mathbb Z),
\]
consideramos
\[
d_2^{0,2}:E_2^{0,2}=(\Lambda^2T_i^*)^{C_2}
\longrightarrow E_2^{2,1}=H^2(C_2,T_i^*).
\]

## 2. Fórmula da transgressão

A extensão de Bieberbach é representada por \(a_i=r_i^2\in T_i^{C_2}\). A transgressão em grau dois é a contração com essa classe:
\[
d_2^{0,2}(\omega)=[\iota_{a_i}\omega]
\in (T_i^*)^{C_2}/(I+H_i^T)T_i^*.
\]
Para \(\omega=\sum_{j<k}c_{jk}\,e_j^*\wedge e_k^*\), a convenção é
\[
\iota_a(e_j^*\wedge e_k^*)=
e_j^*(a)e_k^*-e_k^*(a)e_j^*.
\]
A classe está no quociente de invariantes por normas, que é precisamente \(H^2(C_2,T_i^*)\). A fórmula é a versão de grau dois do emparelhamento com a classe de extensão; não se deve confundir o representante covetor \(\iota_a\omega\) com sua classe no quociente.

## 3. Reticulados invariantes

Na base exterior ordenada \((e_1^*\wedge e_2^*,e_1^*\wedge e_3^*,e_1^*\wedge e_4^*,e_2^*\wedge e_3^*,e_2^*\wedge e_4^*,e_3^*\wedge e_4^*)\), bases integrais de \((\Lambda^2T_i^*)^{C_2}\) obtidas por Smith são:

\[
\begin{aligned}
M_1:\quad&
\omega_{11}=e_1^*\wedge e_3^*-3e_2^*\wedge e_3^*+e_3^*\wedge e_4^*,\\
&\omega_{12}=e_1^*\wedge e_2^*;\\[2mm]
M_2:\quad&
\omega_{21}=-3e_1^*\wedge e_2^*+2e_2^*\wedge e_3^*-2e_3^*\wedge e_4^*,\\
&\omega_{22}=e_1^*\wedge e_3^*;\\[2mm]
M_3:\quad&
\omega_{31}=-3e_1^*\wedge e_2^*+2e_2^*\wedge e_3^*+e_2^*\wedge e_4^*-2e_3^*\wedge e_4^*,\\
&\omega_{32}=e_1^*\wedge e_3^*.
\end{aligned}
\]
Essas bases são bases integrais do núcleo, não apenas bases do espaço próprio racional.

## 4. Contração e classe no alvo

As contrações são:
\[
\begin{array}{c|cc}
 &\iota_{a_i}\omega_{i1}&\iota_{a_i}\omega_{i2}\\ \hline
M_1&(0,3,0,1)&0\\
M_2&(3,0,2,0)&0\\
M_3&(3,0,2,1)&0
\end{array}
\]
Para \(M_1\), o covetor \((0,3,0,1)\) não pertence a \((I+H_1^T)T_1^*\): as duas últimas equações relevantes exigiriam simultaneamente \(2x_4=1\) e \(6x_4=3\), sem solução inteira. Sua classe é não nula de ordem dois em \(H^2(C_2,T_1^*)\). Logo \(d_2^{0,2}\) tem imagem \(\mathbb Z/2\) e núcleo de índice dois em \(E_2^{0,2}\cong\mathbb Z^2\).

Para \(M_2\), \((3,0,2,0)=(I+H_2^T)(0,0,1,0)\); para \(M_3\), \((3,0,2,1)=(I+H_3^T)(0,0,1,0)\). Portanto as duas classes são nulas no quociente e
\[
d_2^{0,2}=0\quad\text{em }M_2,M_3.
\]

## 5. Consequências na página E3

\[
\begin{array}{c|c|c}
 &\operatorname{im}d_2^{0,2}&E_3^{0,2}\\ \hline
M_1&\mathbb Z/2&\mathbb Z^2\text{ com índice }2\\
M_2&0&\mathbb Z^2\\
M_3&0&\mathbb Z^2
\end{array}
\]
A primeira variedade perde uma classe de ordem dois do termo \(E_2^{2,1}\) por imagem de \(d_2^{0,2}\); nas outras duas, essa imagem não ocorre. Isso evidencia uma diferença adicional na sequência espectral integral.

## 6. Limites

O cálculo determina \(d_2^{0,2}\), mas não todos os diferenciais que chegam ou saem de \(E_2^{p,q}\), nem as extensões aditivas finais. Também não determina sozinho o anel integral: produtos cup e possíveis extensões multiplicativas continuam a exigir análise.

**Demonstrado:** bases integrais dos invariantes em grau dois; fórmula de contração; \(d_2^{0,2}\) tem imagem \(\mathbb Z/2\) em \(M_1\) e é zero em \(M_2,M_3\).

**Em aberto:** diferenciais restantes, extensões e anel integral completo. Não se faz alegação de originalidade ou prioridade.
