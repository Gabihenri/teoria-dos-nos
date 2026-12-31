# Etapa 583-CZ.3-AH.7.502-C15 — mapa cup integral completo em grau (1,1)

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7502_c15_complete_h1_cup_map.py\`

## 1. Dados consolidados

Em cada modelo, \(H^1(M_i;\mathbb Z)\cong\mathbb Z^2\), com base \((x_1,x_2)\). AH.472 provou \(x_1^2=x_2^2=0\), e a anticomutatividade graduada dá \(x_2x_1=-x_1x_2\).

AH.471 determina a projeção livre de \(x_1x_2\); AH.501 determina a componente torsional pela base de \(\operatorname{Tor}(H_1,\mathbb F_2)\) e seu pareamento dual em \(\operatorname{Ext}(H_1,\mathbb Z)\):
- M1: parte livre \((1,6)\), componente torsional \((0,1)\in(\mathbb Z/2)^2\);
- M2: parte livre \((-1,6)\), componente torsional \(0\in\mathbb Z/2\);
- M3: parte livre \((1,-6)\), componente torsional \(0\in\mathbb Z/2\).

A notação torsional é relativa à base dual dos representantes \(z\) explicitados em AH.501.

## 2. Mapa bilinear

Para \(a,b,c,d\in\mathbb Z\),
\[
(ax_1+bx_2)\smile(cx_1+dx_2)
=(ad-bc)(x_1\smile x_2).
\]
Logo o mapa \(H^1\otimes H^1\to H^2\) tem imagem \(\mathbb Z\cdot(x_1x_2)\cong\mathbb Z\), pois a projeção livre do produto é primitiva e não nula em todos os modelos. Seu núcleo é gerado por
\[
x_1\otimes x_1,\quad
x_1\otimes x_2+x_2\otimes x_1,\quad
x_2\otimes x_2.
\]
A componente torsional em M1 não altera a ordem infinita do gerador da imagem; registra, contudo, um acoplamento integral genuíno que distingue M1 de M2/M3.

## 3. Verificação e limites

O verificador audita a consistência das coordenadas livres e torsionais e a forma bilinear deduzida de quadrados nulos e anticomutatividade.

**Concluído:** mapa cup integral completo em bidegrau \((1,1)\).

**Em aberto:** produtos \(H^1\times H^2\), \(H^1\times H^3\), \(H^2\times H^2\) e a determinação dos anéis integrais completos.
