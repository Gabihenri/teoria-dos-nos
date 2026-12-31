# Etapa 583-CZ.3-AH.7.474-C15 — estrutura completa do mapa cup em grau (1,1)

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7474_c15_cup_map_structure.py\`

## Resultado

Sejam \(x_1,x_2\) a base integral de \(H^1(M_i;\mathbb Z)\simeq\mathbb Z^2\) fixada na AH.7.458. A AH.7.472 provou \(x_1^2=x_2^2=0\). Pela comutatividade graduada,
\[
x_2\smile x_1=-x_1\smile x_2.
\]
Defina \(z_i=x_1\smile x_2\). A AH.7.471 mostra que a projeção de \(z_i\) ao quociente livre \(H^2(M_i;\mathbb Z)/T_i\) é primitiva e não nula. Logo \(z_i\) tem ordem infinita, independentemente de sua eventual componente em \(T_i\).

Consequentemente, o mapa bilinear
\[
\smile:H^1(M_i;\mathbb Z)\otimes H^1(M_i;\mathbb Z)
\longrightarrow H^2(M_i;\mathbb Z)
\]
tem imagem exatamente \(\mathbb Z z_i\simeq\mathbb Z\). Na base tensorial ordenada
\((x_1\otimes x_1,x_1\otimes x_2,x_2\otimes x_1,x_2\otimes x_2)\),
seu núcleo é
\[
\left\langle
x_1\otimes x_1,\;
x_1\otimes x_2+x_2\otimes x_1,\;
x_2\otimes x_2
\right\rangle.
\]
Isto determina integralmente o mapa em grau (1,1), salvo a identificação exata do elemento \(z_i\) dentro de \(H^2\), isto é, salvo sua componente em \(T_i\).

## Dados livres preservados

\[
\begin{array}{c|c|c}
&M_i&\text{projeção livre de }z_i\\\hline
M_1&(1,6)\\
M_2&(-1,6)\\
M_3&(1,-6)
\end{array}
\]
A primeira coordenada é \(\pm1\) em cada modelo, garantindo primitividade.

**Demonstrado:** imagem cíclica infinita e núcleo exato do mapa \(H^1\otimes H^1\to H^2\).

**Em aberto:** a componente torsional de \(z_i\), que exige o produto de cociclos módulo dois ou um modelo celular explícito.
