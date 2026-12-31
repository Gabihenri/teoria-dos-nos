# 32. Torção de Whitehead das autoequivalências de L(21,1)

## 32.1. Objetivo

O capítulo 31 contou as órbitas aritméticas de (a^2\equiv1\pmod n) para (n) ímpar, sem afirmar que a torção as distingue. Este capítulo realiza o primeiro teste topológico além de (C_{15}), no caso (C_{21}).

## 32.2. Multiplicadores admissíveis

Para autoaplicações de grau (+1) de (L(21,1)), os multiplicadores satisfazem (a^2\equiv1\pmod{21}). As quatro soluções são
[
1,8,13,20,
]
e as órbitas pela inversão são ({1,20}) e ({8,13}).

## 32.3. Construção da unidade residual

Para (a=8), defina
[
N=1+t+\cdots+t^{20},\qquad F_1=F_2=1+t+\cdots+t^7.
]
Como ((1-a^2)/21=-3), o terceiro fator de cadeia é
[
F_3=F_1^2-3N.
]
Ele satisfaz
[
(t-1)F_1=t^8-1,qquad (t-1)F_3=(t^8-1)F_2.
]
A sua expansão é
[
\begin{aligned}
F_3={}&-2-t+t^3+2t^4+3t^5+4t^6+5t^7+4t^8+3t^9+2t^{10}+t^{11}\\
&-t^{13}-2t^{14}-3t^{15}-3t^{16}-3t^{17}-3t^{18}-3t^{19}-3t^{20}.
\end{aligned}
]

## 32.4. Unidade integral e certificado

A matriz de multiplicação por (F_3) na base (1,t,\ldots,t^{20}) tem determinante 1. Seu inverso integral é
[
\begin{aligned}
G={}&-2+4t-3t^2+t^3+t^4-3t^5+4t^6-2t^7-t^8+3t^9-3t^{10}+2t^{11}\\
&-3t^{13}+5t^{14}-3t^{15}+2t^{17}-3t^{18}+3t^{19}-t^{20}.
\end{aligned}
]
A identidade (F_3G\equiv1\pmod{t^{21}-1}) prova que (F_3) é unidade de (mathbb Z[C_{21}]). O verificador `verificadores/ah7450_c21_torsion_unit.py` confere a multiplicação cíclica e o determinante por aritmética inteira exata.

## 32.5. Torção e comparação

Pelas convenções Davis–Kirk fixadas nos registros AH.7.405 e AH.7.410, o representante de multiplicador (8) tem torção ([F_3]^{-1}). Como (F_3(1)=1) e (F_3) não é (pm t^j), o teorema de Higman implica que sua classe tem ordem infinita em (operatorname{Wh}(C_{21})). A simetria (a\mapsto-a) dá a mesma torção para (a=13). O representante (a=1) é a identidade e (a=20) é seu par de inversão, ambos com torção zero.

Portanto
[
\tau_1=\tau_{20}=0,\qquad
\tau_8=\tau_{13}=[F_3]^{-1}\ne0,
]
e a classe não nula tem ordem infinita.

## 32.6. Limites

Não foi construída uma base integral de (operatorname{Wh}(C_{21})), nem foram calculadas coordenadas da torção. Também não se classificaram os homeomorfismos de (L(21,1)). O resultado demonstra a distinção das duas órbitas de multiplicadores neste exemplo, não uma lei geral para todos os grupos cíclicos compostos.

**Registro técnico:** AH.7.450-C21.
