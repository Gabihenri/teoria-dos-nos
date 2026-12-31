# Etapa 583-CZ.3-AH.7.455-C15 — orientabilidade, Betti e homologia integral das variedades planas

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7455_c15_flat_manifold_topology.py\`

## 1. Objeto

As etapas AH.7.453–454-C15 produziram três grupos de Bieberbach \(E_1,E_2,E_3\), dois a dois não isomorfos, com redes de translações \(T_i\cong\mathbb Z^4\) e holonomia efetiva \(C_2\). Esta etapa calcula invariantes topológicos das variedades compactas planas correspondentes.

As matrizes de holonomia, nas bases integrais documentadas na AH.7.453-C15, são
\[
H_1=\begin{pmatrix}
-1&0&0&0\\0&-1&0&0\\2&0&1&0\\0&6&0&1
\end{pmatrix},\quad
H_2=\begin{pmatrix}
-1&0&0&0\\0&1&0&2\\3&0&1&0\\0&0&0&-1
\end{pmatrix},
\]
\[
H_3=\begin{pmatrix}
-1&0&0&0\\0&1&0&2\\3&0&1&1\\0&0&0&-1
\end{pmatrix}.
\]
Cada matriz satisfaz \(H_i^2=I\).

## 2. Orientabilidade

Para uma variedade plana, a orientação é preservada se a representação linear da holonomia estiver contida em \(SL(4,\mathbb R)\). O cálculo exato fornece
\[
\det H_1=\det H_2=\det H_3=1.
\]
Logo as três variedades são orientáveis.

## 3. Números de Betti

A cohomologia real de uma variedade plana compacta é calculada pelo subespaço de formas invariantes sob a holonomia. Portanto
\[
b_k=\dim_{\mathbb Q}\ker\bigl(\Lambda^k H-I\bigr).
\]
Como cada \(H_i\) é uma involução com dois autovalores \(+1\) e dois autovalores \(-1\), as formas invariantes de grau \(k\) são as combinações com número par de fatores provenientes do subespaço anti-invariante. As dimensões são:
\[
\begin{array}{c|ccccc}
k&0&1&2&3&4\\\hline
b_k&1&2&2&2&1
\end{array}
\]
Assim, para as três variedades,
\[
\boxed{(b_0,b_1,b_2,b_3,b_4)=(1,2,2,2,1).}
\]
A característica de Euler é
\[
\chi=1-2+2-2+1=0,
\]
como esperado para variedades compactas planas de dimensão positiva.

## 4. Homologia integral

A AH.7.454-C15 calculou as abelianizações dos grupos fundamentais:
\[
H_1(M_1;\mathbb Z)\cong\mathbb Z^2\oplus(\mathbb Z/2)^2,
\]
\[
H_1(M_2;\mathbb Z)\cong H_1(M_3;\mathbb Z)
\cong\mathbb Z^2\oplus\mathbb Z/2.
\]
Como as variedades são fechadas, conexas e orientáveis de dimensão quatro, a dualidade de Poincaré e o teorema dos coeficientes universais determinam os demais grupos de homologia:
\[
H_0(M_i;\mathbb Z)\cong\mathbb Z,\quad
H_4(M_i;\mathbb Z)\cong\mathbb Z,\quad
H_3(M_i;\mathbb Z)\cong\mathbb Z^2.
\]
Além disso,
\[
H_2(M_i;\mathbb Z)\cong
\mathbb Z^2\oplus\operatorname{Tor}H_1(M_i;\mathbb Z).
\]
Explicitamente:
\[
\begin{array}{c|c|c|c|c|c}
& H_0&H_1&H_2&H_3&H_4\\\hline
M_1&
\mathbb Z&
\mathbb Z^2\oplus(\mathbb Z/2)^2&
\mathbb Z^2\oplus(\mathbb Z/2)^2&
\mathbb Z^2&
\mathbb Z\\
M_2&
\mathbb Z&
\mathbb Z^2\oplus\mathbb Z/2&
\mathbb Z^2\oplus\mathbb Z/2&
\mathbb Z^2&
\mathbb Z\\
M_3&
\mathbb Z&
\mathbb Z^2\oplus\mathbb Z/2&
\mathbb Z^2\oplus\mathbb Z/2&
\mathbb Z^2&
\mathbb Z
\end{array}
\]
A torção integral, portanto, separa \(M_1\) de \(M_2,M_3\), mas não distingue \(M_2\) de \(M_3\). Essa distinção já é dada pelo invariante integral da holonomia da AH.7.454-C15.

Os grupos de cohomologia, como grupos abelianos, seguem de novo dos coeficientes universais:
\[
H^0(M_i;\mathbb Z)=\mathbb Z,\quad
H^1(M_i;\mathbb Z)=\mathbb Z^2,
\]
\[
H^2(M_i;\mathbb Z)\cong H^3(M_i;\mathbb Z)
\cong \mathbb Z^2\oplus\operatorname{Tor}H_1(M_i;\mathbb Z),
\quad H^4(M_i;\mathbb Z)=\mathbb Z.
\]
Isto **não** determina o anel de cohomologia: os produtos cup e a estrutura multiplicativa ainda não foram calculados.

## 5. Conclusão e limites

**Demonstrado:** as três variedades são orientáveis; todas têm números de Betti \((1,2,2,2,1)\) e característica de Euler zero. Seus grupos de homologia e cohomologia integral, como grupos abelianos, foram determinados a partir das abelianizações e da dualidade de Poincaré.

**Ainda em aberto:** os anéis de cohomologia integral, produtos cup, classes características, estruturas afins e comparação geométrica fina. Não foi estabelecida relação com \(L(15,1)\).

O cálculo exato das matrizes exteriores \(\Lambda^kH_i\), dos postos racionais e dos determinantes está em \`verificadores/ah7455_c15_flat_manifold_topology.py\`. Não se faz alegação de originalidade ou prioridade.
