# Etapa 583-CZ.3-AH.7.498-C15 — detecção módulo dois da componente torsional do produto cup

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7498_c15_mod2_torsion_detection.py\`

## 1. UCT e dimensões

Dos grupos integrais já determinados:
\[
H^2(M_i;\mathbb Z)\cong\mathbb Z^2\oplus T_i,\quad
T_1=(\mathbb Z/2)^2,\quad T_2=T_3=\mathbb Z/2.
\]
Pela dualidade e UCT, \(\operatorname{Tor}H^3(M_i;\mathbb Z)\cong\operatorname{Tor}H_2(M_i;\mathbb Z)=T_i\). A sequência de coeficientes
\(0\to\mathbb Z\xrightarrow{\cdot2}\mathbb Z\to\mathbb F_2\to0\)
produz
\[
0\to H^2(M_i;\mathbb Z)/2
\xrightarrow{\rho}H^2(M_i;\mathbb F_2)
\xrightarrow{\beta}H^3(M_i;\mathbb Z)[2]\to0.
\]
Logo:
- M1: dimensões \(4+2=6\);
- M2/M3: dimensões \(3+1=4\).

## 2. Injetividade da redução na torção

Como \(H^2(M_i;\mathbb Z)\) não tem 4-torção, a redução \(\rho\) é injetiva na sua parte de 2-torção. De fato,
\[
\ker(\rho)=2H^2,\qquad
2H^2\cap H^2[2]=0.
\]
Portanto, se \(x_1\smile x_2\) tiver componente torsional não nula, essa componente não desaparece ao reduzir módulo dois.

## 3. Critério para decidir a componente torsional

O produto integral já tem projeção livre primitiva não nula, calculada em AH.471. Para decidir se há também uma componente torsional, é necessário calcular o produto
\[
\bar x_1\smile\bar x_2\in H^2(M_i;\mathbb F_2)
\]
e compará-lo com a redução da classe integral cuja coordenada livre é a já conhecida. A diferença, se não nula na imagem de \(\rho\), identifica precisamente a componente torsional. As dimensões de UCT isoladamente não fornecem esse produto.

## 4. Estado

**Demonstrado:** dimensões de \(H^2(M_i;\mathbb F_2)\), dimensões da imagem da redução e injetividade da redução sobre \(H^2[2]\).

**Em aberto:** produto cup módulo dois de \(\bar x_1,\bar x_2\), e portanto a componente torsional específica do produto integral.
