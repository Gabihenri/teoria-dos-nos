# AH.7.804-C15 — interseção afim comum das fibras M2/M3

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53141878404, job verify, etapa Verify common affine twist intersection.

## Resultado

A interseção comum é um coset afim c+W, com dim(W)=6 e
|W|=64. Na ordem x=(τ_r,τ_s) das 12 coordenadas:
\[
c=(0,0,0,1,0,0,\;0,1,0,0,0,1).
\]

Uma base de W é:
\[
\begin{aligned}
&(0,0,0,0,0,0,1,0,0,1,0,0),\\
&(0,0,0,0,0,1,0,0,0,0,0,1),\\
&(0,0,0,0,1,0,0,0,0,0,1,0),\\
&(0,0,1,0,0,0,0,1,1,1,0,1),\\
&(0,1,0,1,0,0,0,1,0,1,0,1),\\
&(1,0,0,1,0,0,0,0,0,0,1,0).
\end{aligned}
\]

Equivalentemente, x pertence à interseção se e somente se:
\[
\begin{aligned}
x_1+x_2+x_4&=1,\\
x_2+x_3+x_8&=1,\\
x_3+x_9&=0,\\
x_2+x_3+x_7+x_{10}&=0,\\
x_1+x_5+x_{11}&=0,\\
x_2+x_3+x_6+x_{12}&=1,
\end{aligned}
\quad\text{em }\mathbb F_2.
\]
As seis equações são independentes. Elas definem exatamente
64 pontos, coincidentes com A₂∩A₃.

## CI

Run 53141878404: sucesso, job verify e etapa Verify common
affine twist intersection. A CI recalculou as fibras, obteve
a base de W, o anulador e confirmou c+W=A₂∩A₃.

## Interpretação e limites

A interseção das direções tem dimensão 6. A interseção afim
é um coset dessa direção, não necessariamente um subespaço
que contenha a origem. As equações dependem da ordenação
(τ_r,τ_s) e das convenções coordenadas dos levantamentos
da AH.802; não são invariantes canônicos.

O resultado é restrito à reflexão e U_r usados em AH.802.
Não classifica as demais fibras nem decide a cisão integral.
Wh(C15) permanece em aberto.


## Errata metodológica — AH.824

O coset c+W descrito acima é a interseção dos conjuntos
de twists que satisfazem apenas SRSR=1. Como AH.824
encontrou zero levantamentos com R⁴=1 e zero com S²=1
na fibra fixa, c+W não parametriza seções D8. A
descrição linear-afim permanece válida para a equação
isolada SRSR=1; qualquer interpretação como interseção
de fibras de seções fica retirada. CI 53152377342.
