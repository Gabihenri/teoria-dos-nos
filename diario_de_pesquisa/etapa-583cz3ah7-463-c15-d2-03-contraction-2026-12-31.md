# Etapa 583-CZ.3-AH.7.463-C15 — diferencial \(d_2^{0,3}\) por contração

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7463_c15_d2_03_contraction.py\`

## 1. Objetivo

Na sequência de Cartan–Leray
\[
E_2^{p,q}=H^p(C_2,\Lambda^qT_i^*),
\]
calculamos
\[
d_2^{0,3}:E_2^{0,3}\longrightarrow E_2^{2,2}.
\]

## 2. Fórmula

O diferencial é o produto cup com a classe de extensão \(a_i=r_i^2\in H^2(C_2,T_i)\), seguido da contração
\[
\Lambda^3T_i^*\otimes T_i\longrightarrow\Lambda^2T_i^*.
\]
Para \(\omega\in(\Lambda^3T_i^*)^{C_2}\),
\[
\boxed{d_2^{0,3}(\omega)=[\iota_{a_i}\omega]\in
\frac{(\Lambda^2T_i^*)^{C_2}}{(I+\Lambda^2H_i^T)\Lambda^2T_i^*}.}
\]
A convenção é
\[
\iota_a(e_i^*\wedge e_j^*\wedge e_k^*)=
a_i e_j^*\wedge e_k^*-a_j e_i^*\wedge e_k^*
+a_k e_i^*\wedge e_j^*.
\]

## 3. Grupos e representantes

Em todos os três casos, \(E_2^{0,3}\cong\mathbb Z^2\). Bases integrais dos invariantes são:
\[
\begin{array}{c|cc}
M_1&e_1^*\wedge e_2^*\wedge e_4^*&e_1^*\wedge e_2^*\wedge e_3^*\\
M_2&e_1^*\wedge e_2^*\wedge e_4^*&e_1^*\wedge e_3^*\wedge e_4^*\\
M_3&e_1^*\wedge e_2^*\wedge e_4^*&e_1^*\wedge e_3^*\wedge e_4^*
\end{array}
\]
O termo de destino é:
\[
E_2^{2,2}\cong
\begin{cases}
(\mathbb Z/2)^2,&M_1,\\
0,&M_2,M_3.
\end{cases}
\]
Em \(M_1\), a contração do primeiro gerador é zero e a do segundo é \(e_1^*\wedge e_2^*\), cuja classe é não nula e tem ordem dois no quociente. Assim a imagem tem ordem dois. Em \(M_2,M_3\), o grupo-alvo já é nulo, logo o diferencial é nulo.

## 4. Consequências em \(E_3\)

\[
\begin{array}{c|c|c|c}
& E_2^{0,3}&\operatorname{im}d_2^{0,3}&E_3^{0,3}\\ \hline
M_1&\mathbb Z^2&\mathbb Z/2&\text{núcleo de índice }2\\
M_2&\mathbb Z^2&0&\mathbb Z^2\\
M_3&\mathbb Z^2&0&\mathbb Z^2
\end{array}
\]
Além disso, \(E_3^{2,2}\cong\mathbb Z/2\) em \(M_1\) e é nulo em \(M_2,M_3\).

## 5. Limites

O cálculo determina \(d_2^{0,3}\) e a parte correspondente de \(E_3\). Não determina todos os diferenciais restantes, extensões aditivas ou o anel integral completo. Não se faz alegação de originalidade ou prioridade.

**Demonstrado:** bases integrais de \(E_2^{0,3}\); grupos \(E_2^{2,2}\); contrações; imagem e núcleo de \(d_2^{0,3}\).

**Em aberto:** demais diferenciais, extensões aditivas e produtos cup integrais.


## Errata AH.7.468-C15

A etapa calculou corretamente a imagem de \(d_2^{0,3}\), mas a afirmação \(E_3^{2,2}\cong\mathbb Z/2\) em \(M_1\) considerava apenas o cokernel da entrada. A AH.7.468 calculou a saída \(d_2^{2,2}\): seu núcleo tem ordem dois em \(M_1\), exatamente a ordem da imagem entrante; pela identidade \(d_2^2=0\), os subgrupos coincidem. Portanto \(E_3^{2,2}=0\) nos três modelos.
