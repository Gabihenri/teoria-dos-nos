# Etapa 583-CZ.3-AH.7.450-C21 — primeira comparação topológica das órbitas de multiplicadores

**Data:** 31/12/2026  
**Branch:** `main`

## 1. Escopo

Aplicamos a construção de cadeias de Davis–Kirk já usada no caso (C_{15}) às autoaplicações de grau (+1) de (L(21,1)). A congruência de admissibilidade é
[
a^2\equiv1\pmod{21},
]
cujas soluções são (1,8,13,20), em órbitas ({1,20}) e ({8,13}).

A etapa calcula a torção de um representante de cada órbita. Não pretende construir uma base integral de todo (operatorname{Wh}(C_{21})).

## 2. Órbita trivial

O representante (a=1) é a identidade. Logo
[
\boxed{\tau_1=0.}
]
A involução geométrica de conjugação complexa agrupa (a=1) com (a=20=-1), preservando a torção. Portanto (	au_{20}=0).

## 3. Representante (a=8)

Ponha
[
N=1+t+\cdots+t^{20},\qquad
F_1=F_2=1+t+\cdots+t^7.
]
Como
[
\frac{1-8^2}{21}=-3,
]
a construção Davis–Kirk fornece
[
F_3=F_1^2-3N.
]
As identidades de cadeia são
[
(t-1)F_1=t^8-1,qquad
(t-1)F_3=(t^8-1)F_2.
]
A expansão em (R=\mathbb Z[t]/(t^{21}-1)) é
[
\begin{aligned}
F_3={}&-2-t+t^3+2t^4+3t^5+4t^6+5t^7+4t^8+3t^9+2t^{10}+t^{11}\\
&-t^{13}-2t^{14}-3t^{15}-3t^{16}-3t^{17}-3t^{18}-3t^{19}-3t^{20}.
\end{aligned}
]
Em particular (F_3(1)=1).

## 4. Unidade integral: certificado exato

A matriz de multiplicação por (F_3), na base (1,t,\ldots,t^{20}), é uma matriz circulante inteira (21\times21). O determinante calculado exatamente é
[
\boxed{\det M_{F_3}=1.}
]
Seu inverso no anel é o polinômio
[
\begin{aligned}
G={}&-2+4t-3t^2+t^3+t^4-3t^5+4t^6-2t^7-t^8+3t^9-3t^{10}+2t^{11}\\
&-3t^{13}+5t^{14}-3t^{15}+2t^{17}-3t^{18}+3t^{19}-t^{20}.
\end{aligned}
]
A multiplicação cíclica exata dá
[
F_3G\equiv1\pmod{t^{21}-1}.
]
Logo (F_3\in\mathbb Z[C_{21}]^\times), não apenas nos anéis ciclotômicos racionais.

## 5. Torção e ordem

Com as convenções de Davis–Kirk fixadas nas etapas AH.7.405 e AH.7.410, a torção do representante (a=8) é
[
\boxed{\tau_8=[F_3]^{-1}\in\operatorname{Wh}(C_{21}).}
]
A unidade é normalizada, pois (F_3(1)=1), e não é um elemento trivial (\pm t^j): sua expansão tem vários coeficientes não nulos.

Pelo teorema de Higman para unidades de ordem finita em anéis de grupo de grupos abelianos finitos, uma unidade de torção em (\mathbb Z[C_{21}]) pertence a (\pm C_{21}). Assim (F_3) não tem ordem finita módulo (\pm C_{21}), e
[
\boxed{[F_3]\text{ e }[F_3]^{-1}\text{ têm ordem infinita em }\operatorname{Wh}(C_{21}).}
]
Em particular (\tau_8\ne0). Pela simetria de inversão, (\tau_{13}=\tau_8).

## 6. Comparação das órbitas

[
\boxed{
\begin{array}{c|c}
\text{multiplicadores}&\text{torção em }\operatorname{Wh}(C_{21})\\\hline
1,20&0\\
8,13&[F_3]^{-1}\ne0\text{, de ordem infinita}
\end{array}}
]
Portanto, assim como em (C_{15}), as duas órbitas aritméticas de sinal são distinguidas pela torção de Whitehead neste caso (C_{21}).

## 7. Limites

- O posto de (\operatorname{Wh}(C_{21})) não foi calculado nesta etapa.
- Não foi construída uma base integral de (\operatorname{Wh}(C_{21})), nem coordenadas para (\tau_8).
- Não se classificaram todos os homeomorfismos de (L(21,1)).
- O padrão observado em (15) e (21) não é declarado teorema para todo módulo composto.

A verificação é um cálculo algébrico exato da matriz circulante e da identidade (F_3G=1). Não houve CI remota nesta etapa.

## 8. Referências e encadeamento

- Convenções e construção Davis–Kirk: AH.7.405 e AH.7.410.
- Simetria geométrica de (a\mapsto-a): AH.7.417–418.
- Contagem aritmética das órbitas: AH.7.449.
- Teorema de Higman sobre unidades de torção em anéis de grupo abelianos finitos.

**Classificação:** cálculo de cadeia e unidade integral certificados por identidade exata; não trivialidade e ordem infinita deduzidas do teorema de Higman. Não se faz alegação de originalidade ou prioridade.
