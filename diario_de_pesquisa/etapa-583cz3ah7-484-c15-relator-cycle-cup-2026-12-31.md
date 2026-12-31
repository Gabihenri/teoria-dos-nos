# Etapa 583-CZ.3-AH.7.484-C15 — avaliação do cociclo em 2-ciclos de relações

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7484_c15_relator_cycle_cup.py\`

## 1. Construção dos 2-ciclos no complexo bar

Para uma palavra de relação \(r=s_1\cdots s_m=1\), sejam \(p_0=1\) e \(p_k=s_1\cdots s_k\). O 2-cadeia bar
\[
C_r=\sum_{k=1}^m[p_{k-1}\mid s_k]
\]
tem fronteira zero, pois os termos de grau um telescopam e \(p_m=1\). Para o cociclo global de AH.476,
\[
c(u,v)=\varphi(u)\psi(v),
\]
sua avaliação é
\[
\langle c,C_r\rangle
=\sum_{k=1}^m\varphi(p_{k-1})\psi(s_k).
\]

## 2. Relações avaliadas

Foram avaliadas as seis relações de comutação \(t_it_jt_i^{-1}t_j^{-1}\), as quatro relações de conjugação \(g t_j g^{-1}t^{-H e_j}\) e a relação \(g^2t^{-a}\).

Os vetores de valores, na ordem lexicográfica \(1\le i<j\le4\), são:

| Modelo | Comutadores | Conjugações | Quadrado |
|---|---|---|---:|
| M1 | \((6,0,2,-6,0,2)\) | \((0,3,0,1)\) | 0 |
| M2 | \((6,0,6,-4,0,4)\) | \((-3,0,-2,0)\) | 0 |
| M3 | \((-15,-13,-14,0,3,-7)\) | \((-6,0,-2,2)\) | 0 |

## 3. Interpretação e limite

As avaliações são inteiras exatas do cociclo em ciclos bar explicitamente construídos. Elas fornecem dados concretos da classe global em relação às relações da apresentação, incluindo a interação entre translações e holonomia.

Ainda não constituem coordenadas de \(H^2\): para isso, é necessário calcular as relações entre esses 2-ciclos em \(H_2(\Gamma_i;\mathbb Z)\), isto é, determinar o subgrupo de fronteiras de 3-cadeias e uma base integral do quociente. Em particular, não se infere componente torsional apenas a partir da tabela.

**Demonstrado:** a fórmula de avaliação e os 33 valores inteiros (11 por modelo).

**Em aberto:** relações integrais entre os ciclos de relações e coordenadas da classe em uma base de \(H^2\).
