# Etapa 583-CZ.3-AH.7.473-C15 — diagnóstico de Bockstein para a torção em \(H^2\)

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7473_c15_bockstein_mod2_dimensions.py\`

## 1. Pergunta

A AH.7.471 determinou a projeção livre de \(x_1\smile x_2\), mas não sua componente em \(T_i\subset H^2(M_i;\mathbb Z)\). A AH.7.473 estabelece exatamente qual informação uma computação de cohomologia módulo dois precisa fornecer para resolver essa ambiguidade.

## 2. Teorema dos coeficientes universais

Para cada \(n\), a sequência exata curta é
\[
0\longrightarrow H^n(M_i;\mathbb Z)/2H^n(M_i;\mathbb Z)
\xrightarrow{\rho_2}H^n(M_i;\mathbb F_2)
\xrightarrow{\beta}H^{n+1}(M_i;\mathbb Z)[2]
\longrightarrow0.
\]
Aqui \([2]\) denota o subgrupo anulado por multiplicação por dois; \(\beta\) é o Bockstein associado a \(0\to\mathbb Z\xrightarrow{\times2}\mathbb Z\to\mathbb F_2\to0\).

Pela AH.7.470, escrevemos \(T_1=(\mathbb Z/2)^2\) e \(T_2=T_3=\mathbb Z/2\). Se \(r_i=\dim_{\mathbb F_2}T_i\), então
\[
r_1=2,\qquad r_2=r_3=1.
\]
A sequência universal fornece:
\[
\begin{array}{c|ccc}
& M_1&M_2&M_3\\\hline
\dim H^1(-;\mathbb F_2)&4&3&3\\
\dim \operatorname{im}(\rho_2:H^1(\mathbb Z)\to H^1(\mathbb F_2))&2&2&2\\
\dim H^2(-;\mathbb F_2)&6&4&4\\
\dim \operatorname{im}(\rho_2:H^2(\mathbb Z)\to H^2(\mathbb F_2))&4&3&3\\
\dim H^3(-;\mathbb F_2)&4&3&3
\end{array}
\]
Além disso, \(\beta:H^1(M_i;\mathbb F_2)\to H^2(M_i;\mathbb Z)\) tem imagem \(T_i\), e \(\beta:H^2(M_i;\mathbb F_2)\to H^3(M_i;\mathbb Z)\) também tem imagem \(T_i\).

## 3. Critério para resolver o produto cruzado

Seja \(\bar x_j=\rho_2(x_j)\). Pela naturalidade da redução,
\[
\rho_2(x_1\smile x_2)=\bar x_1\smile\bar x_2.
\]
A projeção livre do produto já é conhecida pela AH.7.471. Para determinar a componente em \(T_i\), é necessário calcular \(\bar x_1\smile\bar x_2\) na cohomologia módulo dois e compará-la com a redução de um levantamento integral cuja projeção livre tenha as coordenadas já calculadas. A diferença pertence à imagem de \(T_i\) na sequência universal, que é injetada por \(\rho_2\).

Portanto, a ambiguidade torsional tem dimensão exatamente \(r_i\): duas coordenadas binárias em \(M_1\) e uma em \(M_2,M_3\). A dimensão, isoladamente, não determina o valor do produto. Não atribuímos coordenadas torsionais sem uma computação de cociclos ou de um modelo celular explícito.

**Demonstrado:** dimensões de \(H^1,H^2,H^3\) com coeficientes \(\mathbb F_2\), imagens das reduções integrais e imagens dos Bocksteins, a partir da cohomologia integral já homologada.

**Em aberto:** a multiplicação \(H^1(M_i;\mathbb F_2)\otimes H^1(M_i;\mathbb F_2)\to H^2(M_i;\mathbb F_2)\), que é a informação necessária para determinar a componente torsional de \(x_1\smile x_2\).
