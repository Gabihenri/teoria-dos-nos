# Etapa 583-CZ.3-AH.7.485-C15 — coinvariantes integrais de H₂(T⁴)

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7485_c15_h2_torus_coinvariants.py\`

## 1. Ação em homologia de grau dois

A parte linear \(H_i\) da involução afim age em \(H_2(T^4;\mathbb Z)\cong\Lambda^2\mathbb Z^4\) por \(\Lambda^2H_i\). Na base ordenada
\[
(e_1\wedge e_2,e_1\wedge e_3,e_1\wedge e_4,
e_2\wedge e_3,e_2\wedge e_4,e_3\wedge e_4),
\]
o grupo de coinvariantes é o cokernel integral de \(I-\Lambda^2H_i\).

## 2. Forma normal de Smith

O cálculo exato por divisores determinantes fornece:
\[
\operatorname{SNF}(I-\Lambda^2H_1)
=\operatorname{diag}(2,2,2,2,0,0),
\]
\[
\operatorname{SNF}(I-\Lambda^2H_2)
=\operatorname{SNF}(I-\Lambda^2H_3)
=\operatorname{diag}(1,1,2,2,0,0).
\]
Consequentemente,
\[
H_0(C_2;H_2(T^4;\mathbb Z))
\cong
\begin{cases}
\mathbb Z^2\oplus(\mathbb Z/2)^4,&M1,\\
\mathbb Z^2\oplus(\mathbb Z/2)^2,&M2,M3.
\end{cases}
\]

## 3. Produto cup e descida ao quociente de coinvariantes

A avaliação do produto cup em ciclos de comutadores coincide com a forma alternada \(x\wedge y\), cujas coordenadas são:
\[
M1:(6,0,2,-6,0,2),\quad
M2:(6,0,6,-4,0,4),\quad
M3:(-6,0,-6,4,2,-4).
\]
Verificou-se exatamente que cada funcional anula a imagem de \(I-\Lambda^2H_i\). Portanto, ele desce a um homomorfismo bem definido nos coinvariantes acima.

## 4. Limite espectral

Esse grupo é precisamente o termo \(E^2_{0,2}=H_0(C_2;H_2(T^4;\mathbb Z))\) da sequência espectral homológica de Cartan–Leray/Lyndon–Hochschild–Serre. Não é, por si só, \(H_2(M_i;\mathbb Z)\): ainda podem atuar diferenciais entrantes, e o grupo total também contém outros termos de filtração. Assim, a torção \((\mathbb Z/2)^4\) ou \((\mathbb Z/2)^2\) calculada aqui não deve ser confundida com a torção final do quociente.

**Demonstrado:** matrizes \(\Lambda^2H_i\), forma normal de Smith dos coinvariantes e descida do funcional \(x\wedge y\).

**Em aberto:** diferenciais da sequência espectral homológica e extensões necessárias para reconstruir \(H_2(M_i;\mathbb Z)\).
