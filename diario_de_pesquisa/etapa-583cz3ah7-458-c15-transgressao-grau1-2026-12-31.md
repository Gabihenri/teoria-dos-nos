# Etapa 583-CZ.3-AH.7.458-C15 — transgressão de grau um na sequência de Cartan–Leray

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7458_c15_transgressao_grau1.py\`

## 1. Objetivo

A AH.7.457-C15 calculou a página E2, mas deixou os diferenciais em aberto. Nesta etapa determinamos o diferencial
\[
d_2^{0,1}:E_2^{0,1}=H^1(T^4;\mathbb Z)^{C_2}
\longrightarrow E_2^{2,0}=H^2(C_2;\mathbb Z)\cong\mathbb Z/2.
\]

## 2. A classe de extensão

O grupo de Bieberbach é uma extensão
\[
1\longrightarrow T_i\longrightarrow\Gamma_i
\longrightarrow C_2\longrightarrow1.
\]
Escolhendo o levantamento \(r_i:x\mapsto H_ix+a_i/2\) do gerador de \(C_2\), temos
\[
r_i^2=a_i\in T_i.
\]
A classe de extensão é representada por \(a_i\) em
\[
(T_i)^{C_2}/(I+H_i)T_i.
\]
Para um covetor integral invariável \(\lambda\in(T_i^*)^{C_2}\), a transgressão é
\[
d_2^{0,1}(\lambda)=\lambda(a_i)\pmod2.
\]
A fórmula é independente da escolha do levantamento: substituir \(a_i\) por \(a_i+(I+H_i)b\) altera o valor por \(2\lambda(b)\).

## 3. Bases invariantes e cálculo

Bases integrais de \((T_i^*)^{C_2}=\ker(H_i^T-I)\), nas coordenadas da AH.7.457, são:
\[
\begin{array}{c|cc|c}
 & \lambda_1&\lambda_2&a_i\\ \hline
M_1&(1,0,1,0)&(0,3,0,1)&(0,0,1,0)\\
M_2&(3,0,2,0)&(0,1,0,1)&(0,1,0,0)\\
M_3&(3,-1,2,0)&(0,1,0,1)&(0,1,0,0)
\end{array}
\]
Os valores são:
\[
\begin{array}{c|cc}
 &d_2(\lambda_1)&d_2(\lambda_2)\\ \hline
M_1&1&0\\
M_2&0&1\\
M_3&1&1
\end{array}
\quad\text{em }\mathbb Z/2.
\]
Logo, para cada variedade, \(d_2^{0,1}\) é sobrejetivo. O núcleo tem índice dois e posto dois em \(E_2^{0,1}\cong\mathbb Z^2\). Bases integrais dos núcleos, em coordenadas da base invariável, são:
\[
M_1:(2\lambda_1,\lambda_2),\quad
M_2:(\lambda_1,2\lambda_2),\quad
M_3:(\lambda_1+\lambda_2,\lambda_1-\lambda_2).
\]

## 4. Consequências

A sobrejetividade implica
\[
E_3^{2,0}=0,\qquad E_3^{0,1}=\ker d_2^{0,1}\cong\mathbb Z^2.
\]
A transgressão reduz o reticulado de classes integrais invariantes por índice dois, mas não reduz seu posto. Isso é compatível com o posto de \(H^1(M_i;\mathbb Z)\) já obtido na AH.7.455-C15.

## 5. Limites

O cálculo determina \(d_2^{0,1}\), mas não todos os diferenciais \(d_2^{p,q}\), nem os diferenciais posteriores, extensões aditivas ou produtos cup integrais. Não se extrapola a fórmula em grau um para todos os termos sem verificar representantes e compatibilidade multiplicativa.

**Demonstrado:** fórmula da transgressão; sobrejetividade nos três casos; núcleo de posto dois e índice dois; \(E_3^{2,0}=0\).

**Em aberto:** demais diferenciais, extensões e anel integral. Não se faz alegação de originalidade ou prioridade.
