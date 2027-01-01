# AH.7.800-C15 — redução da relação D8 no bloco central livre

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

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

As involuções integrais X≡I (mod 2) têm necessariamente a forma
\[
X=\begin{pmatrix}a&b\\c&-a\end{pmatrix},\quad
a\text{ ímpar},\ b,c\text{ pares},\quad a^2+bc=1.
\]
A condição é equivalente a X²=I; como X²=I, X é invertível
integral automaticamente (det X=-1), salvo os casos ±I,
que também satisfazem a equação e são incluídos separadamente.

## Consequência

A equação matricial no bloco livre não força X=I ou -I.
Há infinitas reflexões possíveis; por exemplo,
\[
X=\begin{pmatrix}3&2\\-4&-3\end{pmatrix}
\]
é uma involução congruente à identidade módulo 2.
Portanto, reduzir a relação apenas a U_s=±U_r^{-1}
seria incorreto: existem involuções de determinante -1.

## Escopo e lacunas

Esta etapa resolve exatamente a projeção da relação D8
no bloco central livre U. Ainda é necessário impor as
equações nos blocos finitos B,F e nos seis parâmetros de
twist τ. Não classifica seções integrais completas, não
decide a cisão e não identifica os modelos auxiliares com
a colagem topológica original C15. Wh(C15) permanece aberto.
