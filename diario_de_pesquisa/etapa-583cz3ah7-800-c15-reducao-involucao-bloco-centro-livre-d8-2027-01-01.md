# AH.7.800-C15 — redução da relação D8 no bloco central livre

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53140688176, job verify, etapa Verify D8 free-center involution reduction.

## Redução algébrica

Nos levantamentos individuais de AH.798, os blocos livres
U_r,U_s∈GL(2,Z) pertencem ao mesmo coset módulo 2:
\[
U_r\equiv U_s\equiv T=
\begin{pmatrix}1&0\\1&1\end{pmatrix}\pmod2.
\]
A relação SRSR=1 impõe no bloco livre
\[
(U_sU_r)^2=I.
\]
Defina X=U_sU_r. Então X∈GL(2,Z), X≡I (mod 2) e X²=I.
Reciprocamente, qualquer involução X∈GL(2,Z) congruente
à identidade, junto com qualquer U_r≡T, determina
\[
U_s=XU_r^{-1},
\]
que também satisfaz U_s≡T e a relação no bloco livre.

## Classificação das involuções

Toda involução X∈GL(2,Z) com X≡I (mod 2) é de um dos tipos:
\[
X=I,\quad X=-I,
\]
ou
\[
X=\begin{pmatrix}a&b\\c&-a\end{pmatrix},\quad
a\text{ ímpar},\ b,c\text{ pares},\quad a^2+bc=1.
\]
Nos dois primeiros casos X tem determinante +1; no terceiro,
det X=-1 e X é uma reflexão integral. A condição é necessária
e suficiente. Logo, não se pode restringir X a ±I: existem
infinitas reflexões possíveis.

Exemplo:
\[
X=\begin{pmatrix}3&2\\-4&-3\end{pmatrix},\quad
U_r=\begin{pmatrix}1&0\\1&1\end{pmatrix},\quad
U_s=XU_r^{-1}=\begin{pmatrix}1&2\\-1&-3\end{pmatrix}.
\]
Ambos U_r,U_s pertencem ao coset T módulo 2 e (U_sU_r)²=I.
Este exemplo já sai da janela |U_ij|≤2 da AH.796.

## CI

Run 53140688176: sucesso. O verificador enumerou 244 matrizes
de Gamma(2) na janela [-8,8], identificou 60 involuções,
testou 2400 pares (U_r,X) e verificou a fórmula de reconstrução.
O exemplo explícito acima foi igualmente validado.

## Limites

Esta etapa resolve exatamente a projeção da relação D8
no bloco central livre U. Ainda é necessário impor as
equações nos blocos finitos B,F e nos seis parâmetros de
twist τ. Não classifica seções integrais completas, não
decide a cisão e não identifica os modelos auxiliares com
a colagem topológica original C15. Wh(C15) permanece aberto.
