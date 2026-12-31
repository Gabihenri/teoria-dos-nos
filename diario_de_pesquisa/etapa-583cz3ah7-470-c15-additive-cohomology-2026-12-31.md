# Etapa 583-CZ.3-AH.7.470-C15 — grupos abelianos de cohomologia integral

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7470_c15_additive_cohomology.py\`

## 1. Sobrevivência dos termos de \(E_3\)

A AH.7.468 compilou os termos de \(E_3\) até grau total quatro. As etapas AH.7.466, AH.7.467 e AH.7.469 eliminam todos os alvos de diferenciais posteriores que poderiam atingir os termos não nulos dessa faixa:
- \(E_3^{0,1}\): após \(d_2\), não há diferenciais de ordem \(r\geq3\) com segunda coordenada não negativa.
- \(E_3^{0,2}\): \(d_3^{0,2}\) tem alvo \(E_3^{3,0}=0\); ordens maiores não têm alvo.
- \(E_3^{1,1}\): \(d_2^{1,1}=0\), e diferenciais posteriores não têm alvo.
- \(E_3^{0,3}\): \(d_3^{0,3}\) tem alvo \(E_3^{3,1}=0\), e \(d_4^{0,3}\) tem alvo \(E_4^{4,0}=0\).
- \(E_3^{1,2}\): \(d_3^{1,2}\) tem alvo \(E_3^{4,0}=0\); ordens maiores não têm alvo.
- \(E_3^{0,4}\): todos os diferenciais possíveis foram eliminados na AH.7.469.

Não existem diferenciais entrando nos termos com \(p=0\). Assim os sobreviventes são exatamente os termos listados na tabela AH.7.468.

## 2. Extensões aditivas

Para cada \(M_i\), ponha
\[
T_1=(\mathbb Z/2)^2,\qquad
T_2=T_3=\mathbb Z/2.
\]
A filtração espectral fornece:
\[
H^1(M_i;\mathbb Z)\cong\mathbb Z^2,
\]
e sequências exatas
\[
0\longrightarrow T_i\longrightarrow H^2(M_i;\mathbb Z)
\longrightarrow\mathbb Z^2\longrightarrow0,
\]
\[
0\longrightarrow T_i\longrightarrow H^3(M_i;\mathbb Z)
\longrightarrow\mathbb Z^2\longrightarrow0.
\]
Como o quociente \(\mathbb Z^2\) é livre, ambas as extensões se cindem como grupos abelianos (não canonicamente). Logo:
\[
\boxed{
\begin{aligned}
H^0(M_i;\mathbb Z)&\cong\mathbb Z,\\
H^1(M_i;\mathbb Z)&\cong\mathbb Z^2,\\
H^2(M_i;\mathbb Z)&\cong\mathbb Z^2\oplus T_i,\\
H^3(M_i;\mathbb Z)&\cong\mathbb Z^2\oplus T_i,\\
H^4(M_i;\mathbb Z)&\cong\mathbb Z.
\end{aligned}}
\]

Explicitamente:
\[
\begin{array}{c|ccc}
&M_1&M_2&M_3\\\hline
H^0&\mathbb Z&\mathbb Z&\mathbb Z\\
H^1&\mathbb Z^2&\mathbb Z^2&\mathbb Z^2\\
H^2&\mathbb Z^2\oplus(\mathbb Z/2)^2&\mathbb Z^2\oplus\mathbb Z/2&\mathbb Z^2\oplus\mathbb Z/2\\
H^3&\mathbb Z^2\oplus(\mathbb Z/2)^2&\mathbb Z^2\oplus\mathbb Z/2&\mathbb Z^2\oplus\mathbb Z/2\\
H^4&\mathbb Z&\mathbb Z&\mathbb Z
\end{array}
\]

## 3. Interpretação e limite da conclusão

Os grupos abelianos obtidos são compatíveis com a orientabilidade e com a dualidade de Poincaré das três variedades compactas. A conclusão é aditiva: ela não determina os produtos cup entre classes livres e torsionais, nem os quadrados de classes de grau dois. Portanto, o anel de cohomologia integral permanece em aberto.

**Demonstrado:** estabilização dos termos de Cartan–Leray que contribuem em graus 1 a 4, cisão das extensões aditivas e grupos abelianos integrais \(H^k(M_i;\mathbb Z)\) para \(0\leq k\leq4\).

**Em aberto:** estrutura multiplicativa integral, produtos envolvendo torção, classes características e comparação explícita com geradores geométricos.
