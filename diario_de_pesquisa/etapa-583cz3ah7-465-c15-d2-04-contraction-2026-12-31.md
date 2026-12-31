# Etapa 583-CZ.3-AH.7.465-C15 — diferencial \(d_2^{0,4}\)

**Data:** 31/12/2026  
**Sequência:** Cartan–Leray \(E_2^{p,q}=H^p(C_2,\Lambda^qT_i^*)\)  
**Verificador:** \`verificadores/ah7465_c15_d2_04_contraction.py\`

## 1. Objetivo e fórmula

Calculamos
\[
d_2^{0,4}:E_2^{0,4}\longrightarrow E_2^{2,3}.
\]
Como \(\det H_i=1\), o gerador de volume \(e_1^*\wedge e_2^*\wedge e_3^*\wedge e_4^*\) é invariante e \(E_2^{0,4}\cong\mathbb Z\). O diferencial é o produto cup com a classe de extensão \(a_i\), seguido da contração:
\[
d_2^{0,4}(\omega)=[\iota_{a_i}\omega].
\]
Na base ordenada \((e_{123},e_{124},e_{134},e_{234})\),
\[
\iota_a(e_{1234})=-a_4e_{123}+a_3e_{124}-a_2e_{134}+a_1e_{234}.
\]

## 2. Alvos e classes

As bases integrais de \((\Lambda^3T_i^*)^{C_2}\) são:
\[
M_1:\ (e_{123},e_{124}),\qquad
M_2,M_3:\ (e_{124},e_{134}).
\]
A apresentação integral do alvo é
\[
E_2^{2,3}=(\Lambda^3T_i^*)^{C_2}/(I+\Lambda^3H_i^T)\Lambda^3T_i^*.
\]
As formas normais de Smith dão
\[
E_2^{2,3}\cong
\begin{cases}
(\mathbb Z/2)^2,&M_1,\\
\mathbb Z/2,&M_2,\\
\mathbb Z/2,&M_3.
\end{cases}
\]
A contração do gerador de volume tem coordenadas \((0,1)\) em \(M_1\) e \((0,-1)\) em \(M_2,M_3\), nas bases invariantes acima. Em cada caso sua classe é não nula e tem ordem dois.

## 3. Resultado

Logo
\[
\operatorname{im}d_2^{0,4}\cong\mathbb Z/2
\]
nas três variedades. Como o domínio é \(\mathbb Z\), o núcleo é \(2\mathbb Z\cong\mathbb Z\). Os cokernels são:
\[
E_3^{2,3}\cong
\begin{cases}
\mathbb Z/2,&M_1,\\
0,&M_2,M_3.
\end{cases}
\qquad
E_3^{0,4}\cong\mathbb Z.
\]

## 4. Limites

Este cálculo fecha apenas \(d_2^{0,4}\). Não determina diferenciais \(d_r\) posteriores, extensões aditivas nem o anel integral de cohomologia. A sobrevivência em \(E_3\) não é identificada automaticamente com uma classe final de \(H^*(M_i;\mathbb Z)\).

**Demonstrado:** invariância do volume, grupos-alvo, contração, imagem, núcleo e cokernel por Smith integral.

**Em aberto:** diferenciais posteriores e extensões aditivas.


## Errata AH.7.468-C15

A etapa calculou corretamente a imagem de \(d_2^{0,4}\) e o núcleo \(E_3^{0,4}\cong 2\mathbb Z\). A afirmação anterior sobre \(E_3^{2,3}\) considerava apenas a imagem entrante. A AH.7.468 calculou também \(d_2^{2,3}\) e mostrou que seu núcleo tem ordem dois em cada modelo, igual à imagem entrante de \(d_2^{0,4}\). Como \(d_2^2=0\), os subgrupos coincidem e \(E_3^{2,3}=0\) nos três modelos.
