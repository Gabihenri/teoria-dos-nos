# Etapa 583-CZ.3-AH.7.511-C15 — redução módulo dois do produto integral de grau um

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7511_c15_reduce_integral_cup_mod2.py\`

## 1. Mapa de coeficientes

A sequência exata
\[
0\to H^2(M_i;\mathbb Z)/2
\xrightarrow{\rho_2}H^2(M_i;\mathbb F_2)
\xrightarrow{\beta}H^3(M_i;\mathbb Z)[2]\to0
\]
mostra que a redução é injetiva no quociente integral por 2. Portanto, para \(x_1,x_2\in H^1(M_i;\mathbb Z)\),
\[
\rho_2(x_1)\smile\rho_2(x_2)=\rho_2(x_1\smile x_2),
\]
e as coordenadas são obtidas reduzindo módulo dois as coordenadas integrais da AH.502.

## 2. Coordenadas

Na decomposição escolhida em AH.502:
- M1: parte livre \((1,6)\mapsto(1,0)\), parte torsional \((0,1)\mapsto(0,1)\);
- M2: parte livre \((-1,6)\mapsto(1,0)\), parte torsional \(0\mapsto0\);
- M3: parte livre \((1,-6)\mapsto(1,0)\), parte torsional \(0\mapsto0\).

Logo \(\bar x_1\smile\bar x_2\) é não nulo nos três modelos, pois sua projeção livre módulo dois é não nula. Em M1 há ainda componente proveniente da redução da classe integral torsional; em M2/M3 essa componente é zero.

## 3. Limites

Este cálculo determina o produto de duas classes que são reduções de classes integrais. Não determina os produtos envolvendo as classes adicionais de \(H^1(M_i;\mathbb F_2)\) que não levantam integralmente, nem toda a multiplicação \(H^1(F_2)\otimes H^1(F_2)\to H^2(F_2)\). Também não contradiz AH.499: a anulação de \(Sq^1(\bar x_1\bar x_2)\) significa que o produto está no núcleo do Bockstein, coerente com o fato de ser redução de uma classe integral.

**Demonstrado:** coordenadas e não anulação do produto das duas reduções integrais.

Verificador: \`verificadores/ah7511_c15_reduce_integral_cup_mod2.py\`.
